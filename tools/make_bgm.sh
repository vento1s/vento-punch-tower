#!/bin/sh
# LP 곡 파일 만들기: sh tools/make_bgm.sh 원본.mp3 id 미리듣기시작초
# 앞뒤 무음 자르기, 모노 80kbps, 크기 맞춤(-16 LUFS) -> art/bgm/id.mp3 + 20초 미리듣기 art/bgm/id_p.mp3 (64kbps)
set -e
T=/tmp/bgm_$2.wav
L=$(ffmpeg -hide_banner -i "$1" -af "pan=mono|c0=.5*c0+.5*c1,ebur128" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(-16-($L))")
ffmpeg -v error -y -i "$1" -af "pan=mono|c0=.5*c0+.5*c1,silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,volume=${G}dB,alimiter=limit=.89:level=0" -ar 44100 $T
M="-map_metadata -1 -codec:a libmp3lame"
ffmpeg -v error -y -i $T $M -b:a 80k art/bgm/$2.mp3
ffmpeg -v error -y -ss $3 -t 20 -i $T -af "afade=t=in:d=0.25,afade=t=out:st=18.4:d=1.6" $M -b:a 64k art/bgm/$2_p.mp3
