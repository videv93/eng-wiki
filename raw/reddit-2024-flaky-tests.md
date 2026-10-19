---
title: "From Fragile to Agile: Automating the fight against Flaky Tests"
company: "Reddit"
year: 2024
url: https://www.reddit.com/r/RedditEng/comments/1ap4axo/from_fragile_to_agile_automating_the_fight/?utm_source=share&utm_medium=web2x&context=3
fulltext: true
---
[Welcome to Reddit,the front page of the internet.Become a Redditorand join one of thousands of communities.](/login)

[×](#)

[From Fragile to Agile: Automating the fight against Flaky Tests](/r/RedditEng/comments/1ap4axo/from_fragile_to_agile_automating_the_fight/) ([self.RedditEng](/r/RedditEng/))

submitted   by [sassyshalimar](https://www.reddit.com/user/sassyshalimar)

*Written by Abinodh Thomas, Senior Software Engineer.*

Trust in automated testing is a fragile treasure, hard to gain and easy to lose. As developers, the expectation we have when writing automated tests is pretty simple: alert me when there’s a problem, and assure me when all is well. However, this trust is often challenged by the existence of flaky tests– unpredictable tests with inconsistent results.

In a previous post, we delved into the [UI Testing Strategy and Tooling](https://www.reddit.com/r/RedditEng/comments/14gd9gc/ios_ui_testing_strategy_and_tooling/) here at Reddit and highlighted our journey of integrating automated tests in the app over the past two years. To date, our iOS project boasts over 20,000 unit/snapshot tests and 2500 UI tests. However, as our test suite expanded, so did the prevalence of test flakiness, threatening the integrity of our development process. This blog post will explore our journey towards developing an automated service we call the Flaky Test Quarantine Service (FTQS) designed to tackle flaky tests head-on, ensuring that our test coverage remains reliable and efficient.

**What are flaky tests, and why are they bad news?**

- **Inconsistent Behavior**: They oscillate between pass and fail, despite no changes in code.
- **Undermine Confidence**: They create a crisis of confidence, as it’s unclear whether a failure indicates a real problem or another false alarm.
- **Induce Alert Fatigue**: This uncertainty can lead to “alert fatigue”, making it more likely to ignore real issues among the false positives.
- **Erodes Trust**: The inconsistency of flaky tests erodes trust in the reliability and effectiveness of automation frameworks.
- **Disrupts Development**: Developers will be forced to do time-consuming CI failure diagnosis when a flaky test causes their CI pipeline to fail and require rebuild(s), negatively impacting  the development cycle time and developer experience.
- **Wastes Resources**: Unnecessary CI build failures leads to increased infrastructure costs.

These key issues can adversely affect test automation frameworks, effectively becoming their Achilles’ heel.

Now that we understand why flaky tests are such bad news, what’s the solution?

**The Solution!**

Our initial approach was to configure our test runner to retry failing tests up to 3 times. The idea being that legit bugs would cause consistent test failure(s) and alert the PR author. Whereas flaky tests will pass on retry and prevent CI rebuilds. This strategy was effective in immediately improving perceived CI stability. However, it didn't address the core problem - we had many flaky tests, but no way of knowing which ones were flaky and how often.We then attempted to manually disable these flaky tests in the test classes as we received user reports. But with the sheer volume of automated tests in our project, it was evident that this manual approach was neither sustainable nor scalable. So, we embarked on a journey to create an automated service to identify and rectify flaky tests in the project.

In the upcoming sections, I will outline the key milestones that are necessary to bring this automated service to life, and share some insights into how we successfully implemented it in our iOS project. You’ll see a blend of general principles and specific examples, offering a comprehensive guide on how you too can embark on this journey towards more reliable tests in your projects. So, let’s get started!

## Observe

As flaky tests often don’t directly block developers, it is hard to understand their true impact from word of mouth. For every developer who voices their frustration about flaky tests, there might be nine others who encounter the same issue but don't speak up, particularly if a subsequent test retry yields a successful result. This means that, without proper monitoring, flaky tests can gradually lead to significant challenges we’ve discussed before. Robust observability helps us nip the problem in the bud before it reaches a tipping point of disruption. A centralized Test Metrics Database that keeps track of each test execution makes it easier to gauge how flaky the tests are, especially if there is a significant number of tests in your codebase.

There are some CI systems that automatically logs this kind of data, so you can probably ignore this step if the service you use offers this. However, if it doesn’t, I recommend collecting the following information for each test case:

- test\_class - name of test suite/class containing the test case
- test\_case - name of the test case
- start\_time - the start time of the test run in UTC
- status - outcome of the test run
- git\_branch - the name of the branch where the test run was triggered
- git\_commit\_hash - the commit SHA of the commit that triggered the test run

[A small snippet into the Test Metrics Database](https://preview.redd.it/2439ks0am6ic1.png?width=1046&format=png&auto=webp&s=6ab92ed5c153f6dd5614e8291be0a14e1c6782f4)

This data should be consistently captured and fed into the Test Metrics Database after every test run. In scenarios where multiple projects/platforms share the same database, adding an additional repository field is advisable as well. There are various methods to export this data; one straightforward approach is to write a script that runs this export step once the test run completes in the CI pipeline. For example, on iOS, we can find repository/commit related information using terminal commands or CI environment variables, while other information about each test case can be parsed from the .xcresult file using tools like [xcresultparser](https://github.com/a7ex/xcresultparser). Additionally, if you use a service like BrowserStack to run tests using real devices like we do, you can utilize their API to retrieve information about the test run as well.

## Identify

With our test tracking mechanism in place for each test case, the next step is to sift through this data to pinpoint flaky tests. Now the crucial question becomes: what criteria should we use to classify a test as flaky?

Here are some identification strategies we considered:

- **Threshold-based failures in develop/main branch**: Regular test failures in the develop/main branches often signal the presence of flaky tests. We typically don't anticipate tests to abruptly fail in these mainline branches, particularly if these same tests were required to pass prior to the PR merge.
- **Inconsistent results with the same commit hash**: If a test’s outcome toggles between pass and fail without any changes in code (indicated by the same commit hash), it is a classic sign of a flaky test. Monitoring for instances where a test initially fails and then passes upon a subsequent run without any code changes can help identify these.
- **Flaky run rate comparison**: Building upon the previous strategy, calculating the ratio of flaky runs to total runs can be very insightful. The bigger this ratio, the bigger the disruption caused by this test case in CI builds.

Based on the criteria above, we developed SQL queries to extract this information from the Test Metrics Database. These queries also support including a specific timeframe (like the last 3 days) to help filter out any test cases that might have been fixed already.

To further streamline this process, instead of directly querying the Test Metrics Database, we’re considering setting up another database containing the list of flaky tests in the project. A new column can be added in this database to mark test cases as flaky. Automatically updating this database, based on scheduled analysis of the Test Metrics Database can help dynamically track status of each test case by marking or unmarking them as flaky as needed.

## Rectify

At this point, we had access to a list of test cases in the project that are problematic. In other words, we were equipped with a list of actionable items that will not only enhance the quality of test code but also improve the developers’ quality of life once resolved.

In addressing the flakiness of our test cases, we’re guided by two objectives:

- Short term: Prevent the flaky tests impacting future CI or local test runs.
- Long term: Identify and rectify the root causes of each test’s flakiness.

**Short Term Objective**

To achieve the short-term objective, there are a couple of strategies. One approach we adopted at Reddit was to temporarily exclude tests that are marked as flaky from subsequent CI runs. This means that until the issues are resolved, these tests are effectively skipped. Utilizing the [bazel build system](https://www.reddit.com/r/RedditEng/comments/syz5dw/ios_and_bazel_at_reddit_a_journey/) we use for the iOS project, we manage this by listing the tests which were identified as flaky in the build config file of the UI test targets and mark them to be skipped. A benefit to doing this is ensuring that we do not duplicate efforts for test cases that were acted on already. Additionally, when FTQS commits these changes and raises a pull request, the teams owning these modules and test cases are added as reviewers, notifying them that one or more test cases belonging to a feature they are responsible for is being skipped.

[Pull Request created by FTQS that quarantines flaky tests](https://preview.redd.it/nwa9734jm6ic1.png?width=926&format=png&auto=webp&s=d366ff1861c073bf25397b460dcd6ab45a9c801a)

However, before going further, I do want to emphasize the trade-offs of this short term solution. While it can lead to immediate improvements in CI stability and reduction in infrastructure costs, temporarily disabling tests also means losing some code and test coverage. This *could* motivate the test owners to prioritize fixes faster, but the coverage gap remains as a consideration. If this approach seems too drastic, other strategies can be considered, such as continuing to run the tests in CI but disregarding its output, increasing the re-run count upon test failure, or even ignoring this objective entirely. Each of these alternative strategies comes with its own drawbacks, so it's crucial to thoroughly assess the number of flaky tests in your project and the extent to which test flakiness is adversely impacting your team's workflow before making a decision.

**Long Term Objective**

To achieve the long-term objective, we ensure that each flaky test is systematically tracked and addressed by creating JIRA tasks and assigning those tasks to the test owners. At Reddit, our [shift-left approach](https://www.browserstack.com/guide/what-is-shift-left-testing) to automation means that the test ownership is delegated to the feature teams. To help the developer debug the test flakiness, the ticket includes information such as details about recent test runs, guidelines for troubleshooting and fixing flakiness, etc.

[Jira ticket automatically created by FTQS indicating that a test case is flaky](https://preview.redd.it/fq68jj5pm6ic1.png?width=1012&format=png&auto=webp&s=b5a640b51dde68a71fca1d1997984e840c0b2483)

There can be a number of reasons why tests are flaky, and we might do a deep dive into them in another post, but common themes we have noticed include:

- **Test Repeatability**: Tests should be designed to produce consistent results, and dependence on variable or unpredictable information can introduce flakiness. For example, a test that verifies the order of elements in a set could fail intermittently, as sets are non-deterministic and do not guarantee a specific order.
- **Dependency Mocking**: This is a key strategy to enhance test stability. By creating controlled environments, mocks help isolate the unit of code under test and remove uncertainties from external dependencies. They can be used for a variety of features, from network calls, timers and user defaults to actual classes.
- **UI Interactions and Time-Dependency**: Tests that rely on specific timing or wait times can be flaky, especially if it is dependent on the performance of the system-under-test. In case of UI Tests, this is especially common as tests could fail if the test runner does not wait for an element to load.

While these are just a few examples, analyzing tests with these considerations in mind can uncover many opportunities for improvement, laying the groundwork for more reliable and robust testing practices.

## Evaluate

After taking action to rectify flaky tests, the next crucial step is evaluating the effectiveness of these efforts. If observability around test runs already exists, this becomes pretty easy. In this section, let’s explore some charts and dashboards that help monitor the impact.

Firstly, we need to track the direct impact on the occurrence of flaky tests in the codebase; for that, we can track:

- Number of test failures in the develop/main branch over time.
- Frequency of tests with varying outcomes for the same commit hash over time.

Ideally, as a result of our rectification efforts, we should see a downward trend in these metrics. This can be further improved by analyzing the ratio of flaky test runs to total test runs to get more accurate insights.

Next, we’ll need to figure out the impact on developer productivity. Charting the following information can give us insights into that:

- Workflow failure rate due to test failures over time.
- Duration between the creation and merging of pull requests.

Ideally, as the number of flaky tests reduce, there should be a noticeable decrease in both metrics, reflecting fewer instances of developers needing to rerun CI workflows.

In addition to the metrics above, it is also important to monitor the management of tickets created for fixing flaky tests by setting up these charts:

- Number of open and closed tickets in your project management tool for fixing flaky tests. If you have a service-level-agreement (SLA) for fixing these within a given timeframe, include a count of test cases falling outside this timeframe as well.
- If you quarantine (skip or discard outcome) a test case, the number of tests that are quarantined at a given point over time.

These charts could provide insights into how test owners are handling the reported flaky tests. FTQS adds a custom label to every Jira ticket it creates, so we were able to visualize this information using a Jira dashboard.

While some impacts like the overall improvement in test code quality and developer productivity might be less quantifiable, they should become evident over time as flaky tests are addressed in the codebase.

At Reddit, in the iOS project, we saw significant improvements in test stability and CI performance. Comparing the 6-month window before and after implementing FTQS, we saw:

- An **8.92%** decrease in workflow failures due to the test failure.
- A **65.7%** reduction in the number of flaky test runs across all pipelines.
- A **99.85%** reduction in the ratio of total test runs to flaky test runs.


[P90 successful build time over time](https://preview.redd.it/s70j4qm0n6ic1.png?width=1481&format=png&auto=webp&s=8fb7ef221137087288302af32e3aceb5b45fe86d)

Initially, FTQS was only quarantining flaky unit and snapshot tests, but after extending it to our UI tests recently, we noticed a **9.75%** week-over-week improvement in test stability.

[Nightly UI Test Pass Rate over Time](https://preview.redd.it/u1jdj3k5n6ic1.png?width=1462&format=png&auto=webp&s=a078d7c4ca0272c765e7e34d9e62865c968d0a9f)

## Improve

The influence of flaky tests varies greatly depending on the specifics of each codebase, so it is crucial to continually refine the queries and strategies used to identify them. The goal is to strike the right balance between maintaining CI/test stability and ensuring timely resolution of these problematic tests.

While FTQS has been proven quite effective here at Reddit, it still remains a reactive solution. We are currently exploring more proactive approaches like running the newly added test cases multiple times in the PR stage in addition to FTQS. This practice aims to identify potential flakiness earlier in the development lifecycle to prevent these issues from affecting other branches once merged.

We’re also currently in the process of developing a Test Orchestration Service. A key feature we’re considering for this service is dynamically determining which tests to exclude from runs, and feed them to the test runner instead of the runner trying to identify flaky tests based on build config files. While this method would be much quicker, we are still exploring ways to ensure that the test owners are promptly notified when any of the tests they own turns out to be flaky.

As we wrap up, it's clear that confronting flaky tests with an automated solution has been a game changer for our development workflow. This initiative has not only reduced the manual overhead, but also significantly improved the stability of our CI/CD pipelines. However, this journey doesn’t end here, we’re excited to further innovate and share our learnings, contributing to a more resilient and robust testing ecosystem.


If this work sounds interesting to you, check out [our careers page](https://www.redditinc.com/careers) to see our open roles.

## Want to add to the discussion?

Post a comment!
