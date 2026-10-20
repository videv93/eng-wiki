---
title: "Evolution of the PyTorch Media Processing Landscape"
company: "PyTorch"
year: 2026
url: https://pytorch.org/blog/evolution-of-the-pytorch-media-processing-landscape/
fulltext: true
---
### Featured projects

### TL;DR

If you need to *decode or encode* media, whether it’s images, video, or audio, use [**TorchCodec**](https://github.com/pytorch/torchcodec). If you need to *transform* media, use [**TorchVision**](https://github.com/pytorch/vision) for images and video, and [**TorchAudio**](https://github.com/pytorch/audio) for audio. Everything else that used to live in these libraries (models, datasets, etc.) is better served today by the wider ecosystem, for example the HuggingFace libraries.

Images, video and audio are now central to a lot of model development, from vision-language models to diffusion models that generate images and video. Training these models means decoding media into tensors and transforming them, and generative models then need to encode their outputs back into media files. Over the last two years we have consolidated PyTorch’s media stack across three libraries: [**TorchCodec**](https://github.com/pytorch/torchcodec), [**TorchVision**](https://github.com/pytorch/vision), and [**TorchAudio**](https://github.com/pytorch/audio). This post describes where things landed, and why.

## Before and now

### TorchCodec: the one place for decoding and encoding

A few years ago, media decoding and encoding capabilities were scattered and partially duplicated across TorchVision and TorchAudio, with each one building its own stack. TorchVision had multiple entry points (`io.read_video()` and `io.VideoReader()`), spread across three backends: PyAV in Python, a C++ FFmpeg backend, and a CUDA/NVCUVID backend. Only the PyAV backend was available out-of-the-box, as the two other backends required building from source, and were tied to a specific FFmpeg version. TorchAudio had `StreamReader` and `StreamWriter` for video and audio, and additional audio decoding utils with various backends (`FFmpeg`, `libsoundfile`, `libsox`). Image decoding lived in TorchVision.

In response to this, we have consolidated all decoding and encoding capabilities for media to live in TorchCodec: images, video, and audio, on CPU and CUDA. The APIs that used to live in TorchVision or TorchAudio are deprecated, or removed. We did this for three reasons:

**One centralized location for users.** With all media I/O in TorchCodec, users no longer have to work out which library happens to offer the decoder they need, and they get a library designed as a whole rather than a set of independent APIs.

**Performance optimizations.** A single centralized place also means that our development effort goes into one library, instead of being spread across many. When decoding and encoding lived in several implementations, it was never obvious which one deserved the optimization work. Now it is, and anything we make faster in TorchCodec makes everyone faster. TorchCodec is generally more performant than the previous implementations we had in TorchVision and TorchAudio, particularly for CUDA video decoding.

**Maintenance and dependencies.** Media I/O involves a lot of dependencies: six major FFmpeg versions (4 through 9 at the time of writing), NVIDIA’s codec SDK for GPU decoding, and one library per image format (`libjpeg`, `libpng`, etc.), each with its own licensing rules about what we can ship. On top of that, none of them are pure Python dependencies: they’re all C/C++ libraries, which makes the build, the CI, and the releases much harder. All of this complexity is now contained to TorchCodec, which greatly simplifies the maintenance burden for both TorchVision and TorchAudio.

### TorchVision and TorchAudio: now focused on transforming media

TorchVision and TorchAudio supported a broad product surface, ranging across models, datasets, pipelines, transforms, and the I/O above. Today, both libraries are focused around what they do best: their transforms. The rest is not under active development.

The driving factor here was the observation that the transforms in TorchVision and TorchAudio are the most active usage areas in the community. In contrast, models, datasets, and pipelines have lagged in usage, as great alternatives have risen, such as the HuggingFace libraries. Narrowing the scope of TorchAudio and TorchVision allows us to double-down on their strengths, and on the pieces that are not covered by other parts of the ecosystem.

This transition was particularly disruptive for TorchAudio: a lot of APIs were deprecated and eventually removed. We appreciate the community’s patience and feedback, which allowed us to reconsider our initial plan. Several popular APIs we had originally slated for removal [were kept](https://github.com/pytorch/audio/issues/3902#issuecomment-3779752106). This migration was difficult, but we believe it was worth it. A smaller TorchAudio is one that can actually be maintained, so it’s one users can continue to rely on.

## How they fit together

In practice the split is simple: TorchCodec turns media files or encoded bytes into tensors (decoding), and tensors back into media files (encoding). TorchVision and TorchAudio transform the tensors in between.

For video, with TorchCodec’s [VideoDecoder](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.decoders.VideoDecoder.html) and TorchVision’s [v2 transforms](https://docs.pytorch.org/vision/stable/transforms.html):

```
import torch
from torchcodec.decoders import VideoDecoder
from torchvision.transforms import v2
clip = VideoDecoder("video.mp4")[10:20]   # FrameBatch, uint8, (10, C, H, W)
transform = v2.Compose([
    v2.RandomResizedCrop(224),
    v2.ToDtype(torch.float32, scale=True),
])
batch = transform(clip.data)
```
For audio, with TorchCodec’s [AudioDecoder](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.decoders.AudioDecoder.html) and TorchAudio’s [transforms](https://docs.pytorch.org/audio/stable/transforms.html):

```
from torchcodec.decoders import AudioDecoder
from torchaudio.transforms import MelSpectrogram
samples = AudioDecoder("audio.mp3").get_all_samples()   # AudioSamples
mel = MelSpectrogram(sample_rate=samples.sample_rate)(samples.data)
```
Images work the same way: [`decode_image`](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.decoders.decode_image.html#torchcodec.decoders.decode_image) and friends return plain tensors that go straight into `torchvision.transforms.v2`. Encoding goes in the other direction, with [`VideoEncoder`](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.encoders.VideoEncoder.html), [`AudioEncoder`](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.encoders.AudioEncoder.html), [`JpegEncoder`](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.encoders.JpegEncoder.html) and [`PngEncoder`](https://meta-pytorch.org/torchcodec/main/generated/torchcodec.encoders.PngEncoder.html).

In terms of releases, all three libraries are now [ABI stable](https://docs.pytorch.org/docs/2.14/notes/libtorch_stable_abi.html). This means that a given version of TorchCodec, TorchVision or TorchAudio isn’t tied to one single version of PyTorch anymore: it keeps working with the PyTorch versions that come after it. They no longer need to be rebuilt for every PyTorch release, so their release cadence no longer matches PyTorch’s. That’s expected!

If you’re still using the decoding or encoding APIs in TorchVision or TorchAudio, now is a good time to move to TorchCodec: start with our [migration guide](https://meta-pytorch.org/torchcodec/main/generated_examples/migration/torchvision_migration.html), and let us know on [GitHub](https://github.com/meta-pytorch/torchcodec/issues) if something you need is missing.

There is a lot more to say about the media processing libraries, and we’ll do it in a follow-up post: what’s new in each library, and how to get the most performance out of a full decoding and transform pipeline. Stay tuned!
