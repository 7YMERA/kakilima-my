#!/bin/sh
# Turns the frames from shoot.cjs into public/video/NAME-*.  tools/lanes/cut.sh NAME FRAMES_DIR wide|tall LOOP_FROM_FRAME STILL_FRAME
# one-more-lane: 120 1040. tolls: 60 840. federal-highway: 480 820.
set -e; cd "$(dirname "$0")/../.."; V=public/video/$1
C="-c:v libx264 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an"; F="scale=out_color_matrix=bt709:out_range=tv"
ffmpeg -v error -y -framerate 30 -i "$2/$3-%04d.jpg" -vf "$F" $C -crf 29 -g 45 "$V-$3.mp4"
ffmpeg -v error -y -i "$2/$3-0000.jpg" -q:v 82 "$V-$3.webp"
[ "$3" = wide ] || exit 0
# the short loop for the home page (20 seconds, at double speed) and the still for people who ask for less motion
ffmpeg -v error -y -framerate 60 -start_number "$4" -i "$2/wide-%04d.jpg" -frames:v 300 -r 30 -vf "scale=1280:-2:out_color_matrix=bt709:out_range=tv" $C -crf 27 "$V-loop.mp4"
ffmpeg -v error -y -i "$2/wide-$(printf %04d "$5").jpg" -vf scale=1440:-2 -q:v 82 "public/img/$1.webp"
