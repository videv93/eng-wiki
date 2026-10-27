---
title: "Incrementally Adopting Next.js"
company: "Vercel"
year: 2020
url: https://nextjs.org/blog/incremental-adoption
fulltext: true
fulltext_note: "trafilatura trích bài lặp hai lần; bản lặp đã bỏ bằng tay trước khi lưu (đợt 56), nay `tools/fetch_urls.py` làm bước này (undouble); khối mã nguồn (<pre>) không có hoặc chỉ một phần trong bản trích"
---
Next.js has been designed for gradual adoption. With Next.js, you can continue using your existing code and add as much (or as little) React as you need. By starting small and incrementally adding more pages, you can prevent derailing feature work by avoiding a complete rewrite.

Many companies need to modernize their tech stack to reduce costs, increase developer productivity, and provide the best experience for their customers. Component-driven development has greatly improved the deployment velocity and reusability of modern codebases.

And with over 8 million downloads/month, React is the leading component-driven choice for developers. Next.js, the React framework for production, enables you to incrementally adopt React.

## Copy link to headingMotivation

In an increasingly mobile world, improving and tracking your Core Web Vitals is critical for success. Your customers are likely distributed across the world with varying internet speeds. Every second (or millisecond) of additional time spent waiting for a page to load or an action to complete could be the difference between a sale, impression, or conversion.

If you're modernizing your tech stack, you might be facing challenges like:

You know you need to do

something,but it can be overwhelming to understand where to start. By incrementally adopting Next.js, you can begin to solve the above issues and transform your application. Let's discuss a few different strategies for adopting Next.js into your existing tech stack.
## Copy link to headingStrategies

## Copy link to headingSubpath

The first strategy is to configure your server or proxy such that, everything under a specific subpath points to a Next.js app. For example, your existing website might be at

`example.com`, and you might configure your proxy such that`example.com/store`serves a Next.js e-commerce store.
Using

`basePath`, you can configure your Next.js application's assets and links to automatically work with your new subpath`/store`. Since each page in Next.js is its own standalone route, pages like`pages/products.js`will route to`example.com/store/products`in your application.
To learn more about

`basePath`, take a look at our documentation.
(

Note:This feature was introduced in Next.js 9.5 and up. If you’re using older versions of Next.js, please upgrade before trying it out.)
## Copy link to headingRewrites

The second strategy is to create a new Next.js app that points to the root URL of your domain. Then, you can use

`rewrites`inside`next.config.js`to have some subpaths to be proxied to your existing app.
For example, let's say you created a Next.js app to be served from

`example.com`with the following`next.config.js`. Now, requests for the pages you’ve added to this Next.js app (e.g.`/about`if you’ve added`pages/about.js`) will be handled by Next.js, and requests for any other route (e.g.`/dashboard`) will be proxied to`proxy.example.com`.
To learn more about rewrites, take a look at our documentation.

## Copy link to headingMicro-Frontends with Monorepos and Subdomains

Next.js and Vercel make it easy to adopt micro-frontends and deploy as a Monorepo. This allows you to use subdomains to adopt new applications incrementally. Some benefits of micro-frontends:

Once your monorepo is set up, push changes to your Git repository as usual and you'll see the commits deployed to the Vercel projects you've connected. Say goodbye to outdated CI/CD processes.

## Copy link to headingConclusion

Next.js was designed for incremental adoption into your existing tech stack. The Vercel platform makes it a collaborative experience with deploy previews for every code change, by seamlessly integrating with GitHub, GitLab, and Bitbucket.

To learn more, read about subpaths and rewrites or deploy an example with micro-frontends.
