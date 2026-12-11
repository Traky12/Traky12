from pathlib import Path
import argparse, os, shutil, tempfile
from xml.etree import ElementTree as E
from collections import defaultdict
import re,math,subprocess
from PIL import Image,ImageDraw,ImageColor,ImageFilter,ImageEnhance
from svgpathtools import parse_path
NS='http://www.w3.org/2000/svg';E.register_namespace('',NS)
SIZE=(1280,800);S=SIZE[0]/1600;FPS=10;SECONDS=10;N=FPS*SECONDS
def color(s):return ImageColor.getrgb(s)
def render(lang):
 root=E.parse(f'{lang}.svg').getroot(); paths={}; moves=[]; pulses=[]; stages=[]
 for parent in list(root.iter()):
  for x in list(parent):
   c=x.get('class'); a=x.attrib
   if c in ('mv','ab'):
    pat=re.search(r"offset-path:path\('([^']+)'\)",a.get('style',''))
    if pat and x.tag.endswith('circle'):
     d=pat.group(1); paths.setdefault(d,parse_path(d))
     # use only crisp inner core; duplicate source halo is recreated below
     if float(a.get('r','0'))<=4:
      offset=float(re.search(r'offset-distance:([\d.]+)%',a['style']).group(1))/100
      moves.append((d,color(a['fill']),offset,c))
    parent.remove(x)
   elif c=='st':
    stages.append(tuple(float(a[k]) for k in ['x','y','width','height']))
    # preserve underlying stage card: remove only the existing overlay
    parent.remove(x)
   elif c in ('rg','pu') and x.tag.endswith('circle'):
    if c=='rg': pulses.append((float(a['cx']),float(a['cy']),float(a['r']),color(a['stroke'])))
    parent.remove(x)
   elif c=='ch':
    x.attrib.pop('class',None);x.attrib.pop('style',None)
   elif c=='br':
    x.attrib.pop('class',None)
   elif c=='ck':
    # remain clear as original schematic; no animated success claim
    x.attrib.pop('class',None);x.attrib.pop('style',None)
   elif c=='rc':
    x.attrib.pop('class',None)
 # static composition quality only, do not modify anatomical grid or source RGB fills
 for x in root.iter():
  if x.tag.endswith('text'):
   if x.get('fill')=='#9FB8C6':x.set('fill','#B9D0DD')
   if x.get('fill')=='#43C4AD':x.set('fill','#8CE7D6')
 root.set('shape-rendering','geometricPrecision')
 E.ElementTree(root).write(f'{lang}-poster.svg',encoding='unicode')
 subprocess.run(['inkscape',f'{lang}-poster.svg','--export-width=1600',f'--export-filename={lang}-poster.png'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 # Two-pass supersampled typography and edges then downsample
 base=Image.open(f'{lang}-poster.png').convert('RGB').resize(SIZE,Image.Resampling.LANCZOS)
 base=base.filter(ImageFilter.UnsharpMask(radius=.75,percent=105,threshold=3))
 base.save(f'{lang}-static.png')
 # sample paths by arc length, not Bezier parameter, for even particle velocity
 samples={}
 for d,p in paths.items():
  L=p.length(); samples[d]=[p.point(p.ilength(L*i/199)) if 0<i<199 else p.point(i/199) for i in range(200)]
 dest=Path(f'{lang}-frames');dest.mkdir(exist_ok=True)
 for frame in range(N):
  t=frame/N; im=base.copy().convert('RGBA');overlay=Image.new('RGBA',SIZE); draw=ImageDraw.Draw(overlay,'RGBA')
  # Stage-linked pulses: ascending cyan, falling gold/neutral and evidence mint.
  stage=min(6,int(t*7))
  for d,col,off,cls in moves:
   # preserve the clockwise source route and seed spacing. One full seamless lap.
   speed=2 if cls=='mv' else 1
   pos=(t*speed+off)%1
   # avoid teleporting flashes at path boundaries
   strength=min(1,pos*12,(1-pos)*12)
   if cls=='ab': strength*=min(1,(1-pos)*4)
   for trail in range(4,-1,-1):
    u=pos-trail*.009
    if u<0:continue
    z=samples[d][round(u*199)]; px,py=z.real*S,z.imag*S
    radius=(3.9-trail*.58)*S
    alpha=int((180 if trail==0 else 72)*strength*(1-trail*.13))
    draw.ellipse((px-radius,py-radius,px+radius,py+radius),fill=(*col,alpha))
   z=samples[d][round(pos*199)];px,py=z.real*S,z.imag*S
   # small luminous rim, not a blur of the whole diagram
   rad=7*S;draw.ellipse((px-rad,py-rad,px+rad,py+rad),outline=(*col,int(92*strength)),width=1)
  # state-independent queue pulse, only during explanation of decision
  for j,(x,y,r,col) in enumerate(pulses):
   u=(t*3+j*.22)%1;rad=(r+u*10)*S
   alpha=int(95*(1-u)) if stage in (5,6) else 24
   draw.ellipse((x*S-rad,y*S-rad,x*S+rad,y*S+rad),outline=(*col,alpha),width=1)
  # illuminate current timeline card, without implying a gate passed
  x,y,w,h=stages[stage]
  draw.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),radius=8*S,outline=(136,255,231,230),width=3)
  progress=(t*7)%1
  draw.line(( (x+9)*S,(y+h-4)*S,(x+9+(w-18)*progress)*S,(y+h-4)*S),fill=(136,255,231,230),width=2)
  im=Image.alpha_composite(im,overlay).convert('RGB')
  im.save(dest/f'{frame:03}.png',compress_level=3)
 # restrained palette and delta frames; loop for motion-enabled readers
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(FPS),'-i',str(dest/'%03d.png'),'-vf','palettegen=stats_mode=diff:max_colors=256',f'{lang}-palette.png'],check=True)
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(FPS),'-i',str(dest/'%03d.png'),'-i',f'{lang}-palette.png','-lavfi','paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle','-loop','0',f'{lang}-motion.gif'],check=True)
 print(lang, 'paths',len(paths),'moving cores',len(moves),'stage cards',len(stages), 'size',Path(f'{lang}-motion.gif').stat().st_size,flush=True)
def main():
 parser=argparse.ArgumentParser(description="Render local synthetic profile animation from existing public SVGs (requires Pillow, svgpathtools, Inkscape, FFmpeg).")
 parser.add_argument("--output",type=Path,required=True,help="Directory for generated previews; does not overwrite source SVGs")
 args=parser.parse_args()
 root=Path(__file__).resolve().parents[1]
 out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix="castuo-profile-motion-") as tmp:
  old=Path.cwd()
  try:
   os.chdir(tmp)
   for lang,suffix in [('en',''),('es','.es')]:
    stem='castuo-governed-orchestration'+suffix
    shutil.copyfile(root/'assets/diagrams'/f'{stem}.svg',f'{lang}.svg')
    render(lang)
    src=Image.open(f'{lang}-static.png').convert('RGB')
    src.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).save(out/f'{stem}.motion-still.png',optimize=True)
    shutil.copyfile(f'{lang}-motion.gif',out/f'{stem}.motion-hd.gif')
  finally:
   os.chdir(old)
if __name__=='__main__':main()

