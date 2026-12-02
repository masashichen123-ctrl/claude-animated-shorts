#!/usr/bin/env bash
# Join rendered parts, mux the final mix, write the deliverable MP4.
# usage: tools/assemble.sh renders/v1 renders/v1/longitude_clock_v1.mp4
set -euo pipefail
dir=$1; out=$2
ls "$dir"/part_*.mp4 | sort | sed "s|^|file '$PWD/|; s|$|'|" > "$dir/parts.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$dir/parts.txt" -c copy "$dir/video_only.mp4"
ffmpeg -v error -y -i "$dir/video_only.mp4" -i audio/mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$out"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels -of compact "$out"
