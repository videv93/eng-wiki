---
title: "Next.js 15"
company: "Vercel"
year: 2024
url: https://nextjs.org/blog/next-15
fulltext: true
fulltext_note: "trafilatura trích bài hai lần (bản phẳng + bản có tiêu đề #); giữ bản sau (có cấu trúc), bỏ bản đầu (đợt 58, chọn tay vì undouble() bỏ qua một số bài); bản đầu có vài câu/mục danh sách bị dính chữ mà bản sau thiếu; khối mã nguồn (<pre>) và bảng không có trong bản trích"
---
Next.js 15 is officially stable and ready for production. This release builds on the updates from both RC1 and RC2. We've focused heavily on stability while adding some exciting updates we think you'll love. Try Next.js 15 today:

We're also excited to share more about what's coming next at Next.js Conf this Thursday, October 24th.

Here's what is new in Next.js 15:

`@next/codemod`CLI:Async Request APIs (Breaking):Incremental step towards a simplified rendering and caching model.Caching Semantics (Breaking):`fetch`requests,`GET`Route Handlers, and client navigations are no longer cached by default.React 19 Support:Support for React 19, React Compiler (Experimental), and hydration error improvements.Turbopack Dev (Stable):Performance and stability improvements.Static Indicator:New visual indicator shows static routes during development.`unstable_after`API (Experimental):`instrumentation.js`API (Stable):Enhanced Forms (Enhance HTML forms with client-side navigation.`next/form`):`next.config`:`next.config.ts`.Self-hosting Improvements:More control over`Cache-Control`headers.Server Actions Security:Unguessable endpoints and removal of unused actions.Bundling External Packages (Stable):New config options for App and Pages Router.ESLint 9 Support:Added support for ESLint 9.Development and Build Performance:Improved build times and Faster Fast Refresh.
## Copy link to headingSmooth upgrades with

`@next/codemod`CLI
We include codemods (automated code transformations) with every major Next.js release to help automate upgrading breaking changes.

To make upgrades even smoother, we've released an enhanced codemod CLI:

This tool helps you upgrade your codebase to the latest stable or prerelease versions. The CLI will update your dependencies, show available codemods, and guide you through applying them.

The

`canary`tag uses the latest version of the codemod while the latest specifies the Next.js version. We recommend using the canary version of the codemod even if you are upgrading to the latest Next.js version, as we plan to continue adding improvements to the tool based on your feedback.
Learn more about Next.js codemod CLI.

## Copy link to headingAsync Request APIs (Breaking Change)

In traditional Server-Side Rendering, the server waits for a request before rendering any content. However, not all components depend on request-specific data, so it's unnecessary to wait for the request to render them. Ideally, the server would prepare as much as possible before a request arrives. To enable this, and set the stage for future optimizations, we need to know when to wait for the request.

Therefore, we are transitioning APIs that rely on request-specific data—such as

`headers`,`cookies`,`params`, and`searchParams`—to beasynchronous.
This is a

breaking changeand affects the following APIs:`cookies``headers``draftMode``params`in`layout.js`,`page.js`,`route.js`,`default.js`,`generateMetadata`, and`generateViewport``searchParams`in`page.js`
For an easier migration, these APIs can temporarily be accessed synchronously, but will show warnings in development and production until the next major version. A codemod is available to automate the migration:

For cases where the codemod can't fully migrate your code, please read the upgrade guide. We have also provided an example of how to migrate a Next.js application to the new APIs.

## Copy link to headingCaching Semantics

Next.js App Router launched with opinionated caching defaults. These were designed to provide the most performant option by default with the ability to opt out when required.

Based on your feedback, we re-evaluated our caching heuristics and how they would interact with projects like Partial Prerendering (PPR) and with third party libraries using

`fetch`.
With Next.js 15, we're changing the caching default for

`GET`Route Handlers and the Client Router Cache from cached by default to uncached by default. If you want to retain the previous behavior, you can continue to opt-into caching.
We're continuing to improve caching in Next.js in the coming months and we'll share more details soon.

## Copy link to heading

`GET`Route Handlers are no longer cached by default
In Next 14, Route Handlers that used the

`GET`HTTP method were cached by default unless they used a dynamic function or dynamic config option. In Next.js 15,`GET`functions arenot cached by default.
You can still opt into caching using a static route config option such as

`export dynamic = 'force-static'`.
Special Route Handlers like

`sitemap.ts`,`opengraph-image.tsx`, and`icon.tsx`, and other metadata files remain static by default unless they use dynamic functions or dynamic config options.
## Copy link to headingClient Router Cache no longer caches Page components by default

In Next.js 14.2.0, we introduced an experimental

`staleTimes`flag to allow custom configuration of the Router Cache.
In Next.js 15, this flag still remains accessible, but we are changing the default behavior to have a

`staleTime`of`0`for Page segments. This means that as you navigate around your app, the client will always reflect the latest data from the Page component(s) that become active as part of the navigation. However, there are still important behaviors that remain unchanged:`loading.js`will remain cached for 5 minutes (or the value of the`staleTimes.static`configuration).
You can opt into the previous Client Router Cache behavior by setting the following configuration:

## Copy link to headingReact 19

As part of the Next.js 15 release, we've made the decision to align with the upcoming release of React 19.

In version 15, the App Router uses React 19 RC, and we've also introduced backwards compatibility for React 18 with the Pages Router based on community feedback. If you're using the Pages Router, this allows you to upgrade to React 19 when ready.

Although React 19 is still in the RC phase, our extensive testing across real-world applications and our close work with the React team have given us confidence in its stability. The core breaking changes have been well-tested and won't affect existing App Router users. Therefore, we've decided to release Next.js 15 as stable now, so your projects are fully prepared for React 19 GA.

To ensure the transition is as smooth as possible, we've provided codemods and automated tools to help ease the migration process.

Read the Next.js 15 upgrade guide, the React 19 upgrade guide, and watch the React Conf Keynote to learn more.

## Copy link to headingPages Router on React 18

Next.js 15 maintains backward compatibility for the Pages Router with React 18, allowing users to continue using React 18 while benefiting from improvements in Next.js 15.

Since the first Release Candidate (RC1), we've shifted our focus to include support for React 18 based on community feedback. This flexibility enables you to adopt Next.js 15 while using the Pages Router with React 18, giving you greater control over your upgrade path.

## Copy link to headingReact Compiler (Experimental)

The React Compiler is a new experimental compiler created by the React team at Meta. The compiler understands your code at a deep level through its understanding of plain JavaScript semantics and the Rules of React, which allows it to add automatic optimizations to your code. The compiler reduces the amount of manual memoization developers have to do through APIs such as

`useMemo`and`useCallback`- making code simpler, easier to maintain, and less error prone.
With Next.js 15, we've added support for the React Compiler. Learn more about the React Compiler, and the available Next.js config options.

## Copy link to headingHydration error improvements

Next.js 14.1 made improvements to error messages and hydration errors. Next.js 15 continues to build on those by adding an improved hydration error view. Hydration errors now display the source code of the error with suggestions on how to address the issue.

For example, this was a previous hydration error message in Next.js 14.1:

Next.js 15 has improved this to:

## Copy link to headingTurbopack Dev

We are happy to announce that

`next dev --turbo`is nowstable and readyto speed up your development experience. We've been using it to iterate on vercel.com, nextjs.org, v0, and all of our other applications with great results.
For example, with

`vercel.com`, a large Next.js app, we've seen:76.7% fasterlocal server startup.96.3% fastercode updates with Fast Refresh.45.8% fasterinitial route compile without caching (Turbopack does not have disk caching yet).
You can learn more about Turbopack Dev in our new blog post.

## Copy link to headingStatic Route Indicator

Next.js now displays a Static Route Indicator during development to help you identify which routes are static or dynamic. This visual cue makes it easier to optimize performance by understanding how your pages are rendered.

You can also use the next build output to view the rendering strategy for all routes.

This update is part of our ongoing efforts to enhance observability in Next.js, making it easier for developers to monitor, debug, and optimize their applications. We're also working on dedicated developer tools, with more details to come soon.

Learn more about the Static Route Indicator, which can be disabled.

## Copy link to headingExecuting code after a response with

`unstable_after`(Experimental)
When processing a user request, the server typically performs tasks directly related to computing the response. However, you may need to perform tasks such as logging, analytics, and other external system synchronization.

Since these tasks are not directly related to the response, the user should not have to wait for them to complete. Deferring the work after responding to the user poses a challenge because serverless functions stop computation immediately after the response is closed.

`after()`is a new experimental API that solves this problem by allowing you to schedule work to be processed after the response has finished streaming, enabling secondary tasks to run without blocking the primary response.
To use it, add

`experimental.after`to`next.config.js`:
Then, import the function in Server Components, Server Actions, Route Handlers, or Middleware.

Learn more about

`unstable_after`.
## Copy link to heading

`instrumentation.js`(Stable)
The

`instrumentation`file, with the`register()`API, allows users to tap into the Next.js server lifecycle to monitor performance, track the source of errors, and deeply integrate with observability libraries like OpenTelemetry.
This feature is now

stableand the`experimental.instrumentationHook`config option can be removed.
In addition, we've collaborated with Sentry on designing a new

`onRequestError`hook that can be used to:
Learn more about the

`onRequestError`function.
## Copy link to heading

`<Form>`Component
The new

`<Form>`component extends the HTML`<form>`element with prefetching, client-side navigation, and progressive enhancement.
It is useful for forms that navigate to a new page, such as a search form that leads to a results page.

The

`<Form>`component comes with:Prefetching: When the form is in view, the layout and loading UI are prefetched, making navigation fast.Client-side Navigation:On submission, shared layouts and client-side state are preserved.Progressive Enhancement: If JavaScript hasn't loaded yet, the form still works via full-page navigation.
Previously, achieving these features required a lot of manual boilerplate. For example:

## Example

Learn more about the

`<Form>`Component.
## Copy link to headingSupport for

`next.config.ts`
Next.js now supports the TypeScript

`next.config.ts`file type and provides a`NextConfig`type for autocomplete and type-safe options:
Learn more about TypeScript support in Next.js.

## Copy link to headingImprovements for self-hosting

When self-hosting applications, you may need more control over

`Cache-Control`directives.
One common case is controlling the

`stale-while-revalidate`period sent for ISR pages. We've implemented two improvements:`expireTime`value in`next.config`. This was previously the`experimental.swrDelta`option.`stale-while-revalidate`semantics as intended.
We also no longer override custom

`Cache-Control`values with our default values, allowing full control and ensuring compatibility with any CDN setup.
Finally, we've improved image optimization when self-hosting. Previously, we recommended you install

`sharp`for optimizing images on your Next.js server. This recommendation was sometimes missed. With Next.js 15, you no longer need to manually install`sharp`— Next.js will use`sharp`automatically when using`next start`or running with standalone output mode.
To learn more, see our new demo and tutorial video on self-hosting Next.js.

## Copy link to headingEnhanced Security for Server Actions

Server Actions are server-side functions that can be called from the client. They are defined by adding the

`'use server'`directive at the top of a file and exporting an async function.
Even if a Server Action or utility function is not imported elsewhere in your code, it's still a publicly accessible HTTP endpoint. While this behavior is technically correct, it can lead to unintentional exposure of such functions.

To improve security, we've introduced the following enhancements:

Dead code elimination:Unused Server Actions won't have their IDs exposed to the client-side JavaScript bundle, reducing bundle size and improving performance.Secure action IDs:Next.js now creates unguessable, non-deterministic IDs to allow the client to reference and call the Server Action. These IDs are periodically recalculated between builds for enhanced security.
You should still treat Server Actions as public HTTP endpoints. Learn more about securing Server Actions.

## Copy link to headingOptimizing bundling of external packages (Stable)

Bundling external packages can improve the cold start performance of your application. In the

App Router, external packages are bundled by default, and you can opt-out specific packages using the new`serverExternalPackages`config option.
In the

Pages Router, external packages are not bundled by default, but you can provide a list of packages to bundle using the existing`transpilePackages`option. With this configuration option, you need to specify each package.
To unify configuration between App and Pages Router, we're introducing a new option,

`bundlePagesRouterDependencies`to match the default automatic bundling of the App Router. You can then use`serverExternalPackages`to opt-out specific packages, if needed.
Learn more about optimizing external packages.

## Copy link to headingESLint 9 Support

Next.js 15 also introduces support for ESLint 9, following the end-of-life for ESLint 8 on October 5, 2024.

To ensure a smooth transition, Next.js remain backwards compatible, meaning you can continue using either ESLint 8 or 9.

If you upgrade to ESLint 9, and we detect that you haven't yet adopted the new config format, Next.js will automatically apply the

`ESLINT_USE_FLAT_CONFIG=false`escape hatch to ease migration.
Additionally, deprecated options like

`—ext`and`—ignore-path`will be removed when running`next lint`. Please note that ESLint will eventually disallow these older configurations in ESLint 10, so we recommend starting your migration soon.
For more details on these changes, check out the migration guide.

As part of this update, we've also upgraded

`eslint-plugin-react-hooks`to`v5.0.0`, which introduces new rules for React Hooks usage. You can review all changes in the changelog for eslint-plugin-react-hooks@5.0.0.
## Copy link to headingDevelopment and Build Improvements

## Copy link to headingServer Components HMR

During development, Server components are re-executed when saved. This means, any

`fetch`requests to your API endpoints or third-party services are also called.
To improve local development performance and reduce potential costs for billed API calls, we now ensure Hot Module Replacement (HMR) can re-use

`fetch`responses from previous renders.
Learn more about the Server Components HMR Cache.

## Copy link to headingFaster Static Generation for the App Router

We've optimized static generation to improve build times, especially for pages with slow network requests.

Previously, our static optimization process rendered pages twice—once to generate data for client-side navigation and a second time to render the HTML for the initial page visit. Now, we reuse the first render, cutting out the second pass, reducing workload and build times.

Additionally, static generation workers now share the

`fetch`cache across pages. If a`fetch`call doesn't opt out of caching, its results are reused by other pages handled by the same worker. This reduces the number of requests for the same data.
## Copy link to headingAdvanced Static Generation Control (Experimental)

We've added experimental support for more control over the static generation process for advanced use cases that would benefit from greater control.

We recommend sticking to the current defaults unless you have specific requirements as these options can lead to increased resource usage and potential out-of-memory errors due to increased concurrency.

Learn more about the Static Generation options.

## Copy link to headingOther Changes

\[Breaking\]next/image: Removed`squoosh`in favor of`sharp`as an optional dependency (PR)\[Breaking\]next/image: Changed default`Content-Disposition`to`attachment`(PR)\[Breaking\]next/image: Error when`src`has leading or trailing spaces (PR)\[Breaking\]Middleware: Apply`react-server`condition to limit unrecommended React API imports (PR)\[Breaking\]next/font: Removed support for external`@next/font`package (PR)\[Breaking\]next/font: Removed`font-family`hashing (PR)\[Breaking\]Caching:`force-dynamic`will now set a`no-store`default to the fetch cache (PR)\[Breaking\]Config: Enable`swcMinify`(PR),`missingSuspenseWithCSRBailout`(PR), and`outputFileTracing`(PR) behavior by default and remove deprecated options\[Breaking\]Remove auto-instrumentation for Speed Insights (must now use the dedicated @vercel/speed-insights package) (PR)\[Breaking\]Remove`.xml`extension for dynamic sitemap routes and align sitemap URLs between development and production (PR)\[Breaking\]We've deprecated exporting`export const runtime = "experimental-edge"`in the App Router. Users should now switch to`export const runtime = "edge"`. We've added a codemod to perform this (PR)\[Breaking\]Calling`revalidateTag`and`revalidatePath`during render will now throw an error (PR)\[Breaking\]The`instrumentation.js`and`middleware.js`files will now use the vendored React packages (PR)\[Breaking\]The minimum required Node.js version has been updated to 18.18.0 (PR)\[Breaking\]`next/dynamic`: the deprecated`suspense`prop has been removed and when the component is used in the App Router, it won't insert an empty Suspense boundary anymore (PR)\[Breaking\]When resolving modules on the Edge Runtime, the`worker`module condition will not be applied (PR)\[Breaking\]Disallow using`ssr: false`option with`next/dynamic`in Server Components (PR)\[Improvement\]Metadata: Updated environment variable fallbacks for`metadataBase`when hosted on Vercel (PR)\[Improvement\]Fix tree-shaking with mixed namespace and named imports from`optimizePackageImports`(PR)\[Improvement\]Parallel Routes: Provide unmatched catch-all routes with all known params (PR)\[Improvement\]Config`bundlePagesExternals`is now stable and renamed to`bundlePagesRouterDependencies`\[Improvement\]Config`serverComponentsExternalPackages`is now stable and renamed to`serverExternalPackages`\[Improvement\]create-next-app: New projects ignore all`.env`files by default (PR)\[Improvement\]The`outputFileTracingRoot`,`outputFileTracingIncludes`and`outputFileTracingExcludes`have been upgraded from experimental and are now stable (PR)\[Improvement\]Avoid merging global CSS files with CSS module files deeper in the tree (PR)\[Improvement\]The cache handler can be specified via the`NEXT_CACHE_HANDLER_PATH`environment variable (PR)\[Improvement\]The Pages Router now supports both React 18 and React 19 (PR)\[Improvement\]The Error Overlay now displays a button to copy the Node.js Inspector URL if the inspector is enabled (PR)\[Improvement\]Client prefetches on the App Router now use the`priority`attribute (PR)\[Improvement\]Next.js now provides an`unstable_rethrow`function to rethrow Next.js internal errors in the App Router (PR)\[Improvement\]`unstable_after`can now be used in static pages (PR)\[Improvement\]If a`next/dynamic`component is used during SSR, the chunk will be prefetched (PR)\[Improvement\]The`esmExternals`option is now supported on the App Router (PR)\[Improvement\]The`experimental.allowDevelopmentBuild`option can be used to allow`NODE_ENV=development`with`next build`for debugging purposes (PR)\[Improvement\]The Server Action transforms are now disabled in the Pages Router (PR)\[Improvement\]Build workers will now stop the build from hanging when they exit (PR)\[Improvement\]When redirecting from a Server Action, revalidations will now apply correctly (PR)\[Improvement\]Dynamic params are now handled correctly for parallel routes on the Edge Runtime (PR)\[Improvement\]Static pages will now respect staleTime after initial load (PR)\[Improvement\]`vercel/og`updated with a memory leak fix (PR)\[Improvement\]Patch timings updated to allow usage of packages like`msw`for APIs mocking (PR)\[Improvement\]Prerendered pages should use static staleTime (PR)
To learn more, check out the upgrade guide.

## Copy link to headingContributors

Next.js is the result of the combined work of over 3,000 individual developers, industry partners like Google and Meta, and our core team at Vercel. This release was brought to you by:

Next.jsteam: Andrew, Hendrik, Janka, Jiachi, Jimmy, Jiwon, JJ, Josh, Sam, Sebastian, Sebbie, Shu, Wyatt, and Zack.Turbopackteam: Alex, Benjamin, Donny, Maia, Niklas, Tim, Tobias, and Will.Next.js Docsteam: Delba, Rich, Ismael, and Lee.
Huge thanks to @AbhiShake1, @Aerilym, @AhmedBaset, @AnaTofuZ, @Arindam200, @Arinji2, @ArnaudFavier, @ArnoldVanN, @Auxdible, @B33fb0n3, @Bhavya031, @Bjornnyborg, @BunsDev, @CannonLock, @CrutchTheClutch, @DeepakBalaraman, @DerTimonius, @Develliot, @EffectDoplera, @Ehren12, @Ethan-Arrowood, @FluxCapacitor2, @ForsakenHarmony, @Francoscopic, @Gomah, @GyoHeon, @Hemanshu-Upadhyay, @HristovCodes, @HughHzyb, @IAmKushagraSharma, @IDNK2203, @IGassmann, @ImDR, @IncognitoTGT, @Jaaneek, @JamBalaya56562, @Jeffrey-Zutt, @JohnGemstone, @JoshuaKGoldberg, @Julian-Louis, @Juneezee, @KagamiChan, @Kahitar, @KeisukeNagakawa, @KentoMoriwaki, @Kikobeats, @KonkenBonken, @Kuboczoch, @Lada496, @LichuAcu, @LorisSigrist, @Lsnsh, @Luk-z, @Luluno01, @M-YasirGhaffar, @Maaz-Ahmed007, @Manoj-M-S, @ManuLpz4, @Marukome0743, @MaxLeiter, @MehfoozurRehman, @MildTomato, @MonstraG, @N2D4, @NavidNourani, @Nayeem-XTREME, @Netail, @NilsJacobsen, @Ocheretovich, @OlyaPolya, @PapatMayuri, @PaulAsjes, @PlagueFPS, @ProchaLu, @Pyr33x, @QiuranHu, @RiskyMH, @Sam-Phillemon9493, @Sayakie, @Shruthireddy04, @SouthLink, @Strift, @SukkaW, @Teddir, @Tim-Zj, @TrevorSayre, @Unsleeping, @Willem-Jaap, @a89529294, @abdull-haseeb, @abhi12299, @acdlite, @actopas, @adcichowski, @adiguno, @agadzik, @ah100101, @akazwz, @aktoriukas, @aldosch, @alessiomaffeis, @allanchau, @alpedia0, @amannn, @amikofalvy, @anatoliik-lyft, @anay-208, @andrii-bodnar, @anku255, @ankur-dwivedi, @aralroca, @archanaagivale30, @arlyon, @atik-persei, @avdeev, @baeharam, @balazsorban44, @bangseongbeom, @begalinsaf, @bennettdams, @bewinsnw, @bgw, @blvdmitry, @bobaaaaa, @boris-szl, @bosconian-dynamics, @brekk, @brianshano, @cfrank, @chandanpasunoori, @chentsulin, @chogyejin, @chrisjstott, @christian-bromann, @codeSTACKr, @coderfin, @coltonehrman, @controversial, @coopbri, @creativoma, @crebelskydico, @crutchcorn, @darthmaim, @datner, @davidsa03, @delbaoliveira, @devjiwonchoi, @devnyxie, @dhruv-kaushik, @dineshh-m, @diogocapela, @dnhn, @domdomegg, @domin-mnd, @dvoytenko, @ebCrypto, @ekremkenter, @emmerich, @flybayer, @floriangosse, @forsakenharmony, @francoscopic, @frys, @gabrielrolfsen, @gaojude, @gdborton, @greatvivek11, @gnoff, @guisehn, @GyoHeon, @hamirmahal, @hiro0218, @hirotomoyamada, @housseindjirdeh, @hungdoansy, @huozhi, @hwangstar156, @iampoul, @ianmacartney, @icyJoseph, @ijjk, @imddc, @imranolas, @iscekic, @jantimon, @jaredhan418, @jeanmax1me, @jericopulvera, @jjm2317, @jlbovenzo, @joelhooks, @joeshub, @jonathan-ingram, @jonluca, @jontewks, @joostmeijles, @jophy-ye, @jordienr, @jordyfontoura, @kahlstrm, @karlhorky, @karlkeefer, @kartheesan05, @kdy1, @kenji-webdev, @kevva, @khawajaJunaid, @kidonng, @kiner-tang, @kippmr, @kjac, @kjugi, @kshehadeh, @kutsan, @kwonoj, @kxlow, @leerob, @lforst, @li-jia-nan, @liby, @lonr, @lorensr, @lovell, @lubieowoce, @luciancah, @luismiramirez, @lukahartwig, @lumirlumir, @luojiyin1987, @mamuso, @manovotny, @marlier, @mauroaccornero, @maxhaomh, @mayank1513, @mcnaveen, @md-rejoyan-islam, @mehmetozguldev, @mert-duzgun, @mirasayon, @mischnic, @mknichel, @mobeigi, @molebox, @mratlamwala, @mud-ali, @n-ii-ma, @n1ckoates, @nattui, @nauvalazhar, @neila-a, @neoFinch, @niketchandivade, @nisabmohd, @none23, @notomo, @notrab, @nsams, @nurullah, @okoyecharles, @omahs, @paarthmadan, @pathliving, @pavelglac, @penicillin0, @phryneas, @pkiv, @pnutmath, @qqww08, @r34son, @raeyoung-kim, @remcohaszing, @remorses, @rezamauliadi, @rishabhpoddar, @ronanru, @royalfig, @rubyisrust, @ryan-nauman, @ryohidaka, @ryota-murakami, @s-ekai, @saltcod, @samcx, @samijaber, @sean-rallycry, @sebmarkbage, @shubh73, @shuding, @sirTangale, @sleevezip, @slimbde, @soedirgo, @sokra, @sommeeeer, @sopranopillow, @souporserious, @srkirkland, @steadily-worked, @steveluscher, @stipsan, @styfle, @stylessh, @syi0808, @symant233, @tariknh, @theoludwig, @timfish, @timfuhrmann, @timneutkens, @tknickman, @todor0v, @tokkiyaa, @torresgol10, @tranvanhieu01012002, @txxxxc, @typeofweb, @unflxw, @unstubbable, @versecafe, @vicb, @vkryachko, @wbinnssmith, @webtinax, @weicheng95, @wesbos, @whatisagi, @wiesson, @woutvanderploeg, @wyattjoh, @xiaohanyu, @xixixao, @xugetsu, @yosefbeder, @ypessoa, @ytori, @yunsii, @yurivangeffen, @z0n, @zce, @zhawtof, @zsh77, and @ztanner for helping!
