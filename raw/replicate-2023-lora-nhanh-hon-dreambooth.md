---
title: "Introducing LoRA: A faster way to fine-tune Stable Diffusion"
company: "Replicate"
year: 2023
url: https://replicate.com/blog/lora-faster-fine-tuning-of-stable-diffusion
fulltext: true
---
# Introducing LoRA: A faster way to fine-tune Stable Diffusion

Last year, [DreamBooth](https://replicate.com/blog/dreambooth-api) was released. It was a way to train Stable Diffusion on your own objects or styles.

A few short months later, [Simo Ryu](https://twitter.com/cloneofsimo) has created [a new image generation model](https://github.com/cloneofsimo/lora) that applies a technique called LoRA to Stable Diffusion. Similar to DreamBooth, LoRA lets you train Stable Diffusion using just a few images, and it generates new output images with those objects or styles. Unlike DreamBooth, LoRA is *fast*: While DreamBooth takes around twenty minutes to run and produces models that are several gigabytes, LoRA trains in as little as eight minutes and produces models that are around 5MB.

LoRA stands for Low-Rank Adaptation, a mathematical technique to reduce the number of parameters that are trained. You can think of it like creating a diff of the model, instead of saving the whole thing. LoRA was developed by researchers at Microsoft, and Simo has applied it to Stable Diffusion. Check out [the README for Simo’s inference model on GitHub](https://github.com/cloneofsimo/lora#lengthy-introduction) and [the paper on arXiv](https://arxiv.org/abs/2106.09685) to learn more about how it works.

We’ve been collaborating with Simo to get LoRA up on Replicate. You can now train LoRA models in the cloud with a single API call. Unlike DreamBooth where you had to wait for a model to push and boot up, LoRA predictions run instantly with no [cold boots](https://replicate.com/docs/how-does-replicate-work#cold-boots).

## 

LoRA has a few differences from DreamBooth that make it especially appealing as an alternative:

- **Faster training**: Training a new concept with LoRA takes just a few minutes.
- **Smaller outputs**: Trained LoRA outputs are much smaller than DreamBooth outputs. This makes them easier to share, store, and re-use.
- **Multiple concepts**: You can combine multiple trained concepts in a single image. (This feature is still experimental, but we’re working on improving it. 🧪)
- **Faster image generation**: When you train your own DreamBooth model on Replicate, the model only stays warm when you’re actively using it. With LoRA, you’re not running your own model, but rather running the one [cloneofsimo/lora](https://replicate.com/cloneofsimo/lora) model, which is always on and ready to serve predictions.
- **Better at styles, worse at faces.** Based on our experimentation, LoRA seems to do a better job at styles than DreamBooth, but faces aren’t as good. They are stuck in uncanny valley, rather than looking precisely like the person. Your results might be better than ours though, so let us know how you get on.

## 

🐴 To get an idea of what’s possible, check out the [LoRA examples page](https://replicate.com/replicate/lora/examples), where you can play around with some of our pretrained concepts like Bob Ross, Pokemon, South Park, Caravaggio, and more.

To train your own reusable LoRA concept, you’ll do the following:

1. Gather training images in a zip file.
2. Upload your training images to a publicly accessible URL.
3. Use one of LoRA’s training models to **train your concept**.
4. Save the URL of your trained output.
5. Use LoRA’s prediction model to **generate new images** with your trained concept.

## 

To train a new LoRA concept, create a zip file with a few images of the same face, object, or style. 5-10 images are enough, but for styles you may get better results if you have 20-100 examples. Many of the [recommendations for training DreamBooth](https://github.com/nitrosocke/dreambooth-training-guide) also apply to LoRA. The training images can be JPGs or PNGs.

💡 Give your zip file a meaningful name, as it will be included as part of the filename of the trained output. This will make it easier to identify and differentiate from other training outputs later.

## 

LoRA’s training model expects your images to be accessible over HTTP at a public URL. You can use a service like Google Drive, Amazon S3, or GitHub Pages to host your zip file.

## 

There are two LoRA training models on Replicate:

- [**replicate/lora-training**](https://replicate.com/replicate/lora-training) has preset options for face/object/style that we’ve found to be optimal for those use cases.
- [**replicate/lora-advanced-training**](https://replicate.com/replicate/lora-advanced-training) lets you set the options yourself if you want full control of the model.

Start by using the lora-training model to train your concept. Here’s an example Python script that uses the training model to train a new concept:

```
import replicate
# Zip file containing input images, hosted somewhere on the internet
zip_url = "https://my-storage/my-input.zip"
# Train the model
lora_url = replicate.run(
    "replicate/lora-training:b2a308762e36ac48d16bfadc03a65493fe6e799f429f7941639a6acec5b276cc",
    input={"instance_data": zip_url, "task": "style"}
)
```
## 

The output of each training run is a single `.safetensors` file at an HTTPS URL that we host indefinitely.

For example, `https://replicate.delivery/pbxt/S8wVSt0vXr5mEFDjP5XkmMPjLPCaDmv1Rw6AzRMDEhoFqqGE/tmp_fs4evyhbob-ross.safetensors`

Copy the URL of that trained concept file from your prediction response so you can use it as an input to LoRA’s prediction model.

## 

Now that you’ve got a trained concept, it’s time to generate some new images! You can generate an image based on a single trained concept, or use multiple trained concepts together.

The prediction model [replicate/lora](https://replicate.com/replicate/lora) requires two inputs:

- `prompt`: A prompt that contains the string `<1>` where the trained concept should be, e.g. `an astronaut riding a horse in the style of <1>`. Use `<2>`, `<3>` if you’re passing multiple URLs to the `lora_urls` input.
- `lora_urls`: The URL or URLs of your trained LoRA concept(s) you copied in the previous step. You can pass a single URL, or a list of URLs separated by a pipe character `|`. Passing multiple URLs allows you to combine multiple concepts into a single image.

You can run LoRA’s prediction model [from your browser](https://replicate.com/cloneofsimo/lora):


You can also run [LoRA’s prediction model using Replicate](https://replicate.com/cloneofsimo/lora/api). Here’s an example Python script that uses the API to generate a new image:

```
import replicate
lora_url = "https://replicate.delivery/pbxt/S8wVSt0vXr5mEFDjP5XkmMPjLPCaDmv1Rw6AzRMDEhoFqqGE/tmp_fs4evyhbob-ross.safetensors"
output_url = replicate.run(
    "replicate/lora:97ec1b97e5e6a6476e45ba7211d368509bbf39c30a927e39637f3cb98b36ac91",
    input={
        "prompt": "a painting of dinosaur in the style of <1>",
        "lora_urls": lora_url,
    },
)
```
## 

In the next couple of weeks we’ll add support for training LoRA on Stable Diffusion 2.1, inpainting, and other cool things. Let us know your ideas!

If you want to share your LoRA models with the community or see what others come up with, [join the **#lora channel** in our Discord](https://discord.gg/replicate).
