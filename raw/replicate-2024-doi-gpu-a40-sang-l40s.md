---
title: "NVIDIA L40S GPUs are here"
company: "Replicate"
year: 2024
url: https://replicate.com/blog/nvidia-l40s-gpus-are-here
fulltext: true
---
# NVIDIA L40S GPUs are here

Today we added NVIDIA L40S GPUs to our [supported hardware types](https://replicate.com/pricing). These new GPUs are around 40% faster than A40 GPUs.

We’re also going to be removing support for A40 GPUs. We will begin migrating all existing models and deployments from A40 GPUs to L40S GPUs over the coming weeks. You’ll continue to pay the same price for your private models and deployments, but you might pay more if you’re using public models or training models on A40 GPUs.

You can now run L40S GPUs for any [new models](https://replicate.com/docs/topics/models/create-a-model), [existing models](https://replicate.com/docs/topics/models/hardware), or [deployments](https://replicate.com/docs/topics/deployments). To learn how to change the hardware type for your models and deployments, [check out the docs](https://replicate.com/docs/topics/models/hardware).

Starting today, you have the option to [switch any of your existing models and deployments to L40S GPUs](https://replicate.com/docs/topics/models/hardware), but you are not required to do so. If you choose not to switch, your models and deployments will continue to run on A40 GPUs for another few weeks until we migrate them to L40S GPUs.

## 

To give you better performance per dollar, we will begin migrating all existing models and deployments from A40 GPUs to L40S GPUs over the coming weeks:

- **2024-12-02: Public model migration.** We will begin migrating all *public* models running on A40 GPUs, and will finish migrating all models by 2024-12-04.
- **2024-12-09: Private model and deployment migration.** We will begin migrating all *private* models and deployments running on A40 GPUs, and will finish migrating all models by 2024-12-11. A40 GPUs will no longer be available after this date.

## 

The L40S GPUs are [more expensive per second](https://replicate.com/pricing) than the A40 GPUs, but they are also faster.

Our benchmarks across the highest-usage A40 models today show a [\~40% median speed improvement](https://observablehq.com/d/72549bf2858302e5) when migrating from A40 GPUs to L40S GPUs. For more detail, see our [Observable notebook](https://observablehq.com/d/72549bf2858302e5) which covers our benchmarking methodology, collection methods, and results.

How much you’ll pay if your models are migrated for L40S GPUs depends on what you’re using them for:

- **Private models and deployments:** If you’re currently using A40 GPUs for private models or deployments, this is all good news: you’ll continue to pay the same price you pay today after we’ve migrated them to L40S GPUs. Because these new GPUs are faster, your bill will probably go down, and at worst stay the same.
- **Public models and training:** If you’re using public models or training models on A40 GPUs, you’ll pay the new price of $3.51 per hour for L40S GPUs.
  - If you’re using standard A40s, the price per hour of L40S GPUs is 70% higher per hour, but they’re about 40% faster, so you can expect your bill to stay roughly the same. (1.7 × 0.6 ≈ 1)
  - If you’re using large A40s, the price per hour of L40S GPUs is 34% higher per hour, but they’re about 40% faster, so you can expect your bill to go down by about 20%. (1.34 × 0.6 ≈ 0.8)

To compare the performance and pricing of all our available hardware types, visit [replicate.com/pricing](https://replicate.com/pricing).

## 

If you have deployments that are using A40 GPUs, you will need to decrease their minimum instances to avoid being charged more.

For example, if your deployment is running **10 minimum instances** on A40 GPUs, you should change your deployment configuration to **6 minimum instances** when you switch to L40S GPUs, as they are approximately 40% faster.

You can [edit your deployment configuration on the web](https://replicate.com/docs/topics/models/hardware#edit-deployment-hardware-on-the-web) or use the [HTTP API](https://replicate.com/docs/topics/models/hardware#edit-deployment-hardware-using-the-api).

If you’re not sure how to best configure your deployments, email us at [support@replicate.com](mailto:support@replicate.com).
