import json,os,urllib.request as U
S=[(i//4,i%4*2+i//4%2)for i in range(32)]
D1=[3,4,-5,-4,4,5,-4,-3];T=[];J=[]
for i in range(32):
 r,f=S[i];t=[];j=[]
 for d in range(4):
  x=1-2*(d//2);y=2*(d&1)-1
  if 0<=r+x<8 and 0<=f+y<8:
   k=i+D1[r%2*4+d];t+=[(k,d)]
   if 0<=r+2*x<8 and 0<=f+2*y<8:j+=[(k,k+D1[4-r%2*4+d],d)]
 T+=[t];J+=[j]
BM=[100+(0,5,10,17,26,38,55,0)[r]+6*(1<f<6)+7*(r<1)for r,f in S];WM=BM[::-1];BK=[200-2*abs(2*r-7)-2*abs(2*f-7)for r,f in S]
M=9999;I=10**6;TT={}
def bt(x):
 while x:y=x&-x;yield y.bit_length()-1;x^=y
def E(a,b,c,d,s):
 v=0;bc=int.bit_count
 for x,ps,sg in(a,BM,1),(b,BK,1),(c,WM,-1),(d,BK,-1):
  for i in bt(x):v+=sg*ps[i]
 v+=(100*(bc(a)-bc(c))+190*(bc(b)-bc(d)))*(24-bc(a|b|c|d))//12;return v*(1-2*s)
def G(a,b,c,d,s):
 v=[a,b,c,d];o,k=v[2*s:2*s+2];O=sum(v);F=O^o^k;R=[]
 def D(p,o2,f2,pa,cp,kg,R=R):
  fd=0
  for mid,ld,dr in J[p]:
   if(kg or dr//2==s)and f2>>mid&1 and not o2>>ld&1:
    fd=1;o3=o2&~(1<<p)&~(1<<mid)|1<<ld
    if not kg and ld>>2==7-7*s:R+=[(pa+(ld,),cp+(mid,))]
    else:D(ld,o3,f2&~(1<<mid),pa+(ld,),cp+(mid,),kg)
  if not fd and cp:R+=[(pa,cp)]
 for i in bt(o|k):D(i,O,F,(i,),(),k>>i&1)
 return R or[((i,j),())for i in bt(o|k)for j,dr in T[i]if(k>>i&1 or dr//2==s)and not O>>j&1]
def AP(a,b,c,d,s,mv):
 p,cp=mv;x=p[0];y=p[-1];v=[a,b,c,d];kg=v[s*2+1]>>x&1
 v[s*2]&=~(1<<x);v[s*2+1]&=~(1<<x)
 for q in cp:r=1<<q;v[2-2*s]&=~r;v[3-2*s]&=~r
 v[s*2+(kg or y>>2==7-7*s)]|=1<<y;return tuple(v)
X=StopIteration
def SR(a,b,c,d,s,dp,al,be,pl,nc):
 global ND;ND+=1
 if ND>LIM:raise X
 if nc>39:return 0
 if dp<1:
  ms=G(a,b,c,d,s)
  if not ms:return -M+pl
  if not ms[0][1]:return E(a,b,c,d,s)
  bs=-I
  for mv in ms:
   sc=-SR(*AP(a,b,c,d,s,mv),s^1,0,-be,-al,pl+1,0);bs=max(bs,sc);al=max(al,sc)
   if al>=be:break
  return bs
 ky=a,b,c,d,s;en=TT.get(ky);tm=en and en[3]
 if en and en[0]>=dp:
  sc=en[2];sc-=pl*(sc>9e3)-pl*(sc<-9e3)
  if en[1]<1 or(sc>=be if en[1]==1 else sc<=al):return sc
 ms=G(a,b,c,d,s)
 if not ms:return -M+pl
 ms.sort(key=lambda m:-(1e7*(m==tm)+4e4*(m==K[pl])+(sum(100+90*((d,b)[s]>>q&1)for q in m[1])*10 if m[1] else H[m[0][0]][m[0][-1]]+6e4*(m[0][-1]>>2==7-7*s))))
 bs=-I;aa=al;fl=2
 for ix,mv in enumerate(ms):
  nb=AP(a,b,c,d,s,mv);n2=(nc+1)*(not mv[1]);nd=dp-(not mv[1]and(mv[0][-1]>>2!=7-7*s or (b,d)[s]>>mv[0][0]&1))
  sc=-SR(*nb,s^1,nd,-be,-aa,pl+1,n2)if not ix else -SR(*nb,s^1,nd-(dp>2 and ix>2 and not mv[1]),-aa-1,-aa,pl+1,n2)
  if ix and aa<sc<be:sc=-SR(*nb,s^1,nd,-be,-aa,pl+1,n2)
  if sc>bs:bs=sc;bm=mv
  if sc>aa:aa=sc;fl=0
  if aa>=be:
   fl=1;H[mv[0][0]][mv[0][-1]]+=dp*dp*(not mv[1]);K[pl]=mv;break
 len(TT)>2e5 and TT.clear();TT[ky]=(dp,fl,bs+pl*(bs>9e3)-pl*(bs<-9e3),bm);return bs
def CH(a,b,c,d,s,nc,rt):
 global ND,H,K,LIM
 if len(rt)<2:return rt[0]
 H=[[0]*32 for i in S];K=[0]*99;LIM=18e3+(24-(a|b|c|d).bit_count())**2*40;ND=0;bs=rt[0];dp=1
 while dp<31:
  try:
   aa=-I;cur=0
   for mv in sorted(rt,key=lambda m:m!=bs):
    nb=AP(a,b,c,d,s,mv);n2=(nc+1)*(not mv[1])
    sc=-SR(*nb,s^1,dp-1,-aa-1,-aa,1,n2)if cur else -SR(*nb,s^1,dp-1,-I,-aa,1,n2)
    if cur and sc>aa:sc=-SR(*nb,s^1,dp-1,-I,-aa,1,n2)
    if sc>aa:aa=sc;cur=mv
   bs=cur;dp+=1
  except X:break
 return bs
def P(pos):
 f=pos.split();v=[0]*4
 for i,ch in enumerate(f[0]):
  if ch>".":v["bBwW".index(ch)]|=1<<i
 return *v,f[1]>"b",int(f[2])
def MP(s):
 p=[(ord(s[i+1])-49)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)];cp=[]
 for x,y in zip(p,p[1:]):
  ra,fa=S[x];rb,fb=S[y]
  if abs(rb-ra)==2:cp+=[(ra+rb)*2+(fa+fb)//4]
 return tuple(p),tuple(cp)
def MS(mv):return"".join(chr(97+S[i][1])+chr(49+S[i][0])for i in mv[0])
def main():
 u=os.environ["MAKEFUN_ENV_URL"]
 def post(p,b):
  q=U.Request(u+p,json.dumps(b).encode(),{"content-type":"application/json"})
  with U.urlopen(q)as r:return json.load(r)
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   a,b,c,d,s,nc=P(g["position"]);rt=[MP(x)for x in g["legal_moves"]]
   try:mv=MS(CH(a,b,c,d,s,nc,rt))
   except:mv=0
   if mv not in g["legal_moves"]:mv=max(g["legal_moves"],key=len)
   g=post("/move",{"game":g["game"],"move":mv})
main()
