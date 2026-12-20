from PIL import ImageFont
d=[(float(l.split()[0]),*l.strip().split(' ',1)[1].split('|')) for l in open('cues')]
g=open('Alya.ass','w')
print("""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Default,Poppins,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text""",file=g)
def tm(t):return '0:0%d:%05.2f'%(int(t//60),t%60)
def s(t):return '0'+tm(t).replace('.',',')+'0'
fs=[open(x+'.srt','w') for x in ('Indonesia','Jawa','Bilingual')]
for k,(t,a,b) in enumerate(d):
 end=min(d[k+1][0]-.02 if k+1<len(d) else 206.72,{7.47:8.86,78.73:80.37,93.61:95.4,120.85:122.24,127.18:129.45,157.36:159.24,180.68:181.8}.get(t,300))
 for h,m in zip(fs,[a,b,a+'\n'+b]):print(k+1,s(t)+' --> '+s(end),m,'',sep='\n',file=h)
 for y,c,m in [(993,'FFFFFF',a),(1100,'80D4FF',b)]:
  parts=[m]
  if len(m)>27:
   p=m.split();i=min(range(1,len(p)),key=lambda n:abs(len(' '.join(p[:n]))-len(' '.join(p[n:]))));parts=[' '.join(p[:i]),' '.join(p[i:])]
  for j,z in enumerate(parts):
   yy=y+44*j-22*(len(parts)-1)
   print(f'Dialogue: 0,{tm(t)},{tm(end)},Default,,0,0,0,,{{\\pos(360,{yy})\\c&H{c}&}}{z}',file=g)
