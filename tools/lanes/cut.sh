#!/bin/sh
# Turns the frames from shoot.cjs into public/video/one-more-lane-*.  tools/lanes/cut.sh FRAMES_DIR wide|tall
set -e; cd "$(dirname "$0")/../.."; V=public/video/one-more-lane
C="-c:v libx264 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an"; F="scale=out_color_matrix=bt709:out_range=tv"
ffmpeg -v error -y -framerate 30 -i "$1/$2-%04d.jpg" -vf "$F" $C -crf 29 -g 45 "$V-$2.mp4"
ffmpeg -v error -y -i "$1/$2-0000.jpg" -q:v 82 "$V-$2.webp"
[ "$2" = wide ] || exit 0
# the short loop for the home page (4 to 24 seconds, at double speed) and the still for people who ask for less motion
ffmpeg -v error -y -framerate 60 -start_number 120 -i "$1/wide-%04d.jpg" -frames:v 300 -r 30 -vf "scale=1280:-2:out_color_matrix=bt709:out_range=tv" $C -crf 27 "$V-loop.mp4"
ffmpeg -v error -y -i "$1/wide-1040.jpg" -vf scale=1440:-2 -q:v 82 public/img/one-more-lane.webp
