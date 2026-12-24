# piezas de la muestra de costura: bolita de estambre, cartón, tela y botón dorado (dibujadas con cuentas, sin imágenes de nadie)
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
rng=np.random.default_rng(7)
def norm(v): return v/np.maximum(1e-6,np.linalg.norm(v,axis=-1,keepdims=True))
L=norm(np.array([-.45,-.75,.75])); H=norm(L+np.array([0,0,1.]))
def ruido(n,k,s=0):
  r=np.random.default_rng(s).random((k,k)).astype(np.float32); return np.asarray(Image.fromarray((r*255).astype(np.uint8)).resize((n,n),Image.BICUBIC),np.float32)/255
def hexa(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
def guarda(rgb,a,f,n,q=88):
  im=Image.fromarray((np.clip(np.dstack([rgb,a]),0,1)*255).astype(np.uint8)).resize((n,n) if isinstance(n,int) else n,Image.LANCZOS); im.save(f,quality=q,method=6); return im
def gris(l,a,f,n,q=90): guarda(np.repeat(np.clip(l/1.5,0,1)[...,None],3,2),a,f,n,q)
def bola(sem,f,out=300):
  N=out*2; M=1.1; y,x=np.mgrid[0:N,0:N].astype(np.float32); x=(x/N*2-1)*M; y=(y/N*2-1)*M; r2=x*x+y*y; r=np.sqrt(r2); z=np.sqrt(np.maximum(0,1-r2)); p=np.dstack([x,y,z]); R=np.random.default_rng(sem)
  parches=[((1,.2,.1),0,2.,.105)]
  for i in range(11):
    a=R.uniform(0,np.pi); t=R.uniform(-.25,.55); parches.append(((np.cos(a),np.sin(a),t),R.uniform(-.35,.45),R.uniform(.22,.4),.105))
  lado=[]
  hN=np.zeros((N,N,3),np.float32); hN[...]=p; sh=np.ones((N,N),np.float32); tono=np.ones((N,N),np.float32); banda=np.zeros((N,N),np.float32); som=np.zeros((N,N),np.float32)
  for k,(ax,d0,bw,w) in enumerate(parches+lado):
    ax=norm(np.array(ax,dtype=np.float32)); d=p@ax; u=(d-d0+bw)/w; n=round(2*bw/w); w2=2*bw/n; u=(d-d0+bw)/w2; m=(u>=0)&(u<n)&(r2<1)
    fuera=np.where(d<d0-bw,d0-bw-d,d-d0-bw); s=np.clip(fuera/.07,0,1); 
    if k: sh=np.where(~m,sh*(.55+.45*s),sh)
    fr=u-np.floor(u); e=fr*2-1; al=np.sqrt(np.maximum(0,1-e*e))
    b1=norm(np.cross(ax,np.array([.3,.2,.93]))); b2=np.cross(ax,b1); ph=np.arctan2(p@b2,p@b1); giro=np.sin(ph*46+e*1.5+np.floor(u)*1.7)
    tn=ax-p*(p@ax)[...,None]; tn=norm(tn); lg=np.cross(p,tn)
    q=norm(p*(.35+al[...,None])+tn*(e*.95)[...,None]+lg*(giro*.20)[...,None]+tn*(giro*.12)[...,None])
    hN=np.where(m[...,None],q,hN); t0=.93+.11*R.random(n+1)[np.clip(np.floor(u).astype(int),0,n)]
    tono=np.where(m,t0*(.62+.38*np.sqrt(al))*(.95+.05*giro),tono); sh=np.where(m,1,sh)
    if k>=len(parches): banda=np.where(m,1,banda); som=np.maximum(som,np.where(m,0,(1-np.clip(fuera/.09,0,1))))
  dif=np.clip(hN@L,0,1); amb=.58+.18*(-hN[...,1])+.1*hN[...,2]; esp=np.clip(hN@H,0,1)**14*.10
  luz=1.17*(amb+.72*dif)*tono*sh*(.78+.22*z**.6)*(.93+.14*np.random.default_rng(sem+5).random((N,N)))+esp*1.4
  a=np.clip((1-r)*N/2/M/1.5,0,1); im=Image.new('L',(N,N),0); dr=ImageDraw.Draw(im); Q=np.random.default_rng(sem+9)
  for i in range(420):
    t=Q.uniform(0,6.283); l=Q.uniform(.015,.06); k2=Q.uniform(-.09,.09); pts=[((np.cos(t+k2*s)*(.985+l*s)/M+1)*N/2,(np.sin(t+k2*s)*(.985+l*s)/M+1)*N/2) for s in (0,.5,1)]; dr.line(pts,fill=int(Q.uniform(90,190)),width=1)
  A=np.maximum(a,np.asarray(im,np.float32)/255); gris(np.where(a<.5,.8+.35*np.clip(-y,0,1),luz),A,f,out,88)
def etiqueta(suf,hb,out=300):   # la faja de cartón que le da la vuelta a la bolita, recta (Roger): el canto del cartón, el papel de encima y su brillo
  N=out*2; M=1.1; y,x=np.mgrid[0:N,0:N].astype(np.float32); x=(x/N*2-1)*M; y=(y/N*2-1)*M; r=np.hypot(x,y); z=np.sqrt(np.maximum(0,1-r*r)); g=.048; cu=np.sqrt(np.maximum(0,1-(x/1.0)**2)); cir=np.clip((1.004-r)*N/2/M/1.5,0,1); d=y
  R=np.random.default_rng(6); den=np.clip((hb-np.abs(d))*N/2/M/1.2,0,1); fu=np.maximum(np.abs(d)-hb,0); som=np.where(d>0,.66*np.exp(-fu/.055),.36*np.exp(-fu/.03))
  onda=.5+.5*np.sin(np.arcsin(np.clip(x,-1,1))*64); canto=(.62+.42*onda)*(.70+.32*cu)*np.where(d>0,.86,1.08); gris(np.where(den>.5,canto,0),np.where(den>.5,den,som)*cir,'canto'+suf,out,90)   # las onditas del cartón, por arriba y por abajo
  hp=hb-g; e=hp-np.abs(d); dp=np.clip(e*N/2/M/1.2,0,1); pap=.99+.018*(R.random((N,N))-.5)+.02*(ruido(N,60,9)-.5); luz=(.66+.31*cu**.8-.05*x-.05*(d/hp))*pap
  luz*=np.where(np.abs(e-.030)<.0085,.52,1); luz*=1-.16*np.exp(-np.clip(e,0,1)/.012)*(d>0); luz+=.12*np.exp(-np.clip(e,0,1)/.012)*(d<0); gris(luz,dp*cir,'faja'+suf,out,92)
  # el brillo: papel lisito; una franja de luz a la izquierda, otra delgadita a la derecha y un reflejo suave en la mitad de arriba
  an=np.arcsin(np.clip(x,-1,1)); f1=np.maximum(np.exp(-((an+.70+.12*d/hp)/.15)**8)*.92,np.exp(-((an+.42+.12*d/hp)/.045)**6)*.75); f2=np.exp(-((an-.98+.12*d/hp)/.075)**6)*.80; li=-.10*hp+.05*np.sin(an*1.2); f3=np.clip((li-d)/(hp*.05),0,1)*(.26+.24*np.clip(-d/hp,0,1)); A=np.clip(1-(1-f1)*(1-f2)*(1-f3),0,.95)*np.clip((e-.012)*N/2/M/1.5,0,1)*cir; gris(np.ones((N,N)),A,'brillo'+suf,out,90)
def tela(f,fp,out=420):
  N=out*2; M=1.04; y,x=np.mgrid[0:N,0:N].astype(np.float32); X=(x/N*2-1)*M; Y=(y/N*2-1)*M; th=np.arctan2(Y,X); r=np.hypot(X,Y); bo=.985+.006*np.sin(th*9+1)+.004*np.sin(th*23)
  w=9.; u=(x/w)%1; v=(y/w)%1; par=((np.floor(x/w)+np.floor(y/w))%2)>0; hil=np.where(par,np.sqrt(np.clip(1-(u*2-1)**2,0,1)),np.sqrt(np.clip(1-(v*2-1)**2,0,1))); tex=.84+.18*hil+.05*(np.random.default_rng(2).random((N,N))-.5)
  arr=ruido(N,7,11)-.5; gy,gx=np.gradient(np.asarray(Image.fromarray((arr*255+128).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)),np.float32)); luz=1+np.clip((-gx-gy)*.045,-.10,.10)
  dob=np.clip((r-.80)/.02,0,1); luz=luz*(1+.07*dob)*(1-.20*np.exp(-((r-.795)/.018)**2))*(1-.33*np.clip((r-.93)/.06,0,1)**2); luz*=1-.30*np.exp(-(r/.085)**2)-.05*(1-np.clip(r/.75,0,1)); luz*=1+.06*(-Y)
  ns=44; fr=(th/6.2832*ns)%1; e=np.abs(fr-.5)/.31; rr=(r-.875)/.017; ov=np.clip(1-(rr**2+np.clip((e-.7)/.3,0,2)**2),0,1); som=np.exp(-((r-.885)/.022)**2)*(e<1.05); gris(tex*luz*(1-.32*som),np.clip((bo-r)*N/2/M/1.5,0,1),f,out,86); gris(.60+.5*np.sqrt(ov)+.10*np.sin(fr*44+rr*2),np.clip(ov*6,0,1),fp,out,88)
def dorado(f,fh,out=260,o=.215,rh=.112,gr=.062):
  N=out*2; M=1.03; y,x=np.mgrid[0:N,0:N].astype(np.float32); X=((x+.5)/N*2-1)*M; Y=((y+.5)/N*2-1)*M; r=np.hypot(X,Y)
  def alt(X,Y):
    r=np.hypot(X,Y); h=np.where(r>.70,.17*np.sqrt(np.clip(1-((r-.85)/.155)**2,0,1)),0)+np.where(r<=.70,.03*np.clip(1-(r/.70)**2,0,1),0)
    for a in (-1,1):
      for b in (-1,1): q=np.hypot(X-a*o,Y-b*o); h=h+.035*np.exp(-((q-(rh+.023))/.03)**2)
    return h
  h=alt(X,Y); gy,gx=np.gradient(h,2*M/N); n=norm(np.dstack([-gx,-gy,np.ones_like(h)*.75])); ref=2*n[...,2:3]*n-np.array([0,0,1]); t=ref@norm(np.array([-.35,-.9,.25])); k=.5+.5*t; v=.5+.5*np.sin(ref[...,0]*3.2+ref[...,1]*4.6+.6)
  s=.2+.8*np.clip(k*.75+v*.35,0,1); s*=(.97+.06*ruido(N,160,5))*(1-.42*np.exp(-((r-.705)/.03)**2)); H=np.zeros_like(s); HA=np.zeros_like(s)
  for a in (-1,1):
    for b in (-1,1): q=np.hypot(X-a*o,Y-b*o); s=np.where(q<rh,.02+.07*np.clip((Y-b*o)/rh,0,1),s)
  for (x0,y0,x1,y1) in ((-o,-o,o,o),(o,-o,-o,o)):
    L2=np.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L2,(y1-y0)/L2; al=(X-x0)*ux+(Y-y0)*uy; pe=-(X-x0)*uy+(Y-y0)*ux; so=np.exp(-((pe-.025)/(gr+.01))**2)*((al>0)&(al<L2)); s*=1-.4*so; H*=1-.4*so; ex=np.maximum(np.maximum(-al,al-L2),0); q=np.hypot(pe,ex)/gr; m=q<1; H=np.where(m,.55+.5*np.sqrt(np.clip(1-q*q,0,1))+.13*np.sin(al*70+pe*30)-.1*(pe/.06),H); HA=np.maximum(HA,np.clip((1-q)*8,0,1))
  gris(s*1.5,np.clip((1-r)*N/2/M/1.5,0,1),f,out,92); gris(H,HA,fh,out,92)
for i,s in enumerate((3,8,13)): bola(s,'bola%d.webp'%i)
etiqueta('.webp',.36); etiqueta('_i.webp',.53); tela('tela.webp','puntadas.webp'); dorado('boton.webp','cruz.webp'); dorado('boton_x.webp','cruz_x.webp',o=.275,rh=.125,gr=.092)   # el de salir (rojo): hoyitos más separados y hilo grueso, para que se lea como ✕

# ---- segunda parte: bolsillos, etiqueta colgada y parche ----
def caja(x,y,x0,y0,x1,y1,r):   # distancia hacia adentro de un cuadro con esquinas redondas (r arriba, r abajo)
  cy=(y0+y1)/2; R=np.where(y<cy,r[0],r[1]); dx=np.maximum(np.maximum(x0+R-x,x-(x1-R)),0); dy=np.maximum(np.maximum(y0+R-y,y-(y1-R)),0); dentro=np.minimum(np.minimum(x-x0,x1-x),np.minimum(y-y0,y1-y)); return np.where((dx>0)&(dy>0),R-np.hypot(dx,dy),dentro)
def trama(N,w=9.,s=2):
  y,x=np.mgrid[0:N,0:N].astype(np.float32); u=(x/w)%1; v=(y/w)%1; par=((np.floor(x/w)+np.floor(y/w))%2)>0; hil=np.where(par,np.sqrt(np.clip(1-(u*2-1)**2,0,1)),np.sqrt(np.clip(1-(v*2-1)**2,0,1))); return .85+.18*hil+.05*(np.random.default_rng(s).random((N,N))-.5)
def punt(t,n,rr):   # puntadas: t = avance 0..1 a lo largo, n = cuántas, rr = qué tan lejos de la línea (-1..1)
  e=np.abs((t*n)%1-.5)/.33; ov=np.clip(1-(rr**2+np.clip((e-.7)/.3,0,2)**2),0,1); return (.62+.46*np.sqrt(ov)+.08*np.sin(t*n*44+rr*2)),np.clip(ov*5,0,1),np.exp(-(rr/1.35)**2)*(e<1.05)
def bolsillos(out=220):
  N=out*2; y,x=np.mgrid[0:N,0:N].astype(np.float32)/N; px=1/N; T=trama(N); AA=lambda d:np.clip(d/px/1.2,0,1)
  # el forro, atrás
  d=caja(x,y,.075,.10,.925,.93,(.13,.17)); l=(.97-.20*np.clip((y-.35)/.3,0,1)-.10*np.exp(-d/.03))*(.94+.06*T); gris(l,AA(d),'bolsa_forro.webp',out,88)
  def frente(y0,f,rj):
    hw=.445-.030*np.clip((y-y0)/(.97-y0),0,1); d=np.minimum(caja(x,y,.055,y0,.945,.97,(.035,.19)),hw-np.abs(x-.5)); arr=ruido(N,6,21)-.5; gy,gx=np.gradient(np.asarray(Image.fromarray((arr*255+128).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)),np.float32)); l=T*(1.02+np.clip((-gx-gy)*.05,-.08,.08)-.10*(y-y0)/(.97-y0)); l*=1-.30*np.exp(-d/.014); do=.11; l*=np.where(y<y0+do,1.08,1)*(1-.30*np.exp(-((y-y0-do)/.008)**2)); 
    # puntadas: una línea bajo el dobladillo y otra en U por la orilla
    L=np.zeros((N,N)); A=np.zeros((N,N)); c=.066
    l1,a1,s1=punt((x-.1)/.8,13,(y-(y0+do-.027))/.0125); m=(x>.095)&(x<.905); L=np.where(a1*m>0,l1,L); A=np.maximum(A,a1*m); l*=1-.30*s1*m*np.clip((y-(y0+do-.045))/.01,0,1)
    ang=np.arctan2(y-(y0+.97)/2,x-.5); per=np.where(y<.78,np.sign(x-.5)*(1.0+(.78-y)*2.6),np.arctan2(x-.5,(y-.60))/1.13*1.0); l2,a2,s2=punt(per*.5+.5,17,(d-c)/.0125); m=y>y0+do+.03; L=np.where((a2*m)>A,l2,L); A=np.maximum(A,a2*m); l*=1-.30*s2*m
    som=np.where(d<0,0,0); gris(l,AA(d),f+'.webp',out,88); gris(L,A,f+'_p.webp',out,88); return d
  frente(.56,'bolsa',0); frente(.13,'bolson',0)
  # la solapa del inventario
  yb=.60-.13*np.abs((x-.5)/.46)**2.2; d=np.minimum(caja(x,y,.035,.07,.965,.75,(.13,.02)),(yb-y)*.93); l=T*(1.10-.16*(y/.6))*(1-.30*np.exp(-np.clip(d,0,1)/.014)); per=(x-.05)/.9; l2,a2,s2=punt(per,15,((yb-y)*.93-.058)/.0125); m=(x>.10)&(x<.90); l*=1-.30*s2*m; so=np.exp(-np.clip(-d,0,1)/.035)*.55*(y>.3)*(x>.06)*(x<.94); gris(np.where(d>0,l,0),np.where(d>0,AA(d),so),'solapa.webp',out,88); gris(l2,a2*m,'solapa_p.webp',out,88)
def tarjeta(W=240,H=96):   # la etiqueta colgada: cartón con papel brilloso; se estira por el centro
  K=2; y,x=np.mgrid[0:H*K,0:W*K].astype(np.float32)/K; R=np.random.default_rng(31); d=caja(x,y,2,2,W-2,H-2,(16,16)); AA=lambda q:np.clip(q*1.6,0,1); onda=.5+.5*np.sin(x*1.15); gris((.62+.40*onda)*np.where(y>H/2,.88,1.06),AA(d),'tarj_canto.webp',(W,H),90)
  d2=caja(x,y,3,7,W-3,H-8,(12,12)); l=1.0-.07*(y/H)+.02*(R.random(x.shape)-.5); l*=1-.30*np.exp(-((d2-7)/1.3)**2); l+=.08*np.exp(-np.clip(d2,0,99)/2)*(y<H/2); l-=.12*np.exp(-np.clip(d2,0,99)/2)*(y>H/2); gris(l,AA(d2),'tarj.webp',(W,H),92)
  li=H*.47; f3=np.clip((li-y)/2,0,1)*(.26+.26*np.clip((li-y)/li,0,1)); u=x+(y-H/2)*.42; f1=np.maximum(np.exp(-((u-26)/7.5)**8)*.9,np.exp(-((u-40)/2.6)**6)*.7); f2=np.exp(-((u-(W-22))/3.4)**6)*.75; gris(np.ones_like(x),np.clip(1-(1-f1*.55)*(1-f2*.55)*(1-f3*.6),0,.95)*AA(d2-2),'tarj_brillo.webp',(W,H),90)
bolsillos(); tarjeta(); gris(trama(144)[:144,:144],np.ones((144,144)),'trama.webp',72,88)
def moneda(f,out=200):   # la moneda de peluche: cojincito de felpa con su costura alrededor y una estrella acolchada cosida encima
  N=out*2; M=1.10; y,x=np.mgrid[0:N,0:N].astype(np.float32); X=(x/N*2-1)*M; Y=(y/N*2-1)*M; th=np.arctan2(X,-Y); R=np.random.default_rng(12)
  bo=1+.010*np.sin(th*7+1)+.008*np.sin(th*13); r=np.hypot(X,Y)/bo
  def estrella(X,Y,R1,R2,red):   # distancia hacia adentro, con las puntas redonditas
    r=np.hypot(X,Y); th=np.arctan2(X,-Y); k=np.pi/5; a=np.abs((th+k)%(2*k)-k); bx,by=R2*np.cos(k),R2*np.sin(k); px,py=r*np.cos(a),r*np.sin(a); L2=np.hypot(bx-R1,by); d=((bx-R1)*py-by*(px-R1))/L2; d=np.where(True,-d if ((bx-R1)*0-by*(0-R1))<0 else d,d); return d+red*np.clip((r-(R1-.20))/.20,0,1)*-1.0
  d=estrella(X,Y+.02,.74,.40,.0); d=np.asarray(Image.fromarray((np.clip((d+.2)/.6,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(N*.028)),np.float32)/255*.6-.2-.018; d=np.asarray(Image.fromarray((np.clip((d+.2)/.6,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)),np.float32)/255*.6-.2; e=np.clip(d/.20,0,1)
  coj=np.sqrt(np.clip(1-(np.clip(r,0,1))**2.6,0,1))*.50; sur=-.085*np.exp(-((r-.80)/.035)**2)
  # hundiditos de la costura
  ns=20; fr=(th/6.2832*ns)%1; sur+=-.030*np.exp(-((r-.80)/.07)**2)*np.cos((fr-.5)*6.2832)
  est=.150*np.sqrt(np.clip(1-(1-e)**2,0,1)); h=coj+sur+est
  pelo=(ruido(N,190,3)-.5)*.6+(ruido(N,110,4)-.5)*.5+(R.random((N,N))-.5)*.25; h=h+.0060*pelo
  gy,gx=np.gradient(h,2*M/N); n=norm(np.dstack([-gx,-gy,np.ones_like(h)*.85])); dif=np.clip(n@L,0,1); fre=np.clip(1-n[...,2],0,1)
  luz=.66+.52*dif+.10*(-n[...,1])+.22*fre**2+.09*pelo
  c1,c2=hexa('#ffc436'),hexa('#fff3c0'); m=np.clip(d*N/2/M/1.6,0,1)[...,None]; col=c1+(c2-c1)*m; rgb=col*np.clip(luz,.35,1.02)[...,None]**np.array([.72,1.0,1.18]); rgb=rgb+(1-rgb)*np.clip(luz-1.02,0,1)[...,None]*.6
  so=np.exp(-np.clip(-d,0,9)/.055)*(d<0)*np.where(Y>-.2,1,.6); rgb*=(1-.38*so*(r<1))[...,None]*np.array([1,.96,.86])**(.6*so)[...,None]; rgb*=(1-.26*np.exp(-((r-.80)/.030)**2))[...,None]
  # puntadas gruesas: alrededor y en la orilla de la estrella
  l1,a1,s1=punt(th/6.2832+.5,ns,(r-.80)/.030); rgb*=(1-.25*s1)[...,None]; rgb=np.where((a1>0)[...,None],rgb*(1-a1[...,None])+hexa('#a8651a')*np.clip(l1,0,1.1)[...,None]*a1[...,None],rgb)
  a=np.clip((1-r)*N/2/M/2,0,1); im=Image.new('L',(N,N),0); dr=ImageDraw.Draw(im); Q=np.random.default_rng(9)
  for i in range(900):
    t=Q.uniform(0,6.283); l=Q.uniform(.02,.075); k2=Q.uniform(-.10,.10); b=1+.010*np.sin(t*7+1)+.008*np.sin(t*13); pts=[((np.sin(t+k2*s)*(b*.975+l*s)/M+1)*N/2,(-np.cos(t+k2*s)*(b*.975+l*s)/M+1)*N/2) for s in (0,.5,1)]; dr.line(pts,fill=int(Q.uniform(110,220)),width=2 if i%3==0 else 1)
  pe=np.asarray(im,np.float32)/255; rgb=np.where((a<.6)[...,None],c1*(.86+.24*np.clip(-Y,-1,1))[...,None],rgb); guarda(rgb,np.maximum(a,pe),f,out,92)
moneda('moneda.webp')
def globito(f,W=108,H=140):   # globito de tela: gajos cosidos, su nudo y brillo suave (se pinta del color que toque)
  K=2; y,x=np.mgrid[0:H*K,0:W*K].astype(np.float32)/(W*K); X=(x-.5)/.455; cy=.50; Y=(y-cy)/np.where(y<cy,.455,.60); r=np.sqrt(X*X/np.where(y<cy,1,(1-.20*np.clip((y-cy)/.6,0,1)**1.5)**2)+Y*Y); z=np.sqrt(np.clip(1-r*r,0,1)); n=norm(np.dstack([X,Y*.9,z+.12])); T=np.asarray(Image.fromarray((np.clip(trama(W*K,7.,5),0,1.2)/1.2*255).astype(np.uint8)).resize((W*K,H*K)),np.float32)/255*1.2
  l=(.58+.55*np.clip(n@L,0,1)+.10*(-n[...,1]))*(.55+.45*T); l+=.34*np.exp(-(((X+.40)/.17)**2+((Y+.42)/.24)**2))
  for a in (-.36,.36):   # las costuras de los gajos
    u=X/np.maximum(.15,np.sqrt(np.clip(1-Y*Y,0,1))); d=(u-a)*np.sqrt(np.clip(1-Y*Y,0,1)); l*=1-.26*np.exp(-(d/.030)**2)*(r<1); e=np.abs(((y*16)%1)-.5)/.33; l=np.where((np.abs(d-.045*np.sign(a))<.022)&(e<1)&(r<.96),l*1.32+.06,l)
  a1=np.clip((1-r)*W*K*.3,0,1); ny=1.13; nd=np.minimum((y-(ny-.055)),(ny+.055-y)); an=np.clip((.075-np.abs(x-.5)-.9*np.abs(y-ny-.01)*.6+.02*np.sign(y-ny))*W*K*.6,0,1)*(nd>0); l=np.where(a1>.5,l,.72-.9*(y-ny)); gris(l,np.maximum(a1,an),f,(W,H),88)
globito('globito.webp')
def cinta(f,W=600,H=92):   # cinta métrica de costura: amarilla, con sus rayitas, números y puntas de metal
  from PIL import ImageFont
  K=2; im=Image.new('RGB',(W*K,H*K),'#ffe27a'); g=ImageDraw.Draw(im); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',25*K); m=26; n=10; u=(W-2*m)/n
  for i in range(n*10+1):
    x=(m+i*u/10)*K; l=(30 if i%10==0 else 22 if i%5==0 else 13)*K; g.rectangle([x-(1.6 if i%10==0 else 1)*K,5*K,x+(1.6 if i%10==0 else 1)*K,l],fill='#4a3310')
  for i in range(1,n): t=str(i*10); w=g.textlength(t,font=F); g.text(((m+i*u)*K-w/2,42*K),t,font=F,fill='#4a3310')
  A=np.asarray(im,np.float32)/255; y,x=np.mgrid[0:H*K,0:W*K].astype(np.float32)/K; T=.93+.09*np.asarray(Image.fromarray((np.clip(trama(W*K,6.,4),0,1.2)/1.2*255).astype(np.uint8)).crop((0,0,W*K,H*K)),np.float32)/255*1.2; l=T*(1.04-.16*(y/H))*(1-.25*np.exp(-np.minimum(y,H-y)/2.2))
  A=A*l[...,None]; me=(x<15)|(x>W-15); d=np.minimum(x,W-x); lm=.62+.45*np.exp(-((d-7)/4)**2)-.25*(y/H); A=np.where(me[...,None],hexa('#cdd3da')*lm[...,None],A); A*=(1-.35*np.exp(-((d-15.5)/1.2)**2))[...,None]
  a=np.clip(caja(x,y,1,1,W-1,H-1,(9,9))*1.5,0,1); guarda(A,a,f,(W,H),88)
def carrete(f,fh,W=300,H=76):   # carrete de hilo acostado: el hilo lo cubre de izquierda a derecha según cuánto queda
  K=2; y,x=np.mgrid[0:H*K,0:W*K].astype(np.float32)/K; cy=H/2; v=(y-cy)/(H/2); mad=hexa('#d9a566'); ve=.94+.10*ruido(max(W,H)*K,40,8)[:H*K,:W*K]; A=np.zeros((H*K,W*K,3)); al=np.zeros((H*K,W*K))
  def cil(x0,x1,R,c,e):
    nonlocal A,al; m=(x>=x0)&(x<=x1)&(np.abs(y-cy)<=R); q=(y-cy)/R; l=(.52+.60*np.sqrt(np.clip(1-(q+.35)**2,0,1)))*ve*(1-.35*np.exp(-np.minimum(x-x0,x1-x)/1.6)); A=np.where(m[...,None],c*l[...,None]*e,A); al=np.where(m,1,al)
  cil(24,W-24,H*.27,mad*.86,1.0); cil(4,26,H*.47,mad,1.05); cil(W-26,W-4,H*.47,mad,1.05); cil(0,5,H*.40,mad*.9,1); cil(W-5,W,H*.40,mad*.9,1); guarda(A,al,f,(W,H),90)
  R=H*.38; q=(y-cy)/R; m=(np.abs(q)<1)&(x>=26)&(x<=W-26); w=6.2; k=((x+(y-cy)*.10)/w)%1; h=np.sqrt(np.clip(1-(k*2-1)**2,0,1)); l=(.50+.62*np.sqrt(np.clip(1-(q+.35)**2,0,1)))*(.60+.44*h)*(.95+.06*np.sin((y-cy)*.9+np.floor((x+(y-cy)*.10)/w)*2)); gris(l,np.where(m,1,0)*np.clip((1-np.abs(q))*R*1.4,0,1),fh,(W,H),90)
cinta('cinta.webp'); carrete('carrete.webp','carrete_h.webp')

def corta(A,B,q=.30):   # el hilo entra por la orilla de adentro de cada hoyito, sin taparlo
  d=np.hypot(B[0]-A[0],B[1]-A[1]); u=((B[0]-A[0])/d,(B[1]-A[1])/d); a=A[2]*q; b=B[2]*q; return (A[0]+u[0]*a,A[1]+u[1]*a,B[0]-u[0]*b,B[1]-u[1]*b)
def dorado_h(f,fh,HO,SE,out=260,rh=.125,gr=.092):   # como el dorado, pero con los hoyitos (HO) y las puntadas (SE: de qué hoyito a cuál) que se le pidan
  N=out*2; M=1.03; y,x=np.mgrid[0:N,0:N].astype(np.float32); X=((x+.5)/N*2-1)*M; Y=((y+.5)/N*2-1)*M; r=np.hypot(X,Y)
  def alt(X,Y):
    r=np.hypot(X,Y); h=np.where(r>.70,.17*np.sqrt(np.clip(1-((r-.85)/.155)**2,0,1)),0)+np.where(r<=.70,.03*np.clip(1-(r/.70)**2,0,1),0)
    for hx,hy,rh in HO:
      if 1: q=np.hypot(X-hx,Y-hy); h=h+.035*np.exp(-((q-(rh+.023))/.03)**2)
    return h
  h=alt(X,Y); gy,gx=np.gradient(h,2*M/N); n=norm(np.dstack([-gx,-gy,np.ones_like(h)*.75])); ref=2*n[...,2:3]*n-np.array([0,0,1]); t=ref@norm(np.array([-.35,-.9,.25])); k=.5+.5*t; v=.5+.5*np.sin(ref[...,0]*3.2+ref[...,1]*4.6+.6)
  s=.2+.8*np.clip(k*.75+v*.35,0,1); s*=(.97+.06*ruido(N,160,5))*(1-.42*np.exp(-((r-.705)/.03)**2)); H=np.zeros_like(s); HA=np.zeros_like(s)
  for hx,hy,rh in HO:
    if 1: q=np.hypot(X-hx,Y-hy); s=np.where(q<rh,.02+.07*np.clip((Y-hy)/rh,0,1),s)
  for n3,(x0,y0,x1,y1) in enumerate([corta(HO[u],HO[v]) for u,v in SE]):   # todo parejo arriba y abajo: la sombra cae siempre hacia abajo, las vueltitas van en espejo y donde se juntan no gana ninguno
    L2=np.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L2,(y1-y0)/L2; al=(X-x0)*ux+(Y-y0)*uy; pe=-(X-x0)*uy+(Y-y0)*ux; es=-1 if y0>.01 else 1
    a2=al-.026*uy; p2=pe-.026*ux; so=np.exp(-(p2/(gr+.012))**2)*np.clip(1-np.maximum(-a2,a2-L2)/.05,0,1); s=np.where(s>.12,s*(1-.40*so),s); ex=np.maximum(np.maximum(-al,al-L2),0); q=np.hypot(pe,ex)/gr; m=q<1
    nv=.57+.48*np.sqrt(np.clip(1-q*q,0,1))+.11*np.sin(al*62+es*pe*26)+.05*(pe/gr)*ux; ult=n3==len(SE)-1
    if ult: H=np.where((q>=1)&(q<1.28),H*(.72+.28*np.clip((q-1)/.28,0,1)),H)
    H=np.where(m,nv if ult else np.maximum(H,nv),H); HA=np.maximum(HA,np.clip((1-q)*8,0,1))
  gris(s*1.5,np.clip((1-r)*N/2/M/1.5,0,1),f,out,92); gris(H,HA,fh,out,92)

dorado_h('boton_f.webp','cruz_f.webp',[(-.47,0.,.092),(.47,0.,.092),(.03,-.35,.092),(.03,.35,.092)],[(2,0),(3,0),(1,0)],gr=.082)   # el de regresar: la flecha del dibujo de Roger; hoyitos chicos (solo asoman) para que lo que se lea sea la flecha
def alfiler(f,W=60,H=168):   # alfiler de costura: cabecita redonda de vidrio y su aguja de metal
  K=4; y,x=np.mgrid[0:H*K,0:W*K].astype(np.float32)/K; cx=W/2; cy=27.; R=22.; A=np.zeros((H*K,W*K,3)); al=np.zeros((H*K,W*K))
  y0,y1=cy+R-3,H-3; t=np.clip((y-y0)/(y1-y0),0,1); an=np.where(t<.80,4.1,4.1*(1-((t-.80)/.20)**1.4)+.25); q=(x-cx)/an; m=(np.abs(q)<1)&(y>=y0)&(y<=y1); bo=(np.abs(x-cx)<an+2.0)&(y>=y0)&(y<=y1+2)
  A=np.where(bo[...,None],hexa('#2b3038'),A); al=np.where(bo,np.clip((an+2.0-np.abs(x-cx))*2,0,1),al); l=.42+.75*np.exp(-((q+.38)/.26)**2)+.22*np.exp(-((q-.62)/.2)**2); A=np.where(m[...,None],hexa('#c9d2dc')*l[...,None]+np.clip(l-1,0,1)[...,None],A)
  so=np.exp(-np.clip(y-(cy+R-2),0,99)/7)*(m); A*=(1-.55*so)[...,None]
  c=caja(x,y,cx-7,cy+R-5,cx+7,cy+R+6,(2,2)); mc=c>0; lc=.45+.75*np.exp(-(((x-cx)+2.6)/2.4)**2); A=np.where(mc[...,None],hexa('#e2b13a')*lc[...,None],A); al=np.maximum(al,np.clip(c*2,0,1))
  X=(x-cx)/R; Y=(y-cy)/R; r=np.hypot(X,Y); z=np.sqrt(np.clip(1-r*r,0,1)); n=np.dstack([X,Y,z]); dif=np.clip(n@L,0,1); rojo=hexa('#ea2a3c'); l=.42+.70*dif; B=rojo*l[...,None]; B=B+(np.array([1,.55,.45])-B)*(.42*np.clip(Y*.9+X*.35,0,1)**2*(r<.93))[...,None]   # la luz que atraviesa el vidrio, abajo
  B=B*(1-.40*np.clip((r-.80)/.20,0,1)**1.5)[...,None]; e1=np.exp(-(((X+.34)/.21)**2+((Y+.42)/.15)**2)**1.6); e2=np.exp(-(((X-.40)/.10)**2+((Y-.44)/.08)**2)); B=B+(1-B)*(np.clip(e1*.95+e2*.45,0,1))[...,None]
  ma=np.clip((1-r)*R*2,0,1); A=A*(1-ma[...,None])+B*ma[...,None]; al=np.maximum(al,ma); guarda(A,al,f,(W,H),93)
alfiler('alfiler.webp')
