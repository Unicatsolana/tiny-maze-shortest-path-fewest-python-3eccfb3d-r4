import os,re
name=os.listdir('/input')[0]
os.makedirs('/output',exist_ok=True)
output=open('/output/'+name[:-2]+'out','w')
for maze in re.split(r'\d+\s\d+\n',open('/input/'+name).read()+'\n')[1:]:
 maze='#'*(width:=maze.index('\n')+1)+maze+'#'*width
 start,distance=maze.index('S'),0;frontier=previous={maze.index('E')}
 while frontier and start not in frontier:
  previous,frontier=frontier,{cell+step for cell in frontier for step in(-1,1,-width,width)if maze[cell+step]in'.SE'}-previous;distance+=1
 print(distance if frontier else-1,file=output)
