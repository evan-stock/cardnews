#!/bin/bash
# 5차안: 서강대교 영상 표지 + 안쪽 9장. 저장소 루트에서 실행
set -e
D=media/20261224-studentbridge
python3 $D/cover.py none $D/cand/cover_overlay.png "신촌에서 국회까지 '1시간 50분'" "서강대교 꽉 채운 '학생들'" "올해의 퓰리처상" 120
ffmpeg -loglevel error -y -i $D/video/bridge.mp4 -i $D/cand/cover_overlay.png -filter_complex \
 "[0:v]crop=660:825:0:430,hqdn3d=2:1.5:4:4,scale=1080:1350:flags=lanczos,unsharp=5:5:0.8,eq=gamma=1.35:contrast=1.08:saturation=1.05[v];[v][1:v]overlay=0:0,format=yuv420p[o]" \
 -map "[o]" -map 0:a -r 30 -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 128k -movflags +faststart $D/01.mp4
python3 scripts/video_cap_card.py $D/spec_light.json
