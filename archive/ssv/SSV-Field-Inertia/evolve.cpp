// 2D complex field. The gauge phase exp(-i k.x) is removed during evolution.
// Field-only rest, impulse, and 90-degree momentum-steering trials.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
struct Z{
 double x,y;
 Z operator+(Z b)const{return {x+b.x,y+b.y};}
 Z operator-(Z b)const{return {x-b.x,y-b.y};}
 Z operator*(double a)const{return {x*a,y*a};}
 Z rot()const{return {-y,x};}
 double dot(Z b)const{return x*b.x+y*b.y;}
 double sq()const{return dot(*this);}
};
struct State{Z f,g;
 State operator+(State b)const{return {f+b.f,g+b.g};}
 State operator*(double a)const{return {f*a,g*a};}
};
int n,m,steps;
double h,lam,dk,bind,stretch,turn;
const double w=.79;
double ramp(double a){
 double z=clamp(a,0.,1.);
 return z*z*z*(10+z*(-15+6*z));
}
Z kick(double t){
 double k=dk*ramp(t/16),th=M_PI*.5*ramp((t-32)/turn);
 return {k*cos(th),k*sin(th)};
}
using Grid=vector<State>;
void edges(Grid &a){
 for(int j=3;j<n+3;j++)for(int i=0;i<3;i++){
  a[m*j+i]=a[m*j+i+n];a[m*j+n+3+i]=a[m*j+3+i];
 }
 for(int j=0;j<3;j++)for(int i=0;i<m;i++){
  a[m*j+i]=a[m*(j+n)+i];a[m*(j+n+3)+i]=a[m*(j+3)+i];
 }
}
inline Z dx(const State *p,int d){
 return ((p[d].f-p[-d].f)*45.-(p[2*d].f-p[-2*d].f)*9.+(p[3*d].f-p[-3*d].f))*(1/(60*h));
}
inline Z lap(const State *p,int d){
 return ((p[d].f+p[-d].f)*270.-(p[2*d].f+p[-2*d].f)*27.+(p[3*d].f+p[-3*d].f)*2.-p->f*490.)*(1/(180*h*h));
}
void stage(Grid &a,Grid &b,Grid &base,Grid &sum,double t,double dt,int j){
 edges(a);Z k=kick(t);
 double K=1+k.sq(),weight=(j==1||j==2)?2:1;
 for(int y=3;y<3+n;y++)for(int x=3;x<3+n;x++){
  int i=x+y*m;
  const State *p=&a[i];
  Z f=p->f,g=p->g;
  double s=f.sq();
  Z l=lap(p,1)+lap(p,m)-(dx(p,1)*k.x+dx(p,m)*k.y).rot()*2.;
  Z r=l-f*(K+bind*s*(1.5*s-2)+lam*g.sq());
  State der={g,r-f*(lam*f.dot(r)/(1+lam*s))};
  sum[i]=j==0?der:sum[i]+der*weight;
  b[i]=base[i]+(j==3?sum[i]*(dt/6):der*(j<2?dt/2:dt));
 }
}
void record(Grid &a,double t){
 edges(a);
 double Q=0,E=0,Px=0,Py=0,X=0,Y=0,Vx=0,Vy=0,R2=0,inner=0,peak=0,Ex=0,Ey=0;
 Z k=kick(t);
 for(int j=3;j<3+n;j++)for(int i=3;i<3+n;i++){
   double x=(i-3-n/2)*h,y=(j-3-n/2)*h;
   State *p=&a[i+j*m];
   Z f=p->f,g=p->g,pi=g+f*(lam*f.dot(g));
   Z u=dx(p,1),v=dx(p,m),fx=u-f.rot()*k.x,fy=v-f.rot()*k.y;
   double s=f.sq(),q=f.rot().dot(g);
   double grad=-f.dot(lap(p,1)+lap(p,m))+k.sq()*s-2*f.rot().dot(u*k.x+v*k.y);
   double e=.5*(g.dot(pi)+grad+s+bind*s*s*(.5*s-1));
   Q+=q; E+=e; X+=q*x;Y+=q*y;Px-=pi.dot(fx);Py-=pi.dot(fy);
   Vx-=f.rot().dot(fx);Vy-=f.rot().dot(fy);Ex+=e*x;Ey+=e*y;
   R2+=q*(x*x+y*y); if(x*x+y*y<100)inner+=q;
   peak=max(peak,s);
 }
 double d=h*h;
 printf("%.8f,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g,%.13g\n",t,k.x,k.y,E*d,Q*d,Px*d,Py*d,X/Q,Y/Q,Vx/Q,Vy/Q,inner/Q,sqrt(peak),Ex/E,Ey/E,sqrt(abs(R2/Q-(X*X+Y*Y)/(Q*Q))));
}
int main(int argc,char **argv){
 if(argc!=8)return 1;
 turn=atof(argv[7]);
 n=atoi(argv[1]);m=n+6;h=96./n; steps=atoi(argv[2]);lam=atof(argv[3]);dk=atof(argv[4]);bind=atof(argv[5]);stretch=atof(argv[6]);
 Grid a(m*m),b(m*m),c(m*m),sum(m*m);
 char filename[80];sprintf(filename,"start%d.bin",n);
 FILE *fp=fopen(filename,"rb");if(!fp)return 2;
 for(int j=3;j<n+3;j++)for(int i=3;i<n+3;i++){
  double f;if(fread(&f,sizeof(double),1,fp)!=1)return 3;
  double x=(i-3-n/2)*h,y=(j-3-n/2)*h;
  f*=1+stretch*(x*x-y*y)/(4+x*x+y*y);
  a[i+j*m]={{f,0},{0,w*f}};
 }
 fclose(fp);
 puts("t,kx,ky,E,Q,Px,Py,X,Y,Vx,Vy,inner,peak,Ex,Ey,rms");
 double dt=1./steps;
 for(int i=0;i<=72*steps;i++){
  double t=i*dt;
  if(steps==20 || i%(steps/2)==0)record(a,t);
  if(i==72*steps)break;
  stage(a,b,a,sum,t,dt,0);stage(b,c,a,sum,t+dt*.5,dt,1);
  stage(c,b,a,sum,t+dt*.5,dt,2);stage(b,a,a,sum,t+dt,dt,3);
 }
}
