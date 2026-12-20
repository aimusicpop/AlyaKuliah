import subprocess as sp, csv
cuts=[(0,1),(4.1,1),(8.7,2),(13,2),(18.5,3),(21.3,3),(25.4,4),(30.9,1),(34.3,4),(38,2),(42.6,5),(48.8,5),(53.5,6),(56.8,2),(61.35,7),(65.7,7),(69.3,8),(74.9,8),(77.7,12),(81.6,9),(85.4,9),(89.5,10),(96.8,10),(102.4,11),(108.4,11),(113.7,11),(119.3,12),(127.1,8),(131.5,13),(139.8,12),(145.6,7),(150.5,14),(156.6,14),(160.5,15),(165.8,15),(169.2,16),(173,15),(176,15),(182.9,14),(189,10),(194.3,16),(202.2,16),(206.75,0)]
f=open('list','w');w=csv.writer(open('Timeline.csv','w'));w.writerow(['Mulai (s)','Akhir (s)','Panel','Gerak'])
for k,((a,i),(b,_)) in enumerate(zip(cuts,cuts[1:])):
 n=round(b*24)-round(a*24);u=f'(0.5-0.5*cos(PI*on/{n}))'
 z=f'1+0.105*{u}' if k%2==0 else f'1.16-0.13*{u}'
 w.writerow([a,b,i,'Push in' if k%2==0 else 'Pull back'])
 name=f's{k}.mp4'; print('file '+name,file=f)
 vf=f"scale=1800:2250:force_original_aspect_ratio=increase,crop=1800:2250,zoompan=z='{z}':x='(iw-iw/zoom)*(.3+.4*{u})':y='(ih-ih/zoom)*.4':d={n}:s=720x900:fps=24,setsar=1,format=yuv420p"
 sp.run(['ffmpeg','-loglevel','error','-y','-i',f'panel{i:02}.png','-vf',vf,'-preset','ultrafast','-crf','16',name],check=True)
