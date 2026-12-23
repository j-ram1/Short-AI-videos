# Three Bells · The warning at the window

[24s promo · English captions](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/en.mp4) · [24s promo · Telugu captions](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/te.mp4) · [67s film · Telugu](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/film.mp4)

The voice on the phone says to open the door. A face behind the glass says the opposite. The edit needs to make the second instruction clear with the sound off.

## Four moments to watch

| Promo time | Picture and sound |
|---|---|
| 0:00 | Meghana lowers her eyelids, then looks up as the caller finishes his first sentence. The first cut reveals three victims. |
| 0:04 | An insert cuts from the receiver to a phosphor trace driven by the speech recording. Three fading traces follow the active signal. |
| 0:12 | A change in gaze leads into the live studio meter as Meghana places the source of the bells. |
| 0:18 | The father shakes his head behind moving rain. The edit holds his palm in frame before cutting tighter to Meghana. |

## Production

[Keyframe generation](keyframes.py) uses LivePortrait via ONNX Runtime. [Promo assembly](perform.py) interpolates keyframes with bidirectional optical flow and adds rain, signal animation and a new framing pass. The underlying shots include still artwork, rendered objects and animated portraits. Lip movements are not phoneme-synced. The original Telugu promo audio is preserved. See [credits](../../CREDITS.md).

To rebuild the promos, install NumPy, OpenCV and FFmpeg with libass, Liberation Sans and Noto Sans Telugu. Run `python perform.py` in this folder. It reads the original picture, speech stem, caption files and stereo promo. The two output files are overwritten. The full film is a separate rendered master.

Optional keyframe regeneration needs onnxruntime and the [LivePortrait ONNX conversion](https://huggingface.co/erivandev/liveportrait-onnx). Run `python keyframes.py /path/to/models` with appearance_feature_extractor.onnx, motion_extractor.onnx and warping_spade.onnx together. The approved poses are already included.

[Original edit and XML](../edit/) · [Earlier promo](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/international.mp4) · [Next-shot test brief](TEST.md)
