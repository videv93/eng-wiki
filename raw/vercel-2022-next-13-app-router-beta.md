---
title: "Next.js 13"
company: "Vercel"
year: 2022
url: https://nextjs.org/blog/next-13
fulltext: true
fulltext_note: "trafilatura trích bài hai lần (bản phẳng + bản có tiêu đề #); giữ bản sau (có cấu trúc), bỏ bản đầu (đợt 58, chọn tay vì undouble() bỏ qua một số bài); bản đầu có vài câu/mục danh sách bị dính chữ mà bản sau thiếu; khối mã nguồn (<pre>) và bảng không có trong bản trích"
---
Special thanks to the Aurora team at Google Chrome who helped with the foundational research and experiments that led to this release.

As we announced at Next.js Conf, Next.js 13 (stable) lays the foundations to be dynamic without limits:

`app`Directory (beta):LayoutsReact Server ComponentsStreamingTurbopack (alpha):Up to 700x faster Rust-based Webpack replacement.NewFaster with native browser lazy loading.`next/image`:NewAutomatic self-hosted fonts with zero layout shift.`@next/font`(beta):ImprovedSimplified API with automatic`next/link`:`<a>`.
Next.js 13 and the

`pages`directory are stable and ready for production. Update today by running:
## Copy link to headingNew

`app`Directory (Beta)
Today, we're improving the routing and layouts experience in Next.js and aligning with the future of React with the introduction of the

`app`directory. This is a follow-up to the Layouts RFC previously published for community feedback.
The

`app`directory is currently in beta and we do not recommend using it in production yet. You can use Next.js 13 with the`pages`directory with stable features like the improved`next/image`and`next/link`components, and opt into the`app`directory at your own pace. The`pages`directory will continue to be supported for the foreseeable future.
The

`app`directory includes support for:Layouts:Easily share UI between routes while preserving state and avoiding expensive re-renders.Server Components:Making server-first the default for the most dynamic applications.Streaming:Display instant loading states and stream in units of UI as they are rendered.Support for Data Fetching:`async`Server Components and extended`fetch`API enables component-level fetching.
## Copy link to headingLayouts

The

`app/`directory makes it easy to lay out complex interfaces that maintain state across navigations, avoid expensive re-renders, and enable advanced routing patterns. Further, you can nest layouts, andcolocate application codewith your routes, like components, tests, and styles.
Creating routes inside

`app/`requires a single file,`page.js`:
You can then

define layoutsthrough the file system. Layouts share UI between multiple pages. On navigation, layouts preserve state, remain interactive, and do not re-render.
Learn more about layouts and pages or deploy an example to try it out.

## Copy link to headingServer Components

The

`app/`directory introduces support for React's new Server Components architecture. Server and Client Components use the server and the client each for what they're best at - allowing you to build fast, highly-interactive apps with a single programming model that provides a great developer experience.
With Server Components, we're laying the foundations to build complex interfaces while

reducing the amount of JavaScript sent to the client, enabling faster initial page loads.
When a route is loaded, the Next.js and React runtime will be loaded, which is

cacheableandpredictablein size. This runtime doesnotincrease in size as your application grows. Further, the runtime is asynchronously loaded, enabling your HTML from the server to be progressively enhanced on the client.
Learn more about Server Components or deploy an example to try it out.

## Copy link to headingStreaming

The

`app/`directory introduces the ability to progressively render and incrementally stream rendered units of the UI to the client.
With Server Components and nested layouts in Next.js, you're able instantly render parts of the page that do not specifically require data, and show a loading state for parts of the page that are fetching data. With this approach, the user does not have to wait for the entire page to load before they can start interacting with it.

When deployed to Vercel, Next.js 13 applications that use the

`app/`directory will stream responses by default in both the Node.js and Edge runtimes for improved performance.
Learn more about streaming or deploy an example to try it out.

## Copy link to headingData Fetching

React's recent Support for Promises RFC introduces a

powerful new way to fetch data and handle promisesinside components:
The native

`fetch`Web API has also been extended in React and Next.js. It automatically dedupes fetch requests and providesoneflexible way to fetch, cache, and revalidate data at the component level. This means all the benefits of Static Site Generation (SSG), Server-Side Rendering (SSR), and Incremental Static Regeneration (ISR) are now available through one API:
In the

`app`directory, you can fetch data inside layouts, pages, and components – including support for streaming responses from the server.
We're enabling ergonomic ways to handle loading and error states and stream in UI as it's rendered. In a future release, we'll be improving and simplifying data mutations, as well.

We're excited to work with the open-source community, package maintainers, and other companies contributing to the React ecosystem to build for this new era of React and Next.js. The ability to colocate data fetching inside components and ship less JavaScript to the client were two important pieces of community feedback we are excited to include with the

`app/`directory.
Learn more about data fetching or deploy an example to try it out.

## Copy link to headingIntroducing Turbopack (Alpha)

Next.js 13 includes Turbopack, the new Rust-based successor to Webpack.

Webpack has been downloaded over

3 billion times. While it's been an integral part of building the Web, we've hit the limits of the maximum performance possible with JavaScript-based tooling.
In Next.js 12, we began our transition to native Rust-powered tooling. We started by migrating away from Babel, which resulted in 17x faster transpilation. Then, we replaced Terser, which resulted in 6x faster minification. It's time to go all-in on native for bundling.

Using the Turbopack alpha with Next.js 13 results in:

700x fasterupdates than Webpack10x fasterupdates than Vite4x fastercold starts than Webpack
Turbopack only bundles the minimum assets required in development, so startup time is extremely fast. On an application with 3,000 modules,

Turbopack takes 1.8 secondsto boot up.Vite takes 11.4 secondsandWebpack takes 16.5 seconds.
Turbopack has out-of-the-box support for Server Components, TypeScript, JSX, CSS, and more. During the alpha, many features are not yet supported. We'd love to hear your feedback on using Turbopack to speed up your local iterations.

Try out the Turbopack alpha today in Next.js 13 with

`next dev --turbo`.
## Copy link to heading

`next/image`
Next.js 13 introduces a

powerful new Image component, allowing you to easily display images without layout shift and optimize files on-demand for increased performance.
During the Next.js Community Survey,

70% of respondentstold us they used the Next.js Image component in production, and in turn, sawimproved Core Web Vitals. With Next.js 13, we're improving`next/image`even further.
The new Image component:

`alt`tags by default
Learn more about the Image component or deploy an example to try it out.

## Copy link to headingUpgrading

`next/image`to Next.js 13
The old Image component was renamed to

`next/legacy/image`. We've provided a codemod that will automatically update your existing usage of`next/image`to`next/legacy/image`. For example, this command would run the codemod on your`./pages`directory when run from the root:
Learn more about the codemod.

## Copy link to heading

`@next/font`
Next.js 13 introduces a

brand new font systemthat:`size-adjust`property
This new font system allows you to conveniently use all Google Fonts with performance and privacy in mind. CSS and font files are downloaded at build time and self-hosted with the rest of your static assets.

No requests are sent to Google by the browser.
Custom fonts are also supported, including support for automatic self-hosting, caching, and preloading of font files.

You can customize every part of the font loading experience while still ensuring great performance and no layout shift, including the

`font-display`, preloading, fallbacks, and more.
Learn more about the new Font component or deploy an example to try it out.

## Copy link to heading

`next/link``next/link`no longer requires manually adding`<a>`as a child.
This was added as an experimental option in 12.2 and is now the default. In Next.js 13,

`<Link>`always renders an`<a>`and allows you to forward props to the underlying tag. For example:
Learn more about the improved Link component or deploy an example to try it out.

## Copy link to headingUpgrading

`next/link`to Next.js 13
To upgrade your links to Next.js 13, we've provided a codemod that will automatically update your codebase. For example, this command would run the codemod on your

`./pages`directory when run from the root:
Learn more about the codemod or check out the documentation.

## Copy link to headingOG Image Generation

Social cards, also known as open graph images, can massively increase the engagement rate of clicks on your content, with some experiments showing up to 40% better conversions.

Static social cards are time-consuming, error-prone, and hard to maintain. Because of this, social cards are often lacking or even skipped. Until today, dynamic social cards that need to be personalized and computed on the fly were difficult and expensive.

We've created a new library

`@vercel/og`
This approach is

5x fasterthan existing solutions by using Vercel Edge Functions, WebAssembly, and a brand new core library for converting HTML and CSS into images and leveraging the React component abstraction.
Learn more about OG Image Generation or deploy an example to try it out.

## Copy link to headingMiddleware API Updates

In Next.js 12, we introduced Middleware to enable full flexibility with the Next.js router. We've heard your feedback on the initial API design and have added some additions to improve the developer experience and add powerful new functionality.

You can now more easily set headers on the request:

You can also now provide a response directly from Middleware, without having to

`rewrite`or`redirect`.
Sending responses from Middleware currently requires the

`experimental.allowMiddlewareResponseBody`configuration option inside`next.config.js`.
## Copy link to headingBreaking Changes

`swcMinify`configuration property was changed from`false`to`true`. See Next.js Compiler for more info.`next/image`import was renamed to`next/legacy/image`. The`next/future/image`import was renamed to`next/image`. A codemod is available to safely and automatically rename your imports.`next/link`child can no longer be`<a>`. Add the`legacyBehavior`prop to use the legacy behavior or remove the`<a>`to upgrade. A codemod is available to automatically upgrade your code.`User-Agent`is a bot.`target`option of`next.config.js`has been removed.
To learn more, check out the upgrade guide.

## Copy link to headingCommunity

Six years ago, we released Next.js to the public. We set out to build a zero-configuration React framework that simplifies your developer experience. Looking back, it's incredible to see how the community has grown, and what we've been able to ship together. Let's keep going.

Next.js is the result of the combined work of

over 2,400 individual developers, industry partners like Google and Meta, and our core team. With over 3 million npm downloads per week and 94,000 GitHub stars, Next.js is one of the most popular ways of building the Web.
Special thanks to the Aurora team at Google Chrome who helped with the foundational research and experiments that led to this release.

This release was brought to you by the contributions of: @ijjk, @huozhi, @HaNdTriX, @iKethavel, @timneutkens, @shuding, @rishabhpoddar, @hanneslund, @balazsorban44, @devknoll, @anthonyshew, @TomerAberbach, @philippbosch, @styfle, @mauriciomutte, @hayitsdavid, @abdennor, @Kikobeats, @cjdunteman, @Mr-Afonso, @kdy1, @jaril, @abdallah-nour, @North15, @feedthejim, @brunocrosier, @Schniz, @sedlukha, @hashlash, @Ethan-Arrowood, @fireairforce, @migueloller, @leerob, @janicklas-ralph, @Trystanr, @atilafassina, @nramkissoon, @kasperadk, @valcosmos, @henriqueholtz, @nip10, @jesstelford, @lorensr, @AviAvinav, @SukkaW, @jaycedotbin, @saurabhburade, @notrab, @kwonoj, @sanruiz, @angeloashmore, @falsepopsky, @fmontes, @Gebov, @UltiRequiem, @p13lgst, @Simek, @mrkldshv, @thomasballinger, @kyliau, @AdarshKonchady, @endymion1818, @pedro757, @perkinsjr, @gnoff, @jridgewell, @silvioprog, @mabels, @nialexsan, @feugy, @jackromo888, @crazyurus, @EarlGeorge, @MariaSolOs, @lforst, @maximbaz, @maxam2017, @teobler, @Nutlope, @sunwoo0706, @WestonThayer, @Brooooooklyn, @Nsttt, @charlypoly, @aprendendofelipe, @sviridoff, @jackton1, @nuta, @Rpaudel379, @marcialca, @MarDi66, @ismaelrumzan, @javivelasco, @eltociear, and @hiro0218.
