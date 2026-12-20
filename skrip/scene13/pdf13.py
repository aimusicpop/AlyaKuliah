from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from pathlib import Path
c=Canvas('Scene13.pdf',pagesize=(900,620))
for f in sorted(Path('Scene13').glob('*.txt')):
 title,vo,fx,*prompts=f.read_text().splitlines();ps=[p for p in prompts if p];c.setFillColorRGB(.99,.97,.94);c.rect(0,0,900,620,fill=1,stroke=0);c.setFillColorRGB(.19,.14,.3);c.setFont('Helvetica-Bold',13);c.drawString(30,585,'ALYA    /    SCENE 13     •     '+f.stem);c.setFont('Helvetica-Bold',23);c.drawString(30,547,title)
 for i,p in enumerate(ps):c.drawImage('Scene13/'+p[:3]+'.png',30+i*227,115,216,384)
 x=45+227*len(ps);y=494
 for label,s in [('DIALOG',vo),('SFX',fx)]+[(p[:3],p.split('speech. ')[1]) for p in ps]+[('GAYA',ps[0][4:].split('speech. ')[0]+'speech.')]:
  if label=='GAYA':x=30;y=87
  c.setFont('Helvetica-Bold',11);c.drawString(x,y,label);y-=17;c.setFont('Helvetica',12)
  for l in simpleSplit(s,'Helvetica',12,870-x):c.drawString(x,y,l);y-=15
  y-=12
  if label!='GAYA':assert y>85,(y,f)
 c.showPage()
c.save()
