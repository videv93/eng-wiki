---
title: "Next.js 16.1"
company: "Vercel"
year: 2025
url: https://nextjs.org/blog/next-16-1
fulltext: true
fulltext_note: "trafilatura trích bài hai lần (bản phẳng + bản có tiêu đề #); giữ bản sau (có cấu trúc), bỏ bản đầu (đợt 58, chọn tay vì undouble() bỏ qua một số bài); bản đầu có vài câu/mục danh sách bị dính chữ mà bản sau thiếu; khối mã nguồn (<pre>) và bảng không có trong bản trích"
---
`next dev`is now stable and on by default. Compiler artifacts are stored on disk, leading to significantly faster compile times when restarting your development server, especially in large projects.
Internal applications at Vercel have been dogfooding this for the past year. To learn more about how we built file system caching for Turbopack, watch Luke Sandberg's talk at Next.js Conf.

Following this release, we'll be stabilizing file system caching for

`next build`. See our documentation for more information, and share your feedback on the dedicated GitHub discussion.
## Copy link to headingNext.js Bundle Analyzer (experimental)

Next.js 16.1 includes a new experimental Bundle Analyzer that works with Turbopack. It makes it easier to optimize bundle sizes for both server and client code—helping improve Core Web Vitals, reduce lambda cold start times, and identify bloated dependencies.

Running the command launches an interactive UI to inspect production bundles, identify large modules, and see why they're included.

The Bundle Analyzer is deeply integrated into Next.js, allowing you to:

The Bundle Analyzer is in early development and will be improved further in future releases. Share your feedback on the dedicated GitHub discussion.

## Copy link to headingEasier Debugging with

`next dev --inspect`
You can now enable the Node.js debugger by passing

`--inspect`to`next dev`. Previously this required passing`NODE_OPTIONS=--inspect`and would attach the inspector to all processes spawned by Next.js instead of only to the process running your code.
## Copy link to headingImproved Handling of

`serverExternalPackages`
Next.js allows you to keep dependencies unbundled using

`serverExternalPackages`. Previously, this only worked reliably for direct dependencies. If you used a library that internally depends on something like`sqlite`, and needed to externalize`sqlite`, you'd have to add it to your own`package.json`—even though it's not your direct dependency. This workaround leaked internal implementation details, created maintenance burden, and could lead to impossible version conflicts when multiple packages required different versions of the same dependency.
Next.js 16.1 fixes this for Turbopack, which now correctly resolves and externalizes transitive dependencies in

`serverExternalPackages`without additional configuration.
## Copy link to headingOther Updates

20MB smaller installs: Next.js installs are about 20MB smaller thanks to simplifications in the Turbopack file system caching layer.New: A new`next upgrade`command`next upgrade`command makes upgrading easier. Going forward, you can just run this to upgrade Next.js versions.MCP: The Next.js DevTools MCP server now has a`get_routes`tool`get_routes`tool to get the full list of routes in your application.`generateStaticParams`timing`generateStaticParams`is now logged as part of the timings shown for requests in development.Build worker logging:`next build`"Collecting page data" and "Generating static pages" now log the number of worker threads used.Improved async import bundling: Turbopack has improved bundling of async imports in dev to reduce the number of chunks produced, avoiding certain pathological but real-world cases.Relative source map paths: Turbopack now produces source maps with relative file paths for server-side code, improving compatibility with Node.js and other ecosystem tools.
## Copy link to headingFeedback and Community

Share your feedback and help shape the future of Next.js:

## Copy link to headingContributors

Next.js is the result of the combined work of over 3,700 individual developers. This release was brought to you by:

Next.jsteam: Andrew, Hendrik, Janka, Jiachi, Jimmy, Jiwon, JJ, Josh, Jude, Sam, Sebastian, Sebbie, Wyatt, and Zack.Turbopackteam: Benjamin, Luke, Niklas, Tim, Tobias, and Will.Next.js Docsteam: Delba, Rich, Ismael, and Joseph.
Huge thanks to @kdy1, @eps1lon, @SyMind, @bgw, @swarnava, @devjiwonchoi, @ztanner, @ijjk, @huozhi, @icyJoseph, @acdlite, @unstubbable, @gnoff, @gusfune, @lukesandberg, @sokra, @hayes, @shuding, @wyattjoh, @marjan-ahmed, @timneutkens, @ajstrongdev, @zigang93, @mischnic, @Nayeem-XTREME, @hamirmahal, @eli0shin, @tessamero, @gaojude, @jamesdaniels, @georgesfarah, @timeyoutakeit, @sequencerr, @Strernd, @lucasadrianof, @wbinnssmith, @hamidreza-nateghi, @jokokoloko, @dijonmusters, @H01001000, @xusd320, @lubieowoce, @KaziMahbuburRahman, @zhiyanzhaijie, @feedthejim, @that-one-arab, @JamBalaya56562, @shrink, @florianliebig, @allenzhou101, @benmerckx, @ymc9, @Marukome0743, @pyrytakala, @danpeleg4, @gaearon, @styfle, @jhuleatt, @muhammadsyaddad, @roelvan, and @SukkaW for helping!
