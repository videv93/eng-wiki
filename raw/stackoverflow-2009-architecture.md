---
title: "Stack Overflow architecture"
company: "Stack Overflow"
year: 2009
url: http://highscalability.com/blog/2009/8/5/stack-overflow-architecture.html
fulltext: true
---
## [Stack Overflow Architecture](/blog/2009/8/5/stack-overflow-architecture.html)

**Update 2**: [Stack Overflow Architecture Update - Now At 95 Million Page Views A Month](http://highscalability.com/blog/2011/3/3/stack-overflow-architecture-update-now-at-95-million-page-vi.html) 

**Update:** Startup – ASP.NET  [MVC, Cloud Scale & Deployment](http://www.emadibrahim.com/2009/08/05/startup-asp-net-mvc-cloud-scale-deployment/) shows an interesting alternative approach for a Windows stack using ServerPath/GoGrid for a dedicated database machine, elastic VMs for the front end, and a free load balancer.


[Stack Overflow](http://stackoverflow.com/) is a much loved programmer question and answer site written by two guys nobody has ever heard of before. Well, not exactly. The site was created by top programmer and blog stars [Jeff Atwood](http://www.codinghorror.com/blog/) and [Joel Spolsky](http://www.joelonsoftware.com/). In that sense Stack Overflow is like a celebrity owned restaurant, only it should be around for a while. Joel estimates 1/3 of all the programmers in the world have used the site so they must be serving up something good.

I fell in deep like with Stack Overflow for purely selfish reasons, it helped me solve a few difficult problems that were jabbing my eyes out with pain. I also appreciate their no-apologies anthropologically based design philosophy. Use design to engineer in the behaviours you want to encourage and minimize the responses you want to discourage. It's the conscious awareness of the mechanisms that creates such a satisfying synergy.

What is key about the Stack Overflow story for me is the strong case they make for scale up as a viable solution for a certain potentially large class of problems. The publicity these days is all going scale out using [NoSQL databases](http://highscalability.com/it-must-be-crap-relational-dabases-week). 

If you need to Google scale then you really have no choice but to go the NoSQL direction. But Stack Overflow is not Google and neither are most sites. When thinking about your design options keep Stack Overflow in mind. In this era of multi-core, large RAM machines and advances in [parallel programming techniques](http://highscalability.com/learn-how-exploit-multiple-cores-better-performance-and-scalability), scale up is still a viable strategy and shouldn't be tossed aside just because it's not cool anymore. Maybe someday we'll have the best of both worlds, but for now there's a big painful choice to be made and that choice decides your fate.

Joel boasts that for 1/10 the hardware they have performance comparable to similarly size sites. He wonders if these other sites have good programmers. Let's see how they did it and you be the judge.

Site: [http://stackoverflow.com](http://stackoverflow.com)

## The Stats

[BizSpark program. My impression is they pay about $11K for OS and SQL licensing.](http://www.microsoft.com/BizSpark)

[StackExchange](http://stackexchange.com/)as a white label and self hosted version of Stack Overflow, and perhaps develop some sort of programmer rating system.

## Platform

\- 2 x Lenovo ThinkServer RS110 1U

\- 4 cores, 2.83 Ghz, 12 MB L2 cache

\- 500 GB datacenter hard drives, mirrored

\- 8 GB RAM

\- 500 GB RAID 1 mirror array

\- 1 x Lenovo ThinkServer RD120 2U

\- 8 cores, 2.5 Ghz, 24 MB L2 cache

\- 48 GB RAM

[superuser.com](http://superuser.com). All together the servers also run

[Stack Overflow](http://StackOverflow.com),

[Server Fault](http://serverfault.com/), and

[Super User](http://superuser.com/).

## Lessons Learned

This is a mix of lessons taken from Jeff and Joel and comments from their posts.
It's true there's not much about their architecture here. We know about their machines, their tool chain, and that they use a two-tier architecture where they access the database directly from the web server code. We don't know how they implement tags, etc. If interested you'll be able to glean some of this information from an

[explanation of their schema](http://sqlserverpedia.com/wiki/Understanding_the_StackOverflow_Database_Schema).

## Discussion

As an architecture profile candidate Stack Overflow has earned two important HighScalability
[badges](http://blog.stackoverflow.com/2008/07/stack-overflow-badge-feedbac/): the Microsoft Stack Badge and and the Scale Up Badge. Both controversial and interesting topics of discussion.

### Microsoft Stack Badge

The Microsoft Stack Badge was earned because Stack Overflow uses the entire Microsoft Stack: OS, database, C#, Visual Studio, and ASP .NET. People are always interested in how MS compares to LAMP, but I don't have many case studies to show them.
Markus Frind of

[Plenty of Fish](http://highscalability.com/plentyoffish-architecture)fame is often used as a Microsoft stack poster child, but since he explicitly uses as little of the stack as possible he's not really a good example. Stack Overflow on the other hand is brash in proclaiming their love for MS, even when that love is occasionally spurned.

It's hard to separate out the Microsoft stack and the scale up approach because for licensing reasons they tend to go together. If you find yourself in the position of transitioning from scale up to scale out by adding dozens of cores, MS licensing will bite you.

Licensing aside I personally find C#, Visual Studio, and .Net a very productive environment. C#/.Net is at least as good as Java/JVM. ASP .NET has always been a confusing mess to me. The knock against SQL Server is you have to pay for it and if that doesn't bother you then it's a solid choice. The Windows OS may not be as solid as other alternatives but it works well enough.

So for a scale up solution a Microsoft stack works, especially if you are already Windows centric.

### Scale Up Badge

This won't be a reenactment of the scale out vs scale up vs rent vs buy wars. For a thorough discussion of these issues please take a look at
[Scaling Up vs. Scaling Out](http://www.codinghorror.com/blog/archives/001279.html)and

[Server Hosting — Rent vs. Buy?](http://blog.stackoverflow.com/2008/12/server-hosting-rent-vs-buy/). If you aren't confused and if your head doesn't hurt after reading all that then you haven't properly understood the material :-)

The Scale Up Badge was awarded because Stack Overflow uses a scale up strategy to meet their scaling requirements. When they reach a limit they scale vertically by buying a bigger machine and adding more memory.

Stack Overflow is in the sweet spot for scale up. It's not too large, but with an Alexa ranking of 1,666 and 16 million page views a month it's still a substantial site. Not Google scale, and probably will never have to be, but those are numbers many sites would be thrilled to have. Yet they aren't uploading large amounts of media. They aren't dealing with billions of tweets across complex social networks with millions of users. Their number of users is self limiting. And there are still directions they can take if they need to scale (caching, more web servers, faster disks, more denormalization, more memory, some partitioning, etc). All-in-all it's a well done and very useful two-tier CRUD application.

### NoSQL is Hard

So should Stack Overflow have scaled out instead of up, just in case?
What some don't realize is NoSQL is hard. Relational databases have many many faults, but they make a lot of common tasks simple while hiding both the cost and complexity. If you want to know how many black Prius cars are in inventory, for example, then that's pretty easy to do.

Not so with most NoSQL databases (I'll speak generally here, some NoSQL databases have more features than others). You would have program a counter of black Prius cars yourself, up front, in code. There are no aggregate operators. You must maintain secondary indexes. There's no searching. There are no distributed queries across partitions. There's no Group By or Order By. There are no cursors for easy paging through result sets. Returning even 100 large records at time may timeout. There may be quotas that are very restrictive because they must limit the amount of IO for any one operation. Query languages may lack expressive power.

The biggest problem of all is that transactions can not span arbitrary boundaries. There are no ACID guarantees beyond a single record or small entity group. Once you wrap your head around what this means for the programmer it's not a pleasant prospect at all. References must be manually maintained. Relationships must be manually maintained. There are no cascading deletes that act correctly during a failure. Every copy of denormalized data must be manually tracked and updated taking into account the possibility of partial failures and externally visible inconsistency.

All this functionality must be written manually by you in your code. While flexibility to write your own code is great in an OLAP/map-reduce situation, declarative approaches still cover a lot of ground and make for much less brittle code.

What you gain is the ability to write huge quantities of data. What you lose is complacency. The programmer must be very aware at all times that they are dealing with a system where it costs a lot to perform distribute operations and failure can occur at anytime.

All this may be the price of building a truly scalable and distributed system, but is this really the price you want to pay?

### The Multitenancy Problem

With
[StackExchange](http://www.stackexchange.com/)Stack Overflow has gone into the multi-tenancy business. They are offering StackExchange either self-hosted or as a hosted white label application.

It will be interesting to see if their architecture can scale to handle a large number of sites.

[Salesorce is the king of multitenancy](http://www.salesforce.com/au/assets/pdf/Force.com_Multitenancy_WP_101508.pdf)and although it's true they use Oracle as their database, they basically use very little of Oracle and have written their own table structure, indexing and query processor on top of Oracle. All in order to support multitenancy.

Salesforce went extreme because supporting a lot of different customers is way more difficult than it seems, especially once you allow customization and support versioning.

Clearly all customers can't run in one server for security, customization, and scaling reasons.

You may think just create a database for each customer, share a server for a certain number of customers, and then add more servers as needed. As long as a customer doesn't need more than one server you are golden.

This doesn't seem to work well in practice. Oddly database managers aren't optimized for adding or updating databases. Creating databases is a heavyweight operation and can degrade performance for existing customers as system locks are taken. Upgrade issues are also problematic. Adding columns locks tables which causes problems in high traffic situations. Adding new indexes can also take a very long time and degrade performance. Plus each customer will likely have specializations that makes upgrading even more complicated.

To get around these problems Salesforce's Craig Weissman, Chief Architect, created an innovative approach where tables are not created for each customer. All data from all customers is mapped into the same data table, including indexes. The schema for that table looks something like orgid, oid, value0, value1...value500. "orgid" is the organization ID and is how data is never mixed up. It's a very wide and sparse table, which Oracle seems to handle well. Hundreds and hundreds of "tables" and custom fields are mapped into the data table.

With this approach Salesforce has no option other than to build their own infrastructure to interpret what's in that table. Oracle is left to handle transactions, concurrency, and deadlock detection. The advatange is because there's an interpreted layer handling versions and upgrades is relatively simple because the handling logic can be baked in. Strange but true.

## Related Articles

This list includes a number of posts by Jeff as he chronicles their journey with Stack Overflow. Jeff is wonderful about being open about what they are doing and why. The comment threads are often tremendous. There's a lot to learn.
[Learning from StackOverflow.com](http://www.youtube.com/watch?v=NWHfY_lvKIQ)by Joel Spolsky

[Scaling Up vs. Scaling Out: Hidden Costs](http://www.codinghorror.com/blog/archives/001279.html)by Jeff Atwood

[What Was Stack Overflow Built With?](http://blog.stackoverflow.com/2008/09/what-was-stack-overflow-built-with/)

[New Stack Overflow Server Glamour Shots](http://blog.stackoverflow.com/2009/01/new-stack-overflow-server-glamour-shots/)

[New Stack Overflow Servers Ready](http://blog.stackoverflow.com/2009/01/new-stack-overflow-servers-ready/)

[Server Hosting — Rent vs. Buy?](http://blog.stackoverflow.com/2008/12/server-hosting-rent-vs-buy/)- this is a very informative discussion the pros and cons of renting vs buying.

[Rent vs. Buy (or EC2 vs. building your own iron)](http://friism.com/rent-vs-buy-or-ec2-vs-building-your-own-iron)by Michael Friis

[Oh, You Wanted "Awesome" Edition](http://www.codinghorror.com/blog/archives/001283.html)- We recently upgraded our database server to 48 GB of memory -- because hardware is cheap, and programmers are expensive.

[Our Backup Strategy - Inexpensive NAS](http://blog.stackoverflow.com/2009/02/our-backup-strategy-inexpensive-nas/)

[The Economics of Bandwidth](http://www.codinghorror.com/blog/archives/000783.html)

[Understanding the StackOverflow Database Schema](http://sqlserverpedia.com/wiki/Understanding_the_StackOverflow_Database_Schema)by Brent Ozar

[Server Speed Tests](http://blog.stackoverflow.com/2009/02/server-speed-tests/)- new hardware 2x slower - it was the network.

[ASP.NET MVC: A New Framework for Building Web Applications](http://channel9.msdn.com/pdc2008/PC21/)

[Three key things to know about moving MySQL into the cloud](http://www.mysqlperformanceblog.com/2009/07/13/what_problems_will_i_have_migrating_into_the_cloud/#)by morgan

[NoSQL Conference](http://blog.oskarsson.nu/2009/06/nosql-debrief.html)

[Decline of the Enterprise Data Warehouse](http://www.roadtofailure.com/2009/07/10/decline-of-the-enterprise-data-warehouse/)by Bradford Stephens

[Webinar: Multitenant Magic - Under the Covers of the Force.com Data Architecture](http://wiki.developerforce.com/index.php/Multitenancy_Webinar)by Craig Weissman, Chief Architect, salesforce.com.

## Reader Comments (33)

"All-in-all it's a well done and very useful two-tier CRUD application."

It's kind of unfair to call StackOverflow a CRUD application IMO.

This was a really great article, thanks! Btw, I'm pretty sure StackOverflow uses ASP.NET MVC, which is a lot less confusing than the original version you might be familiar with.

"Licensing aside I personally find C#, Visual Studio, and .Net a very productive environment. C#/.Net is at least as good as Java/JVM."

I'm also taller than a puppy, softer than a rock, and warmer than Antarctica!

Unfortunately, the Facebook stats of 77 million unique users per month is wrong.

That exact stat is not available from Facebook, but they do say that 120 million users login at least once per every day. So their unique monthly user count is definitely higher than 120 million. So you've understated Facebook's traffic by at least half.

What is most surprising about Facebook, is that they handle 1 billion photo uploads per month.

http://www.facebook.com/press/info.php?statistics

Great post, well put together and nicely argued.

i.e. You expertly managed to thread the needle between various language/platform/architecture stacks.

Don't get me wrong, I like watching me some religious software wars, but in this case you've done an excellent job of summarizing the content and vibe of the Stack Overflow podcast.

"Licensing aside I personally find C#, Visual Studio, and .Net a very productive environment. C#/.Net is at least as good as Java/JVM."

C# and .Net are charming, but Visual Studio is a bug ridden, feature-free, slow, inextensible glorified

text editor. They are yet to get to where the free/OSS Java IDEs were five years ago in terms of improving developer productivity, let alone the paid ones (one?). Of course, today, Eclipse and IntelliJ IDEA (the OSS and paid Java IDEs I'm referring to) are practically neck to neck in terms of features, but that's another story.
I also observe that while Jeff Atwood and Joel Spolsky are deploying on a pure MS stack (which is a pretty powerful one with the possible exception of IIS), they aren't

developingentirely on one.
They have shown rare wisdom for a MS shop in using SVN and avoiding Team Foundation Server and Visual Source Safe as their SCM, for example. They're also using jQuery for their javascript, which certainly isn't an MS offering.

I'd be curious to know what they use for their build (Nant? Rake? MSBuild?), their continuous integration (CC.Net? Hudson? CC.rb? TFS?), IDE extensions/plugins (Resharper?) and their unit testing (NUnit?).

Hi

Your random stats have no proof? "9 million active programmers ".. It is commonly knowledge that this statistic is unknown.

"ASP .NET has always been a confusing mess to me. " - asp.net webforms is one of the best development platforms around, it just takes some skills/knowledge to master. I am sure some php/ruby hacker kids would argue this.

16 million pages a month ???

With this kind of trafic, how can we learn anything from a scalability point of view ?

Going from one server to two servers is not scaling, it is adding redundancy.

Let's talk scalability when they get a decent amount of trafic.

PHP is the way to go. small, async calls are the only way to interact with the server. no full page reloads if you can avoid it.

Am I reading that they have a Single-Point-of-Failure in their database?

What happens when that box goes down? Site is down?

16 million pages I have in 8 hours. We use IIS 6.0 + .Net + MSSQL 2008.

The another MSSQL 2008 server has an average 3000 transaction per second and on peak

Have 8000 transaction per second.

16 million pages I have in 8 hours. We use IIS 6.0 + .Net + MSSQL 2008.

The another MSSQL 2008 server has an average 3000 transaction per second and on peak

have 8000 transaction per second.

I have a completely different opinion about this. I think that VS is quite stable compared with Eclipse, that frizzes frequently. Not to mention usability.

One case I would like to see is a scalability case using C#/Mono/MonoDevelop.

Darn, where is the up vote button?

Highly extensive and useful essay.

In my company, we use MS stack. For a different application, I was looking at emplying a MS solution. Now I will look at it with pinch of salt.

MS Solution is entirely different than a relative Google solution (linux).

Fog Creek Software, which is developing the hosted StackExchange product, has some experience with multitenancy with the hosted version of their FogBugz product. I believe FogBugz takes the multiple database approach.

@Todd: "C#/.Net is at least as good as Java/JVM. ASP .NET has always been a confusing mess to me." - They use ASP.NET MVC, which is completely different to webforms (i.e. asp.net). (I also hated webforms too!)

@Sidu: "C# and .Net are charming, but Visual Studio is a bug ridden, feature-free, slow, inextensible glorified text editor." I've used both VS and Eclipse extensively, and can tell just by reading your post that you have not ;)

@Travis: "PHP is the way to go. small, async calls are the only way to interact with the server. no full page reloads if you can avoid it." ASP.NET MVC is just as well suited to AJAX as PHP (more so in my opinion, unless you are using a PHP framework). Hell, async calls were still possible with webforms (altough a bit nasty ;)

Our site is currently fluctuating between 600-700 in Alexa stat rank, and serves on average 144 million page views per month. We use WAMP (IIS 6.0, .NET 3.5, SQL Server 2005) and have no issues at all.

WAMP is seriously underrated.

I'll throw another out there for the .NET stack. Our web app sees upwards of 50M page views per day, and is built on the .NET stack (Win2K3, IIS 6.0, .NET 3.5, SQL Server 2005). We're even using the webforms model, although working toward MVC. We're running 16 servers in the farm, so each is handling around 3-4M views/day.

@Anonymous1: "We use WAMP (IIS 6.0, .NET 3.5, SQL Server 2005)" - that's not WAMP (i.e. win+apache), thats WINS. But I agree it's underrated ;)

@Anonymous2: "We're running 16 servers in the farm, so each is handling around 3-4M views/day." - Any chance you could share some topology info with us? I'm always interested to see what the webserver/DBserver balance looks like with the windows stack.

I am still trying to find it. :)

The wiki article "Understanding the StackOverflow Database Schema" is by me, not by Greg Low. Greg's just the featured editor in the sidebar - we rotate out different editors every couple of weeks.

This modest scale demonstrates that in fact, the Microsoft stack is very efficient if used properly. I have long suspected this - ASPNET w/ MSSQL is quite performant and modest scale which is nice because it avoids a lot of work trying to scale out.

Plus the machines quoted aren't exactly hardcore.

Of course StackOverflow.com would have serious problems if it needed to scale up by 10x, but as 1/3 of programmers already use it, that's not really going to happen :)

What type of caching software do they use? memcache? MS Velocity?
