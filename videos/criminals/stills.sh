#!/bin/bash
# render a list of frames at half size and make a contact sheet: ./stills.sh name "f1,f2,..."
cd "$(dirname "$0")" && rm -rf out/st_$1 && node render.mjs out/st_$1 "$2" 960 ${3:-8731} 2>&1 | tail -4 && python3 sheet.py out/st_$1 out/sheet_$1.jpg ${4:-4}
