# Telugu short films

Three independent stories, each with a vertical promo and a complete film. Select a title for the video links, Telugu subtitles, timeline and code.

| [Three Bells](three-bells/) | [A Trace in Salt](a-trace-in-salt/) | [Her Voice](her-voice/) |
|---|---|---|
| [![Radio host on a call](three-bells/still.jpg)](three-bells/) | [![Mother studying a clue](a-trace-in-salt/still.jpg)](a-trace-in-salt/) | [![Mother smiling](her-voice/still.jpg)](her-voice/) |
| Radio thriller · 24s promo | Illustrated mystery · 21s promo | Family drama · 28s promo |

## Production

Chaitanya J set the creative brief and reviewed successive cuts for original storytelling, Telugu voice delivery and continuity. An AI assistant developed the scripts, generated assets, implemented the animation and editing code, and assembled the cuts. [Production credits and voice attribution](CREDITS.md).

## Explore the edit

Each edit folder has a silent picture track, individual WAV files, a Shotcut timeline, an XML interchange sequence and Telugu subtitles. Download the branch and keep each folder together. Open RoughCut.mlt in Shotcut. Import Telugu.srt at zero. The XML is intended for Premiere Pro import and has not been tested there.

To export a working mix locally, install FFmpeg with libass and the Noto Sans Telugu font. From this folder run
```
python render.py three-bells
```
The script uses the rendered picture and audio stems. The finished promos use separate mastering. The source projects use 720 × 1280 at 24 fps. The graphics examples require Python, NumPy, Pillow and OpenCV.
