#!/usr/bin/env bash
# Join rendered parts, mux the final mix, write the deliverable MP4.
# usage: tools/assemble.sh renders/v1 renders/v1/longitude_clock_v1.mp4
set -euo pipefail
dir=$1; out=$2
ls "$dir"/part_*.mp4 | sort | sed "s|^|file '$PWD/|; s|$|'|" > "$dir/parts.txt"
# concat demuxer with stream copy drops frames at joins: decode + re-encode instead
ffmpeg -v error -y -f concat -safe 0 -i "$dir/parts.txt" -vf "setpts=N/(30*TB)" -r 30 -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p "$dir/video_only.mp4"
ffmpeg -v error -y -i "$dir/video_only.mp4" -i audio/mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$out"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels -of compact "$out"
