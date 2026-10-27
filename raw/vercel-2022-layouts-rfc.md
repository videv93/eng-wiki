---
title: "Layouts RFC"
company: "Vercel"
year: 2022
url: https://nextjs.org/blog/layouts-rfc
fulltext: true
fulltext_note: "trafilatura trích bài lặp hai lần; bản lặp đã bỏ bằng tay trước khi lưu (đợt 56), nay `tools/fetch_urls.py` làm bước này (undouble); khối mã nguồn (<pre>) không có hoặc chỉ một phần trong bản trích"
---
This RFC (Request for Comment) outlines the biggest update to Next.js since it was introduced in 2016:

Nested Layouts:Build complex applications with nested routes.Designed for Server Components:Optimized for subtree navigation.Improved Data Fetching:Fetch in layouts while avoiding waterfalls.Using React 18 Features:Streaming, Transitions, and Suspense.Client and Server Routing:Server-centric routing withSPA-likebehavior.100% incrementally adoptable: No breaking changes so you can adopt gradually.Advanced Routing Patterns: Parallel routes, intercepting routes, and more.
The new Next.js router will be built on top of the recently released React 18 features. We plan to introduce defaults and conventions that allow you to easily adopt these new features and take advantage of the benefits they unlock.

## Copy link to headingTable of Contents

`app`Directory
## Copy link to headingMotivation

We've been gathering community feedback from GitHub, Discord, Reddit, and our developer survey about the current limitations of routing in Next.js. We've found that:

While the current routing system has worked well since the beginning of Next.js, we want to make it easier for developers to build more performant and feature-rich web applications.

As framework maintainers, we also want to build a routing system that is backwards compatible and aligns with the future of React.

## Copy link to headingTerminology

This RFC introduces new routing conventions and syntax. The terminology is based on React and standard web platform terms. Throughout the RFC, you'll see these terms linked back to their definitions below.

Tree:A convention for visualizing a hierarchical structure. For example, a component tree with parent and children components, a folder structure, etc.SubtreePart of the tree, starting at the root (first) and ending at the leaves (last).URL Path:Part of the URL that comes after the domain.URL Segment:Part of the URL path delimited by slashes.
## Copy link to headingHow Routing Currently Works

Today, Next.js uses the file system to map individual folders and files in the Pages directory to routes accessible through URLs. Each

pagefile exports a React Component and has an associatedroutebased on its file name. For example:Dynamic Routes:Next.js supports Dynamic Routes (including catch all variations) with the`[param].js`,`[...param].js`and`[[...param]].js`conventions.Layouts:Next.js offers support for simple component-based layouts, per-page layouts using a component property pattern, and a single global layout using a custom app.Data Fetching:Next.js provides data fetching methods (`getStaticProps`,`getServerSideProps`) which can be used at the page (route) level. These methods are used to determine if a page should be Statically Generated (`getStaticProps`) or Server-Side Rendered (`getServerSideProps`). In addition, you can use Incremental Static Regeneration (ISR) to create or update static pages after a site is built.Rendering:Next.js provides three rendering options: Static Generation, Server-Side Rendering, and Client-Side Rendering. By default, pages are statically generated unless they have a blocking data fetching requirement (`getServerSideProps`).
## Copy link to headingIntroducing the

`app`Directory
To ensure these new improvements can be incrementally adopted and avoid breaking changes, we are proposing a new directory called

`app`.
The

`app`directory will work alongside the`pages`directory. You can incrementally move parts of your application to the new`app`directory to take advantage of the new features. For backwards compatibility, the behavior of the`pages`directory will remain the same and continue to be supported.
## Copy link to headingDefining Routes

You can use the

folderhierarchy inside`app`to define routes. Arouteis a single path of nested folders, following the hierarchy from theroot folderdown to a finalleaf folder.
For example, you can add a new

`/dashboard/settings`route by nesting two new folders in the`app`directory.
## Copy link to headingRoute Segments

Each folder in the subtree represents a

route segment. Each route segment is mapped to a correspondingsegmentin aURL path.
For example, the

`/dashboard/settings`route is composed of 3 segments:`/`root segment`dashboard`segment`settings`segment
## Copy link to headingLayouts

New file convention:`layout.js`
So far, we have used folders to define the routes of our application. But empty folders do not do anything by themselves. Let's discuss how you can define the UI that will render for these routes using new file conventions.

A

layoutis UI that is shared between route segments in a subtree. Layouts do not affect URL paths and do not re-render (React state is preserved) when a user navigates between sibling segments.
A layout can be defined by default exporting a React component from a

`layout.js`file. The component should accept a`children`prop which will be populated with the segments the layout is wrapping.
There are 2 types of layouts:

Root layout:Applies to all routesRegular layout:Applies to specific routes
You can nest two or more layouts together to form

nested layouts.
## Copy link to headingRoot Layout

You can create a root layout that will apply to all routes of your application by adding a

`layout.js`file inside the`app`folder.
## Copy link to headingRegular Layouts

You can also create a layout that only applies to a part of your application by adding a

`layout.js`file inside a specific folder.
For example, you can create a

`layout.js`file inside the`dashboard`folder which will only apply to the route segments inside`dashboard`.
## Copy link to headingNesting Layouts

Layouts are

nestedby default.
For example, if we were to combine the two layouts above. The root layout (

`app/layout.js`) would be applied to the`dashboard`layout, which would also apply to all route segments inside`dashboard/*`.
## Copy link to headingPages

New file convention:`page.js`
A page is UI that is unique to a route segment. You can create a page by adding a

`page.js`file inside a folder.
For example, to create pages for the

`/dashboard/*`routes, you can add a`page.js`file inside each folder. When a user visits`/dashboard/settings`, Next.js will render the`page.js`file for the`settings`folder wrapped in any layouts that exist further up the subtree.
You can create a

`page.js`file directly inside the dashboard folder to match the`/dashboard`route. The dashboard layout will also apply to this page:
This route is composed of 2 segments:

`/`root segment`dashboard`segment
## Copy link to headingLayout and Page Behavior

`js|jsx|ts|tsx`can be used for Pages and Layouts.`page.js`.`layout.js`.mustaccept a`children`prop.
When a layout component is rendered, the

`children`prop will be populated with a child layout (if it exists further down the subtree) or a page.
It may be easier to visualize it as a layout tree where the parent layout will pick the nearest child layout until it reaches a page.

Example:
The above combination of layouts and pages would render the following component hierarchy:

## Copy link to headingReact Server Components

With this RFC, you can start using React features and incrementally adopt React Server Components into your Next.js application.

The internals of the new routing system will also leverage recently released React features such as Streaming, Suspense, and Transitions. These are the building blocks for React Server Components.

## Copy link to headingServer Components as the Default

One of the biggest changes between the

`pages`and`app`directories is that, by default,files inside`app`will be rendered on the server as React Server Components.
This will allow you to automatically adopt React Server Components when migrating from

`pages`to`app`.
## Copy link to headingClient and Server Components Convention

The

`app`folder will support server, client, and shared components, and you'll be able to interleave these components in a tree.
There is an ongoing discussion on what exactly the convention will be for defining Client Components and Server Components. We will follow the resolution of this discussion.

`.server.js`to the filename. E.g.`layout.server.js``.client.js`to the filename. E.g.`page.client.js`.`.js`files are considered shared components. Since they could be rendered on the Server and the Client, they need to respect the constraints of each context.
## Copy link to headingHooks

We'll be adding Client and Server component hooks that’ll allow you to access the headers object, cookies, pathnames, search params, etc. In the future, we'll have documentation with more information.

## Copy link to headingRendering Environments

You'll have granular control of what components will be in the client-side JavaScript bundle using the Client and Server Components convention.

By default, routes in

`app`will use Static Generation, and will switch to dynamic rendering when a route segment uses server-side hooks that require request context.
## Copy link to headingInterleaving Client and Server Components in a Route

In React, there's a restriction around importing Server Components inside Client Components because Server Components might have server-only code (e.g. database or filesystem utilities).

For example, importing the Server Component would not work:

However, a Server Component can be passed as a child of a Client Component. You can do this by

wrappingthem in another Server Component. For example:
With this pattern, React will know it needs to render

`ServerComponent`on the server before sending the result (which doesn't contain any server-only code) to the client. From the Client Component's perspective, its child will be already rendered.
In layouts, this pattern is applied with the

`children`prop so you don't have to create an additional wrapper component.
For example, the

`ClientLayout`component will accept the`ServerPage`component as its child:
## Copy link to headingData fetching

It will be possible to fetch data inside multiple segments in a route. This is different from the

`pages`directory, where data fetching was limited to the page-level.
## Copy link to headingData fetching in Layouts

You can fetch data in a

`layout.js`file by using the Next.js data fetching methods`getStaticProps`or`getServerSideProps`.
For example, a blog layout could use

`getStaticProps`to fetch categories from a CMS, which can be used to populate a sidebar component:
## Copy link to headingMultiple data fetching methods in a route

You can also fetch data in multiple segments of a route. For example, a

`layout`that fetches data can also wrap a`page`that fetches its own data.
Using the blog example above, a single post page can use

`getStaticProps`and`getStaticPaths`to fetch post data from a CMS:
Since both

`app/blog/layout.js`and`app/blog/[slug]/page.js`use`getStaticProps`, Next.js will statically generate the whole`/blog/[slug]`route asReact Server Componentsat build time - resulting in less client-side JavaScript and faster hydration.
Statically generated routes improve this further, as the client navigation reuses the cache (Server Components data) and doesn't recompute work, leading to less CPU time because you're rendering a snapshot of the Server Components.

## Copy link to headingBehavior and priority

Next.js Data Fetching Methods (

`getServerSideProps`and`getStaticProps`) can only be used in Server Components in the`app`folder. Different data fetching methods in segments across a single route affect each other.
Using

`getServerSideProps`in one segment will affect`getStaticProps`in other segments. Since a request already has to go to a server for the`getServerSideProps`segment, the server will also render any`getStaticProps`segments. It will reuse the props fetched at build time so the data will still be static, therenderinghappens on-demand on every request with the props generated during`next build`.
Using

`getStaticProps`withrevalidate (ISR)in one segment will affect`getStaticProps`with`revalidate`in other segments. If there are two revalidate periods in one route, the shorter revalidation will take precedence.
## Copy link to headingData fetching with React Server Components

The combination of Server-Side Routing, React Server Components, Suspense and Streaming have a few implications for data fetching and rendering in Next.js:

## Copy link to headingParallel data fetching

Next.js will eagerly initiate data fetches in parallel to minimize waterfalls. For example, if data fetching was

sequential, each nested segment in the route couldn't start fetching data until the previous segment was completed. Withparallelfetching, however, each segment can eagerly start data fetching at the same time.
Since rendering may depend on Context, rendering for each segment will start once its data has been fetched and its parent has finished rendering.

In the future, with Suspense, rendering could also start immediately - even if the data is not completely loaded. If the data is read before it's available, Suspense will be triggered. React will start rendering Server Components optimistically, before the requests have completed, and will slot in the result as the requests resolve.

## Copy link to headingPartial Fetching and Rendering

When navigating between sibling route segments, Next.js will only fetch and render from that segment down. It will not need to re-fetch or re-render anything above. This means in a page that shares a layout, the layout will be preserved when a user navigates between sibling pages, and Next.js will only fetch and render from that segment down.

This is especially useful for React Server Components, as otherwise each navigation would cause the full page to re-render on the server instead of rendering only the changed part of the page on the server. This reduces the amount of data transfered and execution time, leading to improved performance.

For example, if the user navigates between the

`/analytics`and the`/settings`pages, React will re-render the page segments but preserve the layouts:
## Copy link to headingRoute Groups

The hierarchy of the

`app`folder maps directly to URL paths. But it’s possible to break out of this pattern by creating a route group. Route groups can be used to:
## Copy link to headingConvention

A route group can be created by wrapping a folder’s name in parenthesis:

`(folderName)`Example: Opting a route out of a layout
To opt a route out of a layout, create a new route group (e.g.

`(shop)`) and move the routes that share the same layout into the group (e.g.`account`and`cart`). The routes outside of the group will not share the layout (e.g.`checkout`).
Before:

After:

Example: Organizing routes without affecting the URL path
Similarly, to organize routes, create a group to keep related routes together. The folders in parenthesis will be omitted from the URL (e.g.

`(marketing)`or`(shop)`).Example: Creating multiple root layouts
To create multiple root layouts, create two or more route groups at the top level of the

`app`directory. This is useful for partitioning an application into sections that have a completely different UI or experience. The`<html>`,`<body>`and`<head>`tags of each root layout can be customized separately.
## Copy link to headingServer-Centric Routing

Currently, Next.js uses client-side routing. After the initial load and on subsequent navigation, a request is made to the server for the resources of the new page. This includes the

JavaScript for every component(including components only shown under certain conditions) and their props (JSON data from`getServerSideProps`or`getStaticProps`). Once both the JavaScript and data are loaded from the server,React renders the components client-side.
In this new model, Next.js will use server-centric routing while maintaining client-side transitions. This aligns with Server Components which are evaluated on the server.

On navigation, data is fetched and React renders the components

server-side. The output from the server are special instructions (not HTML or JSON) for React on the client to update the DOM. These instructions hold theresultof the rendered Server Components meaning that no JavaScript for that component has to be loaded in the browser to render the result.
This is in contrast to the current default of Client components, which the component JavaScript to the browser to be rendered client-side.

Some benefits of server-centric routing with React Server Components include:

As users navigate around an app, the router will store the result of the React Server Component

payloadin an in-memory client-side cache. The cache is split by route segments which allows invalidation at any level and ensures consistency across concurrent renders. This means that for certain cases, the cache of a previously fetched segment can be re-used.
## Copy link to headingInstant Loading States

With server-side routing, navigation happens

afterdata fetching and rendering so it’s important to show loading UI while the data is being fetched otherwise the application will seem unresponsive.
The new router will use Suspense for instant loading states and default skeletons. This means loading UI can be shown immediately while the content for the new segment loads. The new content is then swapped in once rendering on the server is complete.

While rendering is happening:

## Copy link to headingDefault loading skeletons

Suspense boundaries will be automatically handled behind-the-scenes with a new file convention called

`loading.js`.Example:
You will be able to create a default loading skeleton by adding a

`loading.js`file inside a folder.
The

`loading.js`should export a React component:
This will cause all segments in the folder to be wrapped in a suspense boundary. The default skeleton will be used when the layout is first loaded and when navigating between sibling pages.

## Copy link to headingError Handling

Error boundaries are React components that catch JavaScript errors anywhere in their child component tree.

## Copy link to headingConvention

You'll be able to create an Error Boundary that will catch errors within a subtree by adding a

`error.js`file and default exporting a React Component.
The Component will be shown as a fallback if an error is thrown within that subtree. This component can be used to log errors, display useful information about the error, and functionality to attempt to recover from the error.

Due to the nested nature of segments and layouts, creating Error boundaries allows you to isolate errors to those parts of the UI. During an error, layouts above the boundary will remain interactive and their state will be preserved.

## Copy link to headingTemplates

Templates are similar to Layouts in that they wrap each child Layout or Page.

Unlike Layouts that persist across routes and maintain state, templates create a new instance for each of their children. This means that when a user navigates between route segments that share a template, a new instance of the component is mounted.

## Copy link to headingConvention

A template can be defined by exporting a default React component from a

`template.js`file. The component should accept a`children`prop which will be populated with nested segments.
## Copy link to headingExample

The rendered output of a route segment with a Layout and a Template will be as such:

## Copy link to headingBehavior

There may be cases where you need to mount and unmount shared UI, and templates would be a more suitable option. For example:

`useEffect`(e.g logging page views) and`useState`(e.g a per-page feedback form)
For example, consider the design of a nested layout with a bordered container that should be wrapped around every sub-page.

You could put the container inside the parent layout (

`shop/layout.js`):
But any enter/exit animations wouldn’t play when switching pages because the shared parent layout doesn’t re-render.

You could put the container in every nested layout or page:

But then you’d have to manually put it in every nested layout or page which can be tedious and error-prone in more complex apps.

With this convention, you can share templates across routes that create a new instance on navigation. This means DOM elements will be recreated, state will not be preserved, and effects will be re-synchronized.

## Copy link to headingAdvanced Routing Patterns

We plan to introduce conventions to cover edge cases and allow you to implement more advanced routing patterns. Below are some examples we have been actively thinking about:

## Copy link to headingIntercepting Routes

Sometimes, it may be useful to intercept route segments from within other routes. On navigation, the URL will be updated as normal, but the intercepted segment will be shown within the current route’s layout.

## Copy link to headingExample

Before:Clicking the image leads to a new route with its own layout.After:By intercepting the route, clicking the image now loads the segment within the current route’s layout. E.g. as a modal.
To intercept the

`/photo/[id]`route from within`/[username]`segment, create a duplicate`/photo/[id]`folder inside the`/[username]`folder, and prefix it with the`(..)`convention.
## Copy link to headingConvention

`(..)`- will match the route segment one level higher (sibling of the parent directory). Similar to`../`in relative paths.`(..)(..)`- will match the route segment two levels higher. Similar to`../../`in relative paths.`(...)`- will match the route segment in the root directory.
## Copy link to headingDynamic Parallel Routes

Sometimes it may be useful to show two or more leaf segments (

`page.js`) in the same view that can be navigated independently.
Take for instance two or more tab groups within the same dashboard. Navigating one tab group should not affect the other. The combinations of tabs should also be correctly restored when navigating backwards and forwards.

## Copy link to headingConvention

By default, layouts accept a prop called

`children`which will contain a nested layout or a page. You can rename the prop by creating a named "slot" (a folder that includes the`@`prefix) and nesting segments inside it.
After this change, the layout will receive a prop called

`customProp`instead of`children`.
You can create parallel routes by adding more than one named slot at the same level. In the example below, both

`@views`and`@audience`are passed as props to the analytics layout.
You can use the named slots to display leaf segments simultaneously.

When the user first navigates to

`/analytics`, the`page.js`segment in each folder (`@views`and`@audience`) are shown.
On navigation to

`/analytics/subscribers`, only`@audience`is updated. Similarly, only`@views`are updated when navigating to`/analytics/impressions`.
Navigating backwards and forwards will reinstate the correct combination of parallel routes.

## Copy link to headingCombining Intercepting and Parallel Routes

You can combine intercepting and parallel routes to achieve specific routing behaviors in your application.

Example
For example, when creating a modal, you often need to be aware of some common challenges, such as:

You may want the modal to update the URL when it opens, and backwards/fowards navigation to open and close the modal. Additionally, when sharing the URL, you may want the page to load with the modal open and context behind it or you may want the page to load the content without the modal.

A good example of this are photos on social media sites. Usually, photos are accessible within a modal from the user's feed or profile. But when sharing the photo, they shown directly on their own page.

By using conventions, we can make the modal behavior map to routing behavior by default.

Consider this folder structure:

With this pattern:

`/photo/[id]`is accessible through an URL within its own context. It's also accessible within a modal from within the`/[username]`route.`/photo/id`route instead of showing the modal.
In

`/@modal/(..)photo/[id]/page.js`, you can return the content of the page wrapped in a modal component.
## Copy link to headingConditional Routes

Sometimes, you may need dynamic information like data or context to determine what route to show. You can use parallel routes to conditionally load one route or another.

Example
In the example above, you can return either the

`user`or`team`route depending on the slug. This allows you to conditionally load the data and match the sub-routes against one option or the other.
## Copy link to headingConclusion

We're excited about the future of layouts, routing, and React 18 in Next.js. Implementation work has begun and we'll announce the features once they are available.

Leave comments and join the conversation on GitHub Discussions.
