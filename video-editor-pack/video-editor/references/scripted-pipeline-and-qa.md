# Scripted Video Editing, Subtitle Sync & QA Hygiene

Supplemental workflow for Python-driven multi-cut editing, subtitle synchronization, and clean workspace management on Windows.

## 1. Portable `ffmpeg` / `ffprobe` Discovery

- Resolve `ffmpeg` and `ffprobe` via `shutil.which("ffmpeg")` or an environment variable / project-local `tools/` folder—never hardcode another project's binary path (e.g., `D:\OtherProject\cut\tools\...\ffmpeg.exe`).
- If a portable FFmpeg `.zip` archive is downloaded and extracted into `tools/`, delete the `.zip` archive once extraction succeeds rather than leaving large installer archives in `tmp/` or `.scratch/`.

## 2. Timeline-Driven `.srt` / `.ass` Subtitle Sync

When cutting multiple speech segments (`CUTS = [(start, end), ...]`) and joining them with `acrossfade` (`OVERLAP`):
1. Compute each segment's output start offset mathematically (`elapsed += (b - a) - OVERLAP`) and map source cue timestamps `(s, e)` through that offset table instead of manually nudging timestamps after each edit.
2. Assert invariants before rendering:
   - `0 <= a < b <= DURATION` for every cue
   - Non-overlapping adjacent cues (`cues[i].end <= cues[i + 1].start`)
   - Fold sub-second flash fragments (`< 0.8s`) into neighboring cues when line-wrap constraints allow.
3. Write `.ass` subtitle files with `encoding="utf-8-sig"` (UTF-8 BOM) so Windows `ffmpeg` / `libass` renders non-ASCII text reliably, and avoid unquoted paths containing spaces in `-filter_complex` (`ass='...'` or relative `cwd`).

## 3. Visual QA & Backup Hygiene

- **Single QA directory:** Write render logs, contact sheets, and sampled keyframe strips into one `tmp/qa/` directory (overwriting or pruning superseded iterations) instead of creating separate `*_edit/` / `*_review/` directories for every parameter tweak.
- **Lightweight backups:** Before major script edits, back up only source scripts and timeline JSON/config—never copy `.scratch/`, headless browser profile caches (`chrome-headless*`), or large raw media into timestamped backup folders.
- **Consistent timestamps:** Use ISO `YYYYMMDD-HHMMSS` (Common Era) consistently for backup/snapshot folder names; never mix `2026...` and `2569...` prefixes in the same directory.
