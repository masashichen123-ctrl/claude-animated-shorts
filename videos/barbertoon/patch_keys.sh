#!/bin/bash
# patch_pizza.sh <video in> <video out> <a-b> ...: re-render frame ranges at full size (4 at a time), then put them into the film in one encode
cd "$(dirname "$0")"; export TMPDIR=/tmp/claude-0/rtmp; mkdir -p out/patch_keys; I=$1; O=$2; shift 2
printf '%s\n' "$@" | xargs -P 4 -L1 bash -c 'o=out/patch_keys/$0.mp4; [ -f $o ] && exit 0; for t in 1 2 3; do node prof_keys.mjs $0 1 "{}" out/patch_keys/t_$0.mp4 > out/patch_keys/$0.log 2>&1 && mv out/patch_keys/t_$0.mp4 $o && exit 0; done; exit 1' || { echo "RENDER FAILED"; exit 1; }
python3 - $I $O "$@" <<'P'
import sys,subprocess as S
I,O=sys.argv[1:3]; R=sorted(tuple(map(int,x.split('-'))) for x in sys.argv[3:])
cnt=lambda f:int(S.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f]).decode().strip().strip(','))
N=cnt(I); inp=['-i',I]; fc=[]; pos=0; k=0
for i,(a,b) in enumerate(R,1):
    assert cnt(f'out/patch_keys/{a}-{b}.mp4')==b-a+1,(a,b)
    inp+=['-i',f'out/patch_keys/{a}-{b}.mp4']
    if a>pos: fc.append(f'[0:v]trim=start_frame={pos}:end_frame={a},setpts=PTS-STARTPTS[s{k}]'); k+=1
    fc.append(f'[{i}:v]trim=start_frame=0:end_frame={b-a+1},setpts=PTS-STARTPTS[s{k}]'); k+=1; pos=b+1
fc.append(f'[0:v]trim=start_frame={pos},setpts=PTS-STARTPTS[s{k}]'); k+=1
fc.append(''.join(f'[s{i}]' for i in range(k))+f'concat=n={k}:v=1:a=0[v]')
S.check_call(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map','0:a:0','-c:a','copy','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuvj420p','-color_range','pc','-colorspace','bt470bg','-r','30','-movflags','+faststart',O])
print('PATCH DONE',cnt(O),'of',N)
P
