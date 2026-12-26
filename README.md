[![Shifting Sky — Two million years on your desktop. Open the studio.](media/cover.jpg)](https://unrealthind.github.io/ShiftingSky/)

# Shifting Sky

**Make a looping video wallpaper from the motion of real stars.** Frame a constellation, choose a look and render a silent MP4 or WebM in your browser. Or leave the Solar System and see Orion’s Belt from the side.

[**Open the studio ↗**](https://unrealthind.github.io/ShiftingSky/)　·　[**Download the Orion wallpaper**](https://github.com/unrealthind/ShiftingSky/releases/download/v1.0.0/Orion-1080p.mp4)　·　[Offline studio](https://github.com/unrealthind/ShiftingSky/releases/download/v1.1.0/ShiftingSky.html)

![A time-lapse of stellar paths over a mountain ridge, rendered by Shifting Sky](media/preview.gif)

*Orion · A million years into the past, a million into the future, then back again. The preview runs at 3× speed. The downloadable wallpaper is 24 seconds, 1920 × 1080, 30 fps.*

## Make your own wallpaper

1. **Frame it.** In [Scene](https://unrealthind.github.io/ShiftingSky/), pick a constellation. Drag to reframe. Turn **Lines** off for a clean night sky.
2. **Give it a look.** In **Appearance**, try **Alpine** for the mountain horizon or **Vectors** to see where the stars have been. The longer the trail duration, the more time each line represents.
3. **Set the pace.** In **Motion**, choose a loop duration and the **Cinematic** curve. For a calmer desktop, try 120 seconds. The speed dial beside Play is just for previewing.
   - **Slow down at Orion** in Scene highlights the selected constellation around its 2016 reference shape. In **Motion → Speed points**, click to add more points and drag to adjust the year and speed on both passes.
4. **Render.** Choose **Export → Video**, select **MP4 (H.264)** or **WebM (VP9)**, then **Render video** and save the result. The studio records only the scene, not the controls. Turn off guides you don’t want in the video.
5. **Set it as your wallpaper.** Import the video into a video wallpaper player and enable repeat. The studio creates the file; it doesn’t change your desktop settings.

> **Quick start:** [Download the finished MP4](https://github.com/unrealthind/ShiftingSky/releases/download/v1.0.0/Orion-1080p.mp4) if you just want the wallpaper. No rendering required.

![Shifting Sky studio with the Alpine look, appearance controls and timeline](media/studio.png)

## One sky, different perspectives

| [**Alpine · Orion from home**](media/orion.png) | [**3D · Looking back at the Sun**](media/depth.png) |
| :--- | :--- |
| ![Orion connected over a mountain horizon](media/orion.png) | ![Orion from the side with solar distance rings](media/depth.png) |
| [**Paper · Ink on white**](media/paper.png) | [**Vectors · Paths through space**](media/vectors.png) |
| ![Black stellar paths on white](media/paper.png) | ![Coloured motion trails on a deep blue sky](media/vectors.png) |

**Try this:** select Orion, switch to **3D**, then choose **Motion → Hold stars at this year** and **Pull back & return**. Press Play. The familiar pattern stretches apart even though the stars aren’t moving in time. You’ve changed only your point of view.

## What’s moving?

The studio starts with **12,777 catalogue tracks**. Each has a three-dimensional position and velocity relative to the Sun. The renderer advances the position along that velocity, projects it through the camera and adjusts apparent brightness for distance. The reference epoch is J2016.0. The 88 constellation presets and the Big Dipper use the same moving stars, not a fixed drawing over the sky.

This is an extrapolation, not a photograph of the future. Straight-line motion ignores gravitational curvature, stellar evolution and binary orbits. Measurement errors accumulate. The sample favours bright stars, colours are approximate, and the 3D view emphasises selected stars for readability. The ridge is illustrative. [Data, assumptions and credits →](SOURCES.md)

## Run locally

Download [ShiftingSky.html](https://github.com/unrealthind/ShiftingSky/releases/download/v1.1.0/ShiftingSky.html) and open it in a desktop browser. The catalogue and renderer are embedded. No account or server is required. For video, use a browser with WebCodecs H.264 or VP9 encoding. Try a smaller output if 4K is unavailable or memory is limited. PNG export is available for still images.

| Shortcut | Action |
| --- | --- |
| Space | Play or pause when the viewer has focus |
| `/` | Find a setting or constellation |
| `H` | Hide or show controls |
| `Ctrl`/`Cmd` + `Z` | Undo an edit; add `Shift` to redo |

### Build from source

```sh
git clone https://github.com/unrealthind/ShiftingSky.git
cd ShiftingSky
python3 viewer/build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open `http://127.0.0.1:8000/`. The regular build uses Python’s standard library and the packed catalogue. Edit `viewer/pro.in` for rendering, `viewer/workspace.js` and `viewer/workspace.css` for the inspector, or `viewer/encoder.js` for video output. Rebuild before committing. GitHub Pages serves `docs/` from `main`.

## Thank you, Epic Spaceman

This project started with [**I Fast-Forwarded the Stars 2 Million Years**](https://www.youtube.com/watch?v=9_ZcoRae1kk&t=10s). The moment Orion came together and drifted apart made us want to put that view on a desktop. Thank you, Epic Spaceman, for the inspiration. [Watch the shifting-sky sequence on YouTube ↗](https://www.youtube.com/watch?v=9_ZcoRae1kk&t=575s)

Shifting Sky is an independent project. The screenshots, animation and wallpaper above were rendered in the studio, not taken from the video.

## Licence

Original code: [GNU GPL v3.0 only](LICENSE). Catalogue data, Stellarium line patterns and the bundled MIT-licensed MP4 and WebM muxers retain their respective terms. See [sources and acknowledgements](SOURCES.md).