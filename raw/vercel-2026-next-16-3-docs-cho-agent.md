---
title: "Next.js 16.3: AI Improvements"
company: "Vercel"
year: 2026
url: https://nextjs.org/blog/next-16-3-ai-improvements
fulltext: true
fulltext_note: "trafilatura trích bài hai lần (bản phẳng + bản có tiêu đề #); giữ bản sau (có cấu trúc), bỏ bản đầu (đợt 58, chọn tay vì undouble() bỏ qua một số bài); bản đầu có vài câu/mục danh sách bị dính chữ mà bản sau thiếu; khối mã nguồn (<pre>) và bảng không có trong bản trích"
---
As the Next.js 16.3 Preview nears a stable release, we're sharing a series of posts about what's inside. The first post, Instant Navigations, covers the new rendering and prefetching primitives. This second post focuses on AI improvements.

Next.js has grown a lot since the App Router went stable, and more and more of that growth is driven by code written through agents like Claude Code, Cursor, and Codex.

What would Next.js look like if it were designed primarily for agent-driven development? We're not all the way there yet, but we're getting closer with every release. Next.js 16 added the DevTools MCP server, and Next.js 16.2 brought bundled docs and

`next-browser`, an experimental CLI for letting agents drive a real browser.
In Next.js 16.3, we're extending this with:

Bundled docs through AGENTS.md: Keeps agents reading version-matched docs instead of their training dataFirst-party Skills: Skills that help agents drive multi-step workflowsAgent Browser with React introspection: Drive a real browser and inspect React state from`agent-browser`Actionable errors: Labeled fix menus in the overlay and terminal for Instant Insights, with aCopy promptbutton and per-rule docs written for agentsA smaller, more focused MCP server: New build diagnostics tools, knowledge-base tools retiredDocs as Markdown: Append`.md`to any docs URL for a plain Markdown version
## Copy link to headingBundled docs through AGENTS.md

In our previous 16.2 release, we started bundling the Next.js documentation into your project so agents can read it locally. Projects created with

`create-next-app`on 16.2 or later already point`AGENTS.md`to those docs.
In 16.3,

`next dev`writes and updates that pointer automatically, so existing projects stay current as you upgrade. On 16.1 or earlier, run the`agents-md`codemod manually:
Here's what

`next dev`inserts into your`AGENTS.md`:
The block is only written when

`next dev`detects an AI coding agent in the environment and the markers aren't already there. Anything outside the markers is preserved, and you can opt out with`agentRules: false`in`next.config.ts`. Commit the block as-is, even if it shows up as an uncommitted change.
## Copy link to headingFirst-party Skills

Skills give agents framework-specific context. You may have installed our earlier

knowledgeSkills from skills.sh, which covered App Router conventions and caching APIs. With the bundled docs now reaching agents through the managed AGENTS.md block, we're retiring those Skills. Run`npx skills update`to remove them from your installed set.
Skills are still useful for multi-step

workflowsthat docs alone can't drive end to end. Next.js 16.3 adds three new first-party Skills for those.
## Copy link to heading

`next-dev-loop`
The

`next-dev-loop`Skill gives your coding agent access to the full development feedback loop. It can drive the browser, read the console, follow network requests, and inspect the React tree as it iterates.`/_next/mcp``agent-browser`
The Skill requires

`agent-browser`version 0.27 or later.
Then prompt your agent with something like:

## Copy link to heading

`next-cache-components-adoption`
The

`next-cache-components-adoption`Skill turns Cache Components on in your project and works through the app one feature at a time, checking in with you at the boundaries so you stay in control of the scope. It works in one of two modes:Incremental.Lands a single mechanical PR up front that opts every route out of validation, so you can ship features as you go in follow-up PRs.Direct.Adopts every route in place on one branch.
The per-feature loop is the same in both: the Skill reads the actionable error, fetches the per-error docs page it links to, applies that fix to the route, then drives the browser through

`next-dev-loop`to confirm the static shell renders the right content.
Then prompt your agent with something like:

Claude turning Cache Components on and adopting routes one feature at a time.

## Copy link to heading

`next-cache-components-optimizer`
The

`next-cache-components-optimizer`Skill takes a target route or set of routes under Cache Components, turns the UI you want on screen at click time into a failing`instant()`test, and works it to green. It checks both ways a route reaches the user:Initial load.Checks that the route's static shell renders immediately when someone visits the page directly.Client-side navigation.Checks that the next page renders immediately when someone follows a link.
The passing test is committed along with the route refactoring to catch future regressions.

Then prompt your agent with something like:

Claude diagnosing what keeps the page's content out of its static shell.

Since this post, the stable Next.js 16.3 release adds a fourth Skill,

`next-partial-prefetching-adoption`, which turns on Partial Prefetching and works through your app until every link reuses a shared loading shell.
## Copy link to headingAgent Browser with React introspection

The experimental

`next-browser`from Next.js 16.2 has merged into the general-purpose`agent-browser`CLI. Everything`next-browser`did is now in`agent-browser`, and it works beyond Next.js too.
Version 0.27 adds React DevTools introspection on top of the existing DOM, console, network, and Web Vitals access. Agents can list the component tree with

`react tree`, inspect a single component with`react inspect <fiberId>`, profile re-renders with`react renders start`and`stop`, and see what's holding a render with`react suspense --only-dynamic --json`. The`next-dev-loop`Skill launches`agent-browser`with React DevTools enabled so these commands are available during verification.
To install or upgrade, run

`npm install -g agent-browser@^0.27`. The React commands require`--enable react-devtools`at launch.
## Copy link to headingActionable errors

With Cache Components enabled, an

`await`on the server is a choice. Instant Insights presents that choice as an error with three specific fixes:Streamthe data behind a`<Suspense>`boundaryCacheit with`"use cache"`Blockthe route with`export const instant = false`
These are product decisions with trade-offs. Picking the right one needs context, whether you or your coding agent is making the choice.

## Copy link to headingInstant Insights fix prompts

An Instant Insight presents the error with labeled fixes, with a

Copy promptbutton that packages the chosen fix into a paste-ready prompt for your coding agent. The prompt walks the agent through identifying the failing code, reading the matching error page, applying the canonical pattern, and verifying the result at runtime through the`next-dev-loop`Skill.
For example, say we hit an uncached

`fetch()`call in a page. We pickStreamand clickCopy prompt, and get:
## The prompt your agent can use

## Copy link to headingStructured console output

The same fix menu shows up in the terminal during

`next dev`, and`next build`emits it when an error stops a prerender. That means an agent reading errors from`next build`, CI logs, or any terminal session where the dev overlay isn't available still gets the same labeled fixes, linked to the matching section of the error page:
## Copy link to headingError pages written for agents

The overlay and console show you

whichfix to apply. But a fix is a pattern with constraints, edge cases, and trade-offs that don't fit in an error message. So errors get their own page on`nextjs.org/docs/messages`, written for agents to read. The fix sections follow the same shape: the canonicalPatterns, theTrade-offsagainst the other fixes, and theGotchasan agent is likely to miss on a first attempt.
For example, our uncached

`fetch()`call lands on`blocking-prerender-dynamic`, with our Stream choice at Wrap in or move into Suspense. This is the most common one. There are 10+ similar pages under`/docs/messages`, each with its own considerations. An agent applying the fix on its own can read the trade-offs and pick what fits.
Together, the

Copy promptbutton, the structured console output, and the per-rule docs pages give agents the context to write performant, idiomatic Cache Components code.
## Copy link to headingA smaller, more focused MCP server

The DevTools MCP server used to include its own Next.js knowledge base, along with upgrade and Cache Components helpers. With the bundled docs now serving that purpose, we've removed those tools from the MCP server, as we did with the knowledge Skills.

In 16.3, the MCP server adds two new compilation tools:

`get_compilation_issues`for the whole project, and`compile_route`for a single route. Agents often run`next build`just to check whether the code compiles, which is overkill while you're still editing. These tools answer the same question from the running dev server, much faster.
Skills like

`next-dev-loop`call the underlying`/_next/mcp`endpoints directly, so they work without any extra setup. To use these tools from your own agent client, add`next-devtools-mcp`to your`.mcp.json`. The client finds the running`next dev`automatically.
## Copy link to headingDocs as Markdown

Append

`.md`to any Next.js docs URL to get the page as plain markdown. This works for any page on`nextjs.org/docs`, including the per-error pages. Clients that send an`Accept: text/markdown`header get the markdown version too.
The full index is at

`/docs/llms.txt`, and`/docs/llms-full.txt`bundles all doc pages into a single file. Both follow the`llms.txt`convention, so any agent that already reads`llms.txt`for other tools can read Next.js docs the same way.
## Copy link to headingFeedback and Community

Share your feedback and help shape the future of Next.js:
