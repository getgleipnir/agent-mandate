# frames.sh <clean main video> : pictures for the scroll film, 36 per step (desktop 1280 px, phone 72 pictures 720 px)
O=/home/user/agent-mandate/website/public/assets/film; mkdir -p $O/d $O/m /tmp/site/fr
python3 - "$1" <<'P'
import subprocess,sys
S=[(0,4.6),(4.6,10.6),(10.6,24.2),(24.2,32.2)]; fps=24; idx=[round((a+(b-a)*i/36)*fps) for a,b in S for i in range(36)]
open('/tmp/site/fr/idx.txt','w').write(' '.join(map(str,idx)))
sel='+'.join('eq(n\\,%d)'%i for i in idx)
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-vf',"select='%s'"%sel,'-vsync','0','-q:v','1','/tmp/site/fr/%03d.jpg'],check=True)
P
ls /tmp/site/fr/*.jpg | wc -l
python3 - <<'P'
from PIL import Image; from concurrent.futures import ThreadPoolExecutor as T
O='/home/user/agent-mandate/website/public/assets/film/'
def f(i):
    im=Image.open('/tmp/site/fr/%03d.jpg'%(i+1)).convert('RGB'); im.resize((1280,720),Image.LANCZOS).save(O+'d/%03d.webp'%i,quality=58,method=4)
    if i%2==0:
        w,h=im.size; c=im.crop(((w-h*4//3)//2,0,(w+h*4//3)//2,h)); c.resize((720,540),Image.LANCZOS).save(O+'m/%03d.webp'%(i//2),quality=52,method=4)
list(T(4).map(f,range(144)))
P
du -sh $O/d $O/m
