"""Generate caption files and international promo masters. Run from the repository root."""
from pathlib import Path
import subprocess, re, csv, sys
# Cue boundaries are indices in the Telugu transcript. A slash marks a deliberate line break.
stories={
'three-bells':('eq=gamma=1.045:saturation=0.96:contrast=1.02','91CAFF',[
(1,'I killed three people,/Meghana.'),
(2,"You're next."),
(4,'Behind his voice,/I heard something.'),
(5,'Three little bells.'),
(6,'Mum hung them/on the studio door.'),
(7,'The caller was/right here.'),
(8,"Meghana, it's Dad."),
(9,'Open the door.'),
(10,'But through the glass,'),
(11,'Dad was telling me/not to open it.')]),
'a-trace-in-salt':('eq=saturation=0.95:contrast=1.025','A3DDFF',[
(2,'They arrested my son/for four murders.'),
(3,'Beside each body,/the same boot print.'),
(4,'A flower in the centre./Eight petals.'),
(6,"I carved that flower/into my son's boots."),
(7,'It put him behind bars.'),
(8,'Ten footprints.'),

(10,'Every one of them/from a right boot.')]),
'her-voice':('eq=gamma=1.025:saturation=0.95','AFD6FF',[
(1,'Mum died a year ago.'),
(2,'I still called her number/every day.'),
(3,'My little brother/has her number now.'),
(5,'Sis, why call every day/if you won’t talk?'),
(6,'Listen to this.'),
(7,'Sweetheart,/have you eaten?'),
(9,'The next day,/I called again.'),
(10,'This time, I spoke first.'),
(11,'Hey, little brother./Have you eaten?')])}
def seconds(s):
 h,m,v=s.replace(',','.').split(':')
 return 3600*int(h)+60*int(m)+float(v)
def stamp(t):
 return '0:%02d:%05.2f'%(t//60,t%60)
for name,(grade,gold,cues) in stories.items():
 if sys.argv[1:] and name not in sys.argv[1:]: continue
 folder=Path(name)/'edit'
 times=re.findall(r'(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)',(folder/'Telugu.srt').read_text())
 template=(folder/'title.ass').read_text().split('Dialogue: 1')[0]
 template=re.sub(r'Style: T,.*','Style: T,Liberation Sans,52,&H00FFFFFF,&H00FFFFFF,&H40100906,&H80000000,-1,0,0,0,100,100,0,0,1,2,2,2,36,36,245,1',template)
 start=0
 srt=''
 for n,(stop,caption) in enumerate(cues,1):
  a,b=times[start][0],times[stop-1][1]
  srt+=f'{n}\n{a} --> {b}\n'+caption.replace('/','\n')+'\n\n'
  line=caption.replace('/',r'\N')
  if stop==len(times) or (name,stop) in [('three-bells',5),('her-voice',7),('a-trace-in-salt',8)]:
   line=r'{\1c&H'+gold+r'&}'+line
  template+=f'Dialogue: 1,{stamp(seconds(a))},{stamp(seconds(b))},T,,0,0,0,,'+r'{\fad(40,40)}'+line+'\n'
  start=stop
 last=list(csv.reader((folder/'Cuts.csv').open()))[-1]
 template+=f'Dialogue: 2,{stamp(int(last[1])/24+.28)},{stamp(int(last[2])/24-.09)},T,,0,0,0,,'+r'{\an5\pos(360,938)\fs27\fsp4\b0\bord0\shad0\fad(260,300)}RAM JANGALA'+'\n'
 (folder/'English.srt').write_text(srt.rstrip()+chr(10))
 (folder/'English.ass').write_text(template)
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i','Picture.mp4','-i','../promo.mp4','-map','0:v','-map','1:a','-vf',grade+',ass=English.ass','-c:v','libx264','-threads','4','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','copy','-metadata','artist=Ram Jangala','-metadata:s:a:0','language=tel','-movflags','+faststart','../international.mp4'],cwd=folder,check=True)
