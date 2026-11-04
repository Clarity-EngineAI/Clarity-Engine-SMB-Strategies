#!/bin/zsh
# CE-S307 Part B4. Builds the animated mark options from make_animated_mark.html.
# Needs: the kit server on port 18309 (root 01_Brand_System/Current), Google Chrome, ffmpeg, python3.
# Makes, for each option (sweep, pulse, burst):
#   signature/ce-mark-anim-<opt>-96.gif   96 x 96 at 20 frames a second, black on white, 2 s hold, animation, 6 s hold, plays 3 times then rests
#   preview/ce-mark-anim-<opt>-240.gif    240 x 240, same timing, loops for viewing in the kit
#   social/ce-mark-anim-<opt>-1080-white-ground.mp4  and  -ink-ground.mp4 (white mark on Tidal ink #051C1F)
# GIFs must match the master exactly. MP4 cannot (video compression): expect a mean difference near 2 of 255.
# Then checks size, frame count, and the first and last frame of every file against the master render.
set -e -o pipefail  # so a failed check stops the build even when piped to tee
cd "${0:A:h}"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
URL="http://127.0.0.1:18309/LOGO_BRAND_KIT/MOTION/make_animated_mark.html"
TMP=$(mktemp -d)
mkdir -p signature preview social
# F6 (finding 6.12): convert with the same colour matrix the file is tagged with, and write all four colour tags into the H.264 stream,
# so players show Tidal ink as #051C1F and not a shifted dark teal.
VID_CONVERT="scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p"
VID_ENCODE="-c:v libx264 -crf 16 -preset slow -movflags +faststart -x264-params colorprim=bt709:transfer=bt709:colormatrix=bt709:fullrange=off -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
REPORT=check_results.txt
: > $REPORT

frames() { # opt size mark fg bg fps name [logo]
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=120000 --dump-dom \
    "$URL?opt=$1&size=$2&mark=$3&fg=$4&bg=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$5")&fps=$6&logo=${8:-mark}" \
    2>/dev/null > "$TMP/$7.html"
  rm -rf "$TMP/$7"  # empty the frame folder, or a shorter option keeps the last option's extra frames
  python3 - "$TMP/$7.html" "$TMP/$7" <<'PY'
import sys,re,json,html,base64,os
s=open(sys.argv[1]).read()
m=re.search(r'<pre id="out">(.*?)</pre>',s,re.S)
d=json.loads(html.unescape(m.group(1)))
out=sys.argv[2];os.makedirs(out,exist_ok=True)
for i,u in enumerate(d['pngs']):
    open(f'{out}/f_{i:03d}.png','wb').write(base64.b64decode(u.split(',',1)[1]))
open(f'{out}/master.png','wb').write(base64.b64decode(d['master'].split(',',1)[1]))
print(f"  frames page: opt={d['opt']} logo={d['logo']} size={d['width']}x{d['size']} rays={d['rays']} paths={d['total']} frames={d['frames']} first-vs-master maxdiff={d['firstMaxDiff']} last-vs-master maxdiff={d['lastMaxDiff']}")
PY
}

check() { # file master.png size hold-frames framedir
  local f=$1 m=$2 s=$3
  local want=$(( $(ls "$5"/f_*.png | wc -l) + $4 ))
  local bytes=$(stat -f %z "$f")
  local n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$f")
  local dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  ffmpeg -v error -y -i "$f" -vf "select=eq(n\,0)" -frames:v 1 -f rawvideo -pix_fmt rgb24 "$TMP/a.raw"
  ffmpeg -v error -y -sseof -0.5 -i "$f" -update 1 -f rawvideo -pix_fmt rgb24 "$TMP/z.raw"
  ffmpeg -v error -y -i "$m" -f rawvideo -pix_fmt rgb24 "$TMP/m.raw"
  if [[ $n -ne $want ]]; then echo "$f: FAIL $n frames, expected $want"; exit 1; fi
  python3 - "$TMP/a.raw" "$TMP/z.raw" "$TMP/m.raw" "$f" $bytes $n $dur <<'PY'
import sys
a,z,m=(open(p,'rb').read() for p in sys.argv[1:4])
z=z[-len(m):]  # last decoded frame
def diff(x):
    d=[abs(p-q) for p,q in zip(x,m)]; off=sum(1 for v in d if v)
    return f"maxdiff={max(d)} mean={sum(d)/len(d):.2f} differing-values={off}/{len(m)}"
print(f"{sys.argv[4]}: {int(sys.argv[5])/1024:.1f} KB, {sys.argv[6]} frames, {float(sys.argv[7]):.2f} s; first vs master {diff(a)}; last vs master {diff(z)}")
PY
}

for opt in sweep pulse burst; do
  echo "== $opt" | tee -a $REPORT
  frames $opt 96 0.8 black '#ffffff' 20 s96 | tee -a $REPORT
  ffmpeg -v error -y -framerate 20 -i "$TMP/s96/f_%03d.png" -vf "tpad=start_duration=2:stop_duration=6:start_mode=clone:stop_mode=clone,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none" -loop 2 "signature/ce-mark-anim-$opt-96.gif"
  check "signature/ce-mark-anim-$opt-96.gif" "$TMP/s96/master.png" 96 160 "$TMP/s96" | tee -a $REPORT

  frames $opt 240 0.8 black '#ffffff' 20 s240 | tee -a $REPORT
  ffmpeg -v error -y -framerate 20 -i "$TMP/s240/f_%03d.png" -vf "tpad=start_duration=2:stop_duration=6:start_mode=clone:stop_mode=clone,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none" -loop 0 "preview/ce-mark-anim-$opt-240.gif"
  check "preview/ce-mark-anim-$opt-240.gif" "$TMP/s240/master.png" 240 160 "$TMP/s240" | tee -a $REPORT

  for v in "black #ffffff white-ground" "white #051C1F ink-ground"; do
    set -- ${=v}
    frames $opt 1080 0.5 $1 $2 30 v$3 | tee -a $REPORT
    ffmpeg -v error -y -framerate 30 -i "$TMP/v$3/f_%03d.png" -vf "tpad=start_duration=1:stop_duration=2.5:start_mode=clone:stop_mode=clone,$VID_CONVERT" \
      ${=VID_ENCODE} "social/ce-mark-anim-$opt-1080-$3.mp4"
    check "social/ce-mark-anim-$opt-1080-$3.mp4" "$TMP/v$3/master.png" 1080 105 "$TMP/v$3" | tee -a $REPORT
  done
done

# The chosen option (Sweep, D-ANIMMARK-325-9d2c) as the full logo with the name, for the email signature.
# 96 px high for showing at 48 px, like ce-lockup-black-48px@2x.png. Only the rays move.
echo "== sweep lockup" | tee -a $REPORT
frames sweep 96 1 black '#ffffff' 20 l96 lockup | tee -a $REPORT
ffmpeg -v error -y -framerate 20 -i "$TMP/l96/f_%03d.png" -vf "tpad=start_duration=2:stop_duration=6:start_mode=clone:stop_mode=clone,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none" -loop 2 "signature/ce-lockup-anim-sweep-96.gif"
check "signature/ce-lockup-anim-sweep-96.gif" "$TMP/l96/master.png" 96 160 "$TMP/l96" | tee -a $REPORT
# F6 (finding 6.11): the chosen option (Sweep) in the two other social sizes, 1080 x 1350 (post) and 1080 x 1920 (story).
# The square animation is centred on the ground colour; the mark keeps its size.
echo "== sweep post and story sizes" | tee -a $REPORT
for v in "black #ffffff white-ground ffffff" "white #051C1F ink-ground 051C1F"; do
  set -- ${=v}
  frames sweep 1080 0.5 $1 $2 30 v$3 | tee -a $REPORT
  for dim in 1350 1920; do
    ffmpeg -v error -y -framerate 30 -i "$TMP/v$3/f_%03d.png" -vf "tpad=start_duration=1:stop_duration=2.5:start_mode=clone:stop_mode=clone,pad=1080:$dim:0:($dim-1080)/2:color=0x$4,$VID_CONVERT" \
      ${=VID_ENCODE} "social/ce-mark-anim-sweep-1080x$dim-$3.mp4"
    echo "social/ce-mark-anim-sweep-1080x$dim-$3.mp4: $(ffprobe -v error -show_entries stream=width,height,color_space,color_transfer,color_primaries,color_range -of csv=p=0 social/ce-mark-anim-sweep-1080x$dim-$3.mp4)" | tee -a $REPORT
  done
done
rm -rf "$TMP"
echo "Report: MOTION/$REPORT"
