// Pinta las bolitas (huesos) desde varias vistas y compara con el mapa de partes por color.
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define MAXE 64
#define MAXL 16
double render_loss(int ne,const double*C,const double*A,const int*li,int nl,
  int nv,const int*npx,const double*P0,const double*D,const int*R,
  double k,double tau,int*pred,double*perview){
  double tot=0; long off=0;
  for(int v=0;v<nv;v++){
    const double*d=D+3*v; double u[MAXE][3],uu[MAXE];
    for(int i=0;i<ne;i++){const double*a=A+9*i;
      for(int r=0;r<3;r++) u[i][r]=a[3*r]*d[0]+a[3*r+1]*d[1]+a[3*r+2]*d[2];
      uu[i]=u[i][0]*u[i][0]+u[i][1]*u[i][1]+u[i][2]*u[i][2];}
    double ifg=0,sfg=0,sfr=0,in[MAXL]={0},sp[MAXL]={0},sm[MAXL]={0};
    #pragma omp parallel for reduction(+:ifg,sfg,sfr,in[:MAXL],sp[:MAXL],sm[:MAXL]) schedule(static)
    for(int p=0;p<npx[v];p++){
      const double*q=P0+3*(off+p); int rr=R[off+p]; if(rr==-3){ if(pred) pred[off+p]=-3; continue; }
      double occ[MAXE],tt[MAXE],tmin=1e9,prodm=1;
      for(int i=0;i<ne;i++){const double*a=A+9*i,*c=C+3*i; double w0=q[0]-c[0],w1=q[1]-c[1],w2=q[2]-c[2];
        double o0=a[0]*w0+a[1]*w1+a[2]*w2,o1=a[3]*w0+a[4]*w1+a[5]*w2,o2=a[6]*w0+a[7]*w1+a[8]*w2;
        double ou=o0*u[i][0]+o1*u[i][1]+o2*u[i][2]; double d2=o0*o0+o1*o1+o2*o2-ou*ou/uu[i];
        double z=-k*(1-d2); if(z>50)z=50; if(z<-50)z=-50; occ[i]=1/(1+exp(z));
        double s=1-d2; tt[i]=-ou/uu[i]-(s>0?sqrt(s/uu[i]):0)+(s<0?5*(-s):0);
        if(tt[i]<tmin)tmin=tt[i]; prodm*=1-occ[i];}
      double fg=1-prodm,soft[MAXL]={0},ws=1e-9;
      for(int i=0;i<ne;i++){double w=occ[i]*exp(-(tt[i]-tmin)/tau); soft[li[i]]+=w; ws+=w;}
      int fr=(rr!=-1); ifg+=fg*fr; sfg+=fg; sfr+=fr; int best=0;
      for(int l=0;l<nl;l++){double pl=soft[l]/ws*fg; if(soft[l]>soft[best])best=l; int m=(rr==l); in[l]+=pl*m; sp[l]+=pl; sm[l]+=m;}
      if(pred) pred[off+p]=fg<.5?-1:best;
    }
    double lv=.6*(1-ifg/(sfg+sfr-ifg+1e-9)); int nn=0; double ls=0;
    for(int l=0;l<nl;l++){ if(sm[l]<3) continue; nn++; ls+=1-in[l]/(sp[l]+sm[l]-in[l]+1e-9);}
    lv+=.4*ls/(nn?nn:1); if(perview)perview[v]=lv; tot+=lv; off+=npx[v];
  }
  return tot/nv;
}
