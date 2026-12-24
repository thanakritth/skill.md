---
name: video-editor
description: "Cut, trim, merge, reframe (16:9 to 9:16 Shorts/TikTok), remove silence (dead air), extract audio, and burn subtitles on local video files using FFmpeg, auto-editor, and Python."
---

# Video Editor Skill

This skill equips the agent to perform local video editing, trimming, formatting, and audio-video manipulation on Windows/Mac/Linux.

## Prerequisites & Tools
- **FFmpeg**: Primary multimedia processing engine (fast stream copy, re-encoding, filters, audio sync).
- **auto-editor**: Automatic silence/pause remover for talking-head, podcasts, and tutorial videos.
- **MoviePy / Python**: Programmatic compositing, overlays, complex stitching.

> For scripted multi-cut timelines, mathematical `.srt`/`.ass` subtitle sync, contact-sheet visual QA, and Windows `ffmpeg` path/backup hygiene, read [references/scripted-pipeline-and-qa.md](references/scripted-pipeline-and-qa.md).

---

## Standard Editing Operations & Recipes

### 1. Trimming / Cutting Clips
- **Fast Lossless Cut (Instant, no quality loss)**:
  ```bash
  ffmpeg -ss <START_TIME> -to <END_TIME> -i input.mp4 -c copy output.mp4 -y
  ```
  *(Example times: `00:00:05`, `00:01:30`, or in seconds like `15.5`)*

- **Frame-Accurate Cut (Re-encoding with high quality)**:
  ```bash
  ffmpeg -ss <START_TIME> -to <END_TIME> -i input.mp4 -c:v libx264 -crf 18 -preset fast -c:a aac output.mp4 -y
  ```

---

### 2. Auto-Cut Silence & Dead Air (Auto-Editor)
Effortlessly cut out pauses and dead air from talking-head videos, food reviews, or lectures:
```bash
auto-editor input.mp4 --margin 0.2s -o output_fastpaced.mp4
```
- `--margin 0.2s`: Leaves a natural 0.2s buffer before and after speech to prevent cutting words off.
- To export directly as an XML timeline for Premiere Pro / DaVinci Resolve:
  ```bash
  auto-editor input.mp4 --export premiere
  # or
  auto-editor input.mp4 --export resolve
  ```

---

### 3. Reframe to 9:16 Vertical (Shorts / Reels / TikTok)
- **Center-Crop to 1080x1920**:
  ```bash
  ffmpeg -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:v libx264 -crf 19 -c:a copy output_shorts.mp4 -y
  ```

- **Fit 16:9 inside 9:16 with Blurred Background (Pillarbox/Letterbox)**:
  ```bash
  ffmpeg -i input.mp4 -lavfi "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:20[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:v libx264 -crf 19 -c:a copy output_blurred_shorts.mp4 -y
  ```

---

### 4. Merging / Concatenating Clips
1. Create a `files.txt` containing the list of files to merge:
   ```text
   file 'clip1.mp4'
   file 'clip2.mp4'
   ```
2. Run concat demuxer:
   ```bash
   ffmpeg -f concat -safe 0 -i files.txt -c copy merged.mp4 -y
   ```

---

### 5. Converting iPhone / Camera `.MOV` to Web-Optimized `.MP4`
Many camera recordings use high-bitrate ProRes or HEVC inside `.MOV`:
```bash
ffmpeg -i input.MOV -c:v libx264 -pix_fmt yuv420p -preset fast -crf 20 -c:a aac -b:a 192k output.mp4 -y
```

---

### 6. Speed Ramp / Speed-up Video
- Double speed (2x video and 2x audio):
  ```bash
  ffmpeg -i input.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" output_2x.mp4 -y
  ```

---

### 7. Extracting Audio or Replacing Audio
- **Extract MP3/WAV**:
  ```bash
  ffmpeg -i input.mp4 -vn -c:a mp3 output.mp3 -y
  ```
- **Replace/Mute and Add Background Music**:
  ```bash
  ffmpeg -i video.mp4 -i bgm.mp3 -map 0:v -map 1:a -c:v copy -shortest output_with_bgm.mp4 -y
  ```

---

### 8. Burning Subtitles (SRT / ASS)
```bash
ffmpeg -i input.mp4 -vf "subtitles=subs.srt:force_style='FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3'" -c:v libx264 -crf 19 -c:a copy output_subbed.mp4 -y
```

---

## Best Practices
1. **Always inspect metadata first**: Use `ffprobe -v error -show_entries stream=width,height,duration,codec_name -of json input.mp4` to inspect video resolution and codecs before applying filters.
2. **Preserve Audio Quality**: Use `-c:a copy` whenever video is being re-encoded but audio doesn't need changes.
3. **Always use `-y`**: Overwrite target files without prompting to prevent hanging non-interactive commands.
