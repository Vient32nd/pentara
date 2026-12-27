// gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC k.c -o k.so -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define CL(x,a,b) ((x)<(a)?(a):(x)>(b)?(b):(x))
// bộ lọc Kuwahara dị hướng: gom màu theo hướng nét, giữ mép sắc -> cảm giác vẽ tay
void akf(const float*I,const float*T,float*O,const float*RM,int W,int H,float q){ // I: HxWx3 [0..1], T: tensor đã làm mượt HxWx3 (E,F,G), RM: bán kính từng điểm
#pragma omp parallel for schedule(dynamic,8)
for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float R=RM[i];if(R<1.01f){O[i*3]=I[i*3];O[i*3+1]=I[i*3+1];O[i*3+2]=I[i*3+2];continue;}
 float E=T[i*3],F=T[i*3+1],G=T[i*3+2];float d=sqrtf((E-G)*(E-G)+4*F*F),l1=.5f*(E+G+d),l2=.5f*(E+G-d);float vx=l1-E,vy=-F;float n=sqrtf(vx*vx+vy*vy);if(n<1e-9f){vx=0;vy=1;}else{vx/=n;vy/=n;}
 float A=(l1+l2>1e-9f)?(l1-l2)/(l1+l2):0;float a=R*CL((1.f+A),.1f,2.f),b=R*CL(1.f/(1.f+A),.1f,2.f);float cs=vx,sn=vy; // trục dài theo hướng nét
 int mx=(int)(sqrtf(a*a*cs*cs+b*b*sn*sn)+.5f),my=(int)(sqrtf(a*a*sn*sn+b*b*cs*cs)+.5f);
 float m[8][4],s[8][3];memset(m,0,sizeof m);memset(s,0,sizeof s);float zeta=2.f/R,eta=(zeta+cosf(M_PI/8))/(sinf(M_PI/8)*sinf(M_PI/8));zeta=2.f/R;
 {const float*c=I+i*3;for(int k=0;k<8;k++){m[k][3]=.125f;for(int j=0;j<3;j++){m[k][j]=c[j]*.125f;s[k][j]=c[j]*c[j]*.125f;}}}
 for(int dy=-my;dy<=my;dy++)for(int dx=-mx;dx<=mx;dx++){if(!dx&&!dy)continue;float u=(cs*dx+sn*dy)/a,v=(-sn*dx+cs*dy)/b;float r2=u*u+v*v;if(r2>1.f)continue;int X=CL(x+dx,0,W-1),Y=CL(y+dy,0,H-1);const float*c=I+(Y*W+X)*3;
  float w[8],sum=0,z,vxx=zeta-eta*u*u,vyy=zeta-eta*v*v;z=fmaxf(0,v+vxx);sum+=w[0]=z*z;z=fmaxf(0,-u+vyy);sum+=w[2]=z*z;z=fmaxf(0,-v+vxx);sum+=w[4]=z*z;z=fmaxf(0,u+vyy);sum+=w[6]=z*z;
  float p=.70710678f*(u-v),t=.70710678f*(u+v);vxx=zeta-eta*p*p;vyy=zeta-eta*t*t;z=fmaxf(0,t+vxx);sum+=w[1]=z*z;z=fmaxf(0,-p+vyy);sum+=w[3]=z*z;z=fmaxf(0,-t+vxx);sum+=w[5]=z*z;z=fmaxf(0,p+vyy);sum+=w[7]=z*z;
  float g=expf(-3.125f*r2)/(sum+1e-9f);for(int k=0;k<8;k++){float W_=w[k]*g;if(W_<=0)continue;m[k][3]+=W_;for(int j=0;j<3;j++){float e=c[j]*W_;m[k][j]+=e;s[k][j]+=e*c[j];}}}
 float o[4]={0,0,0,0};for(int k=0;k<8;k++){float iw=1.f/m[k][3],sg=0,q_[3];for(int j=0;j<3;j++){q_[j]=m[k][j]*iw;sg+=fabsf(s[k][j]*iw-q_[j]*q_[j]);}float w=1.f/(1.f+powf(255.f*255.f*.0045f*sg,.5f*q));o[3]+=w;for(int j=0;j<3;j++)o[j]+=q_[j]*w;}
 for(int j=0;j<3;j++)O[i*3+j]=o[j]/o[3];}
}
// vệt sáng toả từ một điểm (mờ hướng tâm) trên ảnh thu nhỏ
void rays(const float*I,float*O,int W,int H,float cx,float cy,float L,int N,float dc){
#pragma omp parallel for
for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s[3]={0,0,0},w=1,sw=0;for(int k=0;k<N;k++){float t=(float)k/N*L;float X=CL(x+(cx-x)*t,0,W-1.001f),Y=CL(y+(cy-y)*t,0,H-1.001f);int a=X,b=Y;float fx=X-a,fy=Y-b;int a1=a+1<W?a+1:a,b1=b+1<H?b+1:b;for(int c=0;c<3;c++){float v=(I[(b*W+a)*3+c]*(1-fx)+I[(b*W+a1)*3+c]*fx)*(1-fy)+(I[(b1*W+a)*3+c]*(1-fx)+I[(b1*W+a1)*3+c]*fx)*fy;s[c]+=v*w;}sw+=w;w*=dc;}for(int c=0;c<3;c++)O[(y*W+x)*3+c]=s[c]/sw;}
}
