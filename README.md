# Ram Jangala · Telugu short films

[**View the video portfolio**](portfolio/)

[**Three Bells · Motion edit and production notes**](three-bells/motion/) · [Play the 24-second promo](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/en.mp4)

Watch three original Telugu stories with narration and subtitles. Choose a full film or a short vertical promo. All promos have Telugu audio. Choose Telugu or English captions below. Each title opens the edit files.

| Project | Full film | Telugu promo | English captions | Downloads |
|---|---|---|---|---|
| [**Three Bells**](three-bells/) | [Watch film · 67s](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/film.mp4) | [Watch promo · 24s](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/te.mp4) | [Watch promo](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/three-bells/motion/en.mp4) | [Film](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/three-bells/motion/film.mp4) · [Promo](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/three-bells/motion/te.mp4) · [EN](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/three-bells/motion/en.mp4) |
| [**A Trace in Salt**](a-trace-in-salt/) | [Watch film · 65s](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/a-trace-in-salt/film.mp4) | [Watch promo · 21s](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/a-trace-in-salt/promo.mp4) | [Watch promo](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/a-trace-in-salt/international.mp4) | [Film](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/a-trace-in-salt/film.mp4) · [Promo](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/a-trace-in-salt/promo.mp4) · [EN](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/a-trace-in-salt/international.mp4) |
| [**Her Voice**](her-voice/) | [Watch film · 39s](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/her-voice/film.mp4) | [Watch promo · 28s](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@main/her-voice/promo.mp4) | [Watch promo](https://cdn.jsdelivr.net/gh/j-ram1/Short-AI-videos@105daf8/her-voice/international.mp4) | [Film](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/her-voice/film.mp4) · [Promo](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/her-voice/promo.mp4) · [EN](https://raw.githubusercontent.com/j-ram1/Short-AI-videos/main/her-voice/international.mp4) |

| [Three Bells](three-bells/) | [A Trace in Salt](a-trace-in-salt/) | [Her Voice](her-voice/) |
|---|---|---|
| [![Radio host on a call](three-bells/still.jpg)](three-bells/) | [![Mother studying a clue](a-trace-in-salt/still.jpg)](a-trace-in-salt/) | [![Mother smiling](her-voice/still.jpg)](her-voice/) |
| Radio thriller · 24s promo | Illustrated mystery · 21s promo | Family drama · 28s promo |

## Production

Ram Jangala set the creative brief and reviewed successive cuts for original storytelling, Telugu voice delivery and continuity. An AI assistant developed the scripts, generated assets, implemented the animation and editing code, and assembled the cuts. [Production credits and voice attribution](CREDITS.md).

## Explore the edit

Each edit folder has a silent picture track, individual WAV files, a Shotcut timeline, an XML interchange sequence and Telugu subtitles. Download the branch and keep each folder together. Open RoughCut.mlt in Shotcut. Import Telugu.srt at zero. The XML is intended for Premiere Pro import and has not been tested there.

To export a working mix locally, install FFmpeg with libass and the Noto Sans Telugu font. From this folder run
```
python render.py three-bells
```
The script uses the rendered picture and audio stems. The finished promos use separate mastering. The source projects use 720 × 1280 at 24 fps. The graphics examples require Python, NumPy, Pillow and OpenCV.

## International promos and edit handoff

The English editions retain the original Telugu audio. Captions follow speech and pauses, with key lines highlighted. Each cut has its own colour adjustments and a Ram Jangala end credit. Run `python international.py` with FFmpeg, libass and Liberation Sans installed to rebuild the three editions.

For Adobe Premiere Pro, download the repository first. Import the film’s `edit/Review.xml` and relink the local picture and WAV files if prompted. Add either SRT at 00:00:00:00. The XML contains cut boundaries and four review markers per promo. It uses a flattened picture source and separate stems. The grade and styled captions are baked into the international MP4 only. The XML was checked against the cut list and file paths, but has not been opened in Premiere Pro. Run `python prepare_review.py` to regenerate the marked sequences.
