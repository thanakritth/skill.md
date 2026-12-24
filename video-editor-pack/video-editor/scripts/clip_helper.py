import os
import sys
import json
import subprocess
import argparse

def get_ffmpeg_cmd():
    # Check if ffmpeg is in PATH or imageio_ffmpeg
    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        return "ffmpeg", "ffprobe"
    except Exception:
        pass
    
    # Check imageio_ffmpeg fallback
    try:
        import imageio_ffmpeg
        ffmpeg_bin = imageio_ffmpeg.get_ffmpeg_exe()
        ffprobe_bin = os.path.join(os.path.dirname(ffmpeg_bin), "ffprobe.exe")
        if not os.path.exists(ffprobe_bin):
            ffprobe_bin = "ffprobe"
        return ffmpeg_bin, ffprobe_bin
    except Exception:
        return "ffmpeg", "ffprobe"

def get_video_info(input_file):
    _, ffprobe_cmd = get_ffmpeg_cmd()
    cmd = [
        ffprobe_cmd,
        "-v", "quiet",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        input_file
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return json.loads(res.stdout)
    except Exception as e:
        # Fallback basic ffmpeg -i info
        ffmpeg_cmd, _ = get_ffmpeg_cmd()
        res = subprocess.run([ffmpeg_cmd, "-i", input_file], capture_output=True, text=True)
        return {"raw": res.stderr}

def trim_video(input_file, output_file, start_time, end_time=None, duration=None, fast_copy=False):
    ffmpeg_cmd, _ = get_ffmpeg_cmd()
    cmd = [ffmpeg_cmd, "-y"]
    if start_time:
        cmd.extend(["-ss", str(start_time)])
    if end_time:
        cmd.extend(["-to", str(end_time)])
    elif duration:
        cmd.extend(["-t", str(duration)])
    
    cmd.extend(["-i", input_file])
    
    if fast_copy:
        cmd.extend(["-c", "copy"])
    else:
        cmd.extend(["-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", "-b:a", "192k"])
    
    cmd.append(output_file)
    print(f"Executing: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print(f"Trim complete: {output_file}")

def reframe_vertical(input_file, output_file, mode="crop"):
    ffmpeg_cmd, _ = get_ffmpeg_cmd()
    if mode == "crop":
        vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
        cmd = [ffmpeg_cmd, "-y", "-i", input_file, "-vf", vf, "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-c:a", "copy", output_file]
    elif mode == "blur":
        vf = "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:20[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2"
        cmd = [ffmpeg_cmd, "-y", "-i", input_file, "-lavfi", vf, "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-c:a", "copy", output_file]
    else:
        raise ValueError("Mode must be 'crop' or 'blur'")
    
    print(f"Executing: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print(f"Reframe to 9:16 complete: {output_file}")

def merge_videos(input_files, output_file):
    ffmpeg_cmd, _ = get_ffmpeg_cmd()
    list_path = os.path.abspath("temp_concat_list.txt")
    with open(list_path, "w", encoding="utf-8") as f:
        for file in input_files:
            abs_p = os.path.abspath(file).replace("\\", "/")
            f.write(f"file '{abs_p}'\n")
    
    try:
        cmd = [ffmpeg_cmd, "-y", "-f", "concat", "-safe", "0", "-i", list_path, "-c", "copy", output_file]
        print(f"Executing: {' '.join(cmd)}")
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError:
        print("Direct stream copy failed, falling back to re-encoding concat...")
        # Complex filter re-encode concat
        inputs = []
        filter_str = ""
        for i, file in enumerate(input_files):
            inputs.extend(["-i", file])
            filter_str += f"[{i}:v:0][{i}:a:0]"
        filter_str += f"concat=n={len(input_files)}:v=1:a=1[outv][outa]"
        cmd = [ffmpeg_cmd, "-y"] + inputs + ["-filter_complex", filter_str, "-map", "[outv]", "-map", "[outa]", "-c:v", "libx264", "-crf", "19", output_file]
        subprocess.run(cmd, check=True)
    finally:
        if os.path.exists(list_path):
            os.remove(list_path)
    print(f"Merge complete: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Quick Video Editing CLI for AI Agent")
    subparsers = parser.add_subparsers(dest="action")

    # Info
    info_p = subparsers.add_parser("info")
    info_p.add_argument("input", help="Input video file")

    # Trim
    trim_p = subparsers.add_parser("trim")
    trim_p.add_argument("input", help="Input video file")
    trim_p.add_argument("output", help="Output video file")
    trim_p.add_argument("--start", "-s", required=True, help="Start time (e.g. 00:00:10 or 10.5)")
    trim_p.add_argument("--end", "-e", help="End time (e.g. 00:00:25)")
    trim_p.add_argument("--duration", "-d", help="Duration in seconds")
    trim_p.add_argument("--fast", action="store_true", help="Fast stream copy without re-encoding")

    # Reframe
    reframe_p = subparsers.add_parser("reframe")
    reframe_p.add_argument("input", help="Input video file")
    reframe_p.add_argument("output", help="Output video file")
    reframe_p.add_argument("--mode", choices=["crop", "blur"], default="crop", help="Reframe mode")

    # Merge
    merge_p = subparsers.add_parser("merge")
    merge_p.add_argument("inputs", nargs="+", help="Input video files in order")
    merge_p.add_argument("--output", "-o", required=True, help="Output video file")

    args = parser.parse_args()

    if args.action == "info":
        info = get_video_info(args.input)
        print(json.dumps(info, indent=2))
    elif args.action == "trim":
        trim_video(args.input, args.output, args.start, args.end, args.duration, args.fast)
    elif args.action == "reframe":
        reframe_vertical(args.input, args.output, args.mode)
    elif args.action == "merge":
        merge_videos(args.inputs, args.output)
    else:
        parser.print_help()
