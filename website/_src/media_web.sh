# web2.sh <input> <name> <poster sec> <width> <crf>
M=$(cd "$(dirname "$0")/../public/assets/media" && pwd)
ffmpeg -v error -y -i $1 -an -vf "scale=$4:-2" -c:v libx264 -preset slow -crf $5 -pix_fmt yuv420p -movflags +faststart $M/sim_$2.mp4
ffmpeg -v error -y -ss $3 -i $1 -frames:v 1 -vf "scale=$4:-2" -q:v 5 $M/sim_$2.jpg; ls -la $M/sim_$2.*
