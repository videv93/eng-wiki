---
title: "Next.js 16"
company: "Vercel"
year: 2025
url: https://nextjs.org/blog/next-16
fulltext: true
fulltext_note: "trafilatura trích bài hai lần (bản phẳng + bản có tiêu đề #); giữ bản sau (có cấu trúc), bỏ bản đầu (đợt 58, chọn tay vì undouble() bỏ qua một số bài); bản đầu có vài câu/mục danh sách bị dính chữ mà bản sau thiếu; khối mã nguồn (<pre>) và bảng không có trong bản trích"
---
Ahead of our upcoming Next.js Conf 2025, Next.js 16 is now available.

This release provides the latest improvements to Turbopack, caching, and the Next.js architecture. Since the previous beta release, we added several new features and improvements:

Cache Components: New model using Partial Pre-Rendering (PPR) and use cache for instant navigation.Next.js Devtools MCP: Model Context Protocol integration for improved debugging and workflow.Proxy: Middleware replaced by`proxy.ts`to clarify network boundary.DX: Improved logging for builds and development requests.
For reminder, those features were available since the previous beta release:

Turbopack (stable): Default bundler for all apps with up to 5-10x faster Fast Refresh, and 2-5x faster buildsTurbopack File System Caching (beta): Even faster startup and compile times for the largest appsReact Compiler Support (stable): Built-in integration for automatic memoizationBuild Adapters API (alpha): Create custom adapters to modify the build processEnhanced Routing: Optimized navigations and prefetching with layout deduplication and incremental prefetchingImproved Caching APIs: New`updateTag()`and refined`revalidateTag()`React 19.2: View Transitions,`useEffectEvent()`,`<Activity/>`Breaking Changes: Async params,`next/image`defaults, and more
Upgrade to Next.js 16:

For cases where the codemod can't fully migrate your code, please read the upgrade guide.

## Copy link to headingNew Features and Improvements

## Copy link to headingCache Components

Cache Components are a new set of features designed to make caching in Next.js both more explicit, and more flexible. They center around the new

`"use cache"`directive, which can be used to cache pages, components, and functions, and which leverages the compiler to automatically generate cache keys wherever it’s used.
Unlike the implicit caching found in previous versions of the App Router, caching with Cache Components is entirely opt-in. All dynamic code in any page, layout, or API route is executed at request time by default, giving Next.js an out-of-the-box experience that’s better aligned with what developers expect from a full-stack application framework.

Cache Components also complete the story of Partial Prerendering (PPR), which was first introduced in 2023. Prior to PPR, Next.js had to choose whether to render each URL statically or dynamically; there was no middle ground. PPR eliminated this dichotomy, and let developers opt portions of their static pages into dynamic rendering (via Suspense) without sacrificing the fast initial load of fully static pages.

You can enable Cache Components in your

`next.config.ts`file:
We will be sharing more about Cache Components and how to use them at Next.js Conf 2025 on October 22nd, and we will be sharing more content in our blog and documentation in the coming weeks.

Learn more in the documentation here.

## Copy link to headingNext.js Devtools MCP

Next.js 16 introduces

Next.js DevTools MCP, a Model Context Protocol integration for AI-assisted debugging with contextual insight into your application.
The Next.js DevTools MCP provides AI agents with:

Next.js knowledge: Routing, caching, and rendering behaviorUnified logs: Browser and server logs without switching contextsAutomatic error access: Detailed stack traces without manual copyingPage awareness: Contextual understanding of the active route
This enables AI agents to diagnose issues, explain behavior, and suggest fixes directly within your development workflow.

Learn more in the documentation here.

## Copy link to heading

`proxy.ts`(formerly`middleware.ts`)`proxy.ts`replaces`middleware.ts`and makes the app’s network boundary explicit.`proxy.ts`runs on the Node.js runtime.What to do: Rename`middleware.ts`→`proxy.ts`and rename the exported function to`proxy`. Logic stays the same.Why: Clearer naming and a single, predictable runtime for request interception.
Learn more in the documentation here.

## Copy link to headingLogging Improvements

In Next.js 16 the development request logs are extended showing where time is spent.

The build is also extended to show where time is spent. Each step in the build process is now shown with the time it took to complete.

The following features were previously announced in the beta release:

## Copy link to headingDeveloper Experience

## Copy link to headingTurbopack (stable)

Turbopack has reached stability for both development and production builds, and is now the default bundler for all new Next.js projects. Since its beta release earlier this summer, adoption has scaled rapidly: more than 50% of development sessions and 20% of production builds on Next.js 15.3+ are already running on Turbopack.

With Turbopack, you can expect:

We're making Turbopack the default to bring these performance gains to every Next.js developer, no configuration required. For apps with custom webpack setups, you can continue using webpack by running:

## Copy link to headingTurbopack File System Caching (beta)

Turbopack now supports filesystem caching in development, storing compiler artifacts on disk between runs for significantly faster compile times across restarts, especially in large projects.

Enable filesystem caching in your configuration:

All internal Vercel apps are already using this feature, and we’ve seen notable improvements in developer productivity across large repositories.

We’d love to hear your feedback as we iterate on filesystem caching. Please try it out and share your experience.

## Copy link to headingSimplified

`create-next-app``create-next-app`has been redesigned with a simplified setup flow, updated project structure, and improved defaults. The new template includes the App Router by default, TypeScript-first configuration, Tailwind CSS, and ESLint.
## Copy link to headingBuild Adapters API (alpha)

Following the Build Adapters RFC, we've worked with the community and deployment platforms to deliver the first alpha version of the Build Adapters API.

Build Adapters allow you to create custom adapters that hook into the build process, enabling deployment platforms and custom build integrations to modify Next.js configuration or process build output.

Share your feedback in the RFC discussion.

## Copy link to headingReact Compiler Support (stable)

Built-in support for the React Compiler is now stable in Next.js 16 following the React Compiler's 1.0 release. The React Compiler automatically memoizes components, reducing unnecessary re-renders with zero manual code changes.

The

`reactCompiler`configuration option has been promoted from`experimental`to stable. It is not enabled by default as we continue gathering build performance data across different application types. Expect compile times in development and during builds to be higher when enabling this option as the React Compiler relies on Babel.
Install the latest version of the React Compiler plugin:

## Copy link to headingCore Features & Architecture

## Copy link to headingEnhanced Routing and Navigation

Next.js 16 includes a complete overhaul of the routing and navigation system, making page transitions leaner and faster.

Layout deduplication: When prefetching multiple URLs with a shared layout, the layout is downloaded once instead of separately for each Link. For example, a page with 50 product links now downloads the shared layout once instead of 50 times, dramatically reducing the network transfer size.Incremental prefetching: Next.js only prefetches parts not already in cache, rather than entire pages. The prefetch cache now:Trade-off: You may see more individual prefetch requests, but with much lower total transfer sizes. We believe this is the right trade-off for nearly all applications. If the increased request count causes issues, please let us know. We're working on additional optimizations to inline data chunks more efficiently.
These changes require no code modifications and are designed to improve performance across all apps.

## Copy link to headingImproved Caching APIs

Next.js 16 introduces refined caching APIs for more explicit control over cache behavior.

## Copy link to heading

`revalidateTag()`(updated)`revalidateTag()`now requires a`cacheLife`profile
The profile argument accepts built-in

`cacheLife`profile names (like`'max'`,`'hours'`,`'days'`) or custom profiles defined in your`next.config`. You can also pass an inline`{ expire: number }`object. We recommend using`'max'`for most cases, as it enables background revalidation for long-lived content. When users request tagged content, they receive cached data immediately while Next.js revalidates in the background.
Use

`revalidateTag()`when you want to invalidate only properly tagged cached entries with stale-while-revalidate behavior. This is ideal for static content that can tolerate eventual consistency.
## Copy link to heading

`updateTag()`(new)`updateTag()`is a new Server Actions-only API that providesread-your-writessemantics, expiring and immediately reading fresh data within the same request:
This ensures interactive features reflect changes immediately. Perfect for forms, user settings, and any workflow where users expect to see their updates instantly.

## Copy link to heading

`refresh()`(new)`refresh()`is a new Server Actions-only API for refreshinguncached data only. It doesn't touch the cache at all:
This API is complementary to the client-side

`router.refresh()`. Use it when you need to refresh uncached data displayed elsewhere on the page after performing an action. Your cached page shells and static content remain fast while dynamic data like notification counts, live metrics, or status indicators refresh.
## Copy link to headingReact 19.2 and Canary Features

The App Router in Next.js 16 uses the latest React Canary release, which includes the newly released React 19.2 features and other features being incrementally stabilized. Highlights include:

View Transitions: Animate elements that update inside a Transition or navigation`useEffectEvent`Activity: Render "background activity" by hiding UI with`display: none`while maintaining state and cleaning up Effects
Learn more in the React 19.2 announcement.

## Copy link to headingBreaking Changes and Other Updates

## Copy link to headingVersion Requirements

Node.js 20.9+TypeScript 5+Browsers
## Copy link to headingRemovals

These features were previously deprecated and are now removed:

AMP support`useAmp`,`export const config = { amp: true }`)`next lint`command`next build`no longer runs linting. A codemod is available:`npx @next/codemod@canary next-lint-to-eslint-cli .``devIndicators`options`appIsrStatus`,`buildActivity`,`buildActivityPosition`removed from config. The indicator remains.`serverRuntimeConfig`,`publicRuntimeConfig``.env`files)`experimental.turbopack`location`turbopack`(no longer in`experimental`)`experimental.dynamicIO`flag`cacheComponents``experimental.ppr`flag`export const experimental_ppr`Automatic`scroll-behavior: smooth``data-scroll-behavior="smooth"`to HTML document to opt back in`unstable_rootParams()`Syncaccess`params`,`searchParams`props`await params`,`await searchParams`Syncaccess`cookies()`,`headers()`,`draftMode()``await cookies()`,`await headers()`,`await draftMode()`Metadata image route`params`argument`params`;`id`from`generateImageMetadata`now`Promise<string>``next/image`local src with query strings`images.localPatterns`config to prevent enumeration attacks
## Copy link to headingBehavior Changes

These features have new default behaviors in Next.js 16:

Default bundler`next build --webpack``images.minimumCacheTTL`default`images.imageSizes`default`16`from default sizes (used by only 4.2% of projects); reduces srcset size and API variations`images.qualities`default`[1..100]`to`[75]`;`quality`prop is now coerced to closest value in`images.qualities``images.dangerouslyAllowLocalIP``true`for private networks only`images.maximumRedirects`default`0`to disable or increase for rare edge cases`@next/eslint-plugin-next`defaultPrefetch cache behavior`revalidateTag()`signature`cacheLife`profile as second argument for stale-while-revalidate behaviorBabel configuration in TurbopackTerminal outputDev and build output directories`next dev`and`next build`now use separate output directories, enabling concurrent executionLockfile behavior`next dev`or`next build`instances on the same projectParallel routes`default.js``default.js`files; builds fail without them. Create`default.js`that calls`notFound()`or returns`null`for previous behaviorModern Sass API`sass-loader`to v16, which supports modern Sass syntax and new features
## Copy link to headingDeprecations

These features are deprecated in Next.js 16 and will be removed in a future version:

`middleware.ts`filename`proxy.ts`to clarify network boundary and routing focus`next/legacy/image`component`next/image`instead for improved performance and features`images.domains`config`images.remotePatterns`config instead for improved security restriction`revalidateTag()`single argument`revalidateTag(tag, profile)`for SWR, or`updateTag(tag)`in Actions for read-your-writes
## Copy link to headingAdditional Improvements

Performance improvements: Significant performance optimizations for`next dev`and`next start`commandsNode.js native TypeScript for: Run`next.config.ts``next dev`,`next build`, and`next start`commands with`--experimental-next-config-strip-types`flag to enable native TypeScript for`next.config.ts`.
We'll aim to share a more comprehensive migration guide ahead of the stable release in our documentation.

## Copy link to headingFeedback and Community

Share your feedback and help shape the future of Next.js:

## Copy link to headingContributors

Next.js is the result of the combined work of over 3,000 individual developers. This release was brought to you by:

Next.jsteam: Andrew, Hendrik, Janka, Jiachi, Jimmy, Jiwon, JJ, Josh, Jude, Sam, Sebastian, Sebbie, Wyatt, and Zack.Turbopackteam: Benjamin, Josh, Luke, Niklas, Tim, Tobias, and Will.Next.js Docsteam: Delba, Rich, Ismael, and Joseph.
Huge thanks to @mischnic, @timneutkens, @unstubbable, @wyattjoh, @Cy-Tek, @lukesandberg, @OoMNoO, @ztanner, @icyJoseph, @huozhi, @gnoff, @ijjk, @povilasv, @dwrth, @obendev, @aymericzip, @devjiwonchoi, @SyMind, @vercel-release-bot, @Shireee, @eps1lon, @dharun36, @kachkaev, @bgw, @yousefdawood7, @TheAlexLichter, @sokra, @ericx0099, @leerob, @Copilot, @fireairforce, @fufuShih, @anvibanga, @hayes, @Milancen123, @martinfrancois, @lubieowoce, @gaojude, @lachlanjc, @liketiger, @styfle, @aaronbrown-vercel, @Samii2383, @FelipeChicaiza, @kevva, @m1abdullahh, @F7b5, @Anshuman71, @RobertFent, @poteto, @chloe-yan, @sireesha-siri, @brian-lou, @joao4xz, @stefanprobst, @samselikoff, @acdlite, @gwkline, @bgub, @brock-statsig, and @karlhorky for helping!
