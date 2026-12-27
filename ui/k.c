// lõi C cho bộ vẽ biểu tượng: khoảng cách tới đường gấp khúc, lọc Kuwahara, chất lưu 2D
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float F;
// với mỗi điểm ảnh: u (0..1 dọc đường), v (khoảng cách có dấu), theo bề rộng w(u)
void polydist(const F*P,int n,int W,int H,F*U,F*VV){F L=0;F*c=malloc(sizeof(F)*n);c[0]=0;for(int i=1;i<n;i++){L+=hypotf(P[2*i]-P[2*i-2],P[2*i+1]-P[2*i-1]);c[i]=L;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F b=1e12f,u=0,s=1;for(int i=0;i<n-1;i++){F ax=P[2*i],ay=P[2*i+1],bx=P[2*i+2]-ax,by=P[2*i+3]-ay,px=x+.5f-ax,py=y+.5f-ay;F l=bx*bx+by*by+1e-9f,t=(px*bx+py*by)/l;t=t<0?0:t>1?1:t;F dx=px-bx*t,dy=py-by*t,d=dx*dx+dy*dy;if(d<b){b=d;u=(c[i]+sqrtf(l)*t)/L;s=(bx*py-by*px)>=0?1:-1;}}U[y*W+x]=u;VV[y*W+x]=s*sqrtf(b);}free(c);}
// Kuwahara 8 múi theo hướng kết cấu (nét cọ)
void kuwa(const F*I,int W,int H,int R,F*O,F q){int N=8;
#define AT(x,y,k) I[((y)<0?0:(y)>=H?H-1:(y))*W*3+((x)<0?0:(x)>=W?W-1:(x))*3+(k)]
 F*sx=calloc(W*H*3,sizeof(F)),*t=calloc(W*H*3,sizeof(F));
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F E=0,Ff=0,G=0;for(int k=0;k<3;k++){F gx=AT(x+1,y-1,k)+2*AT(x+1,y,k)+AT(x+1,y+1,k)-AT(x-1,y-1,k)-2*AT(x-1,y,k)-AT(x-1,y+1,k),gy=AT(x-1,y+1,k)+2*AT(x,y+1,k)+AT(x+1,y+1,k)-AT(x-1,y-1,k)-2*AT(x,y-1,k)-AT(x+1,y-1,k);E+=gx*gx;Ff+=gx*gy;G+=gy*gy;}F*s=sx+(y*W+x)*3;s[0]=E;s[1]=Ff;s[2]=G;}
 int r=5;F g[11],gs=0;for(int i=-r;i<=r;i++){g[i+r]=expf(-i*i/9.f);gs+=g[i+r];}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int k=0;k<3;k++){F a=0;for(int i=-r;i<=r;i++){int X=x+i;X=X<0?0:X>=W?W-1:X;a+=g[i+r]*sx[(y*W+X)*3+k];}t[(y*W+x)*3+k]=a/gs;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int k=0;k<3;k++){F a=0;for(int i=-r;i<=r;i++){int Y=y+i;Y=Y<0?0:Y>=H?H-1:Y;a+=g[i+r]*t[(Y*W+x)*3+k];}sx[(y*W+x)*3+k]=a/gs;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F*s=sx+(y*W+x)*3;F E=s[0],f=s[1],G=s[2],D=sqrtf((E-G)*(E-G)+4*f*f),l1=.5f*(E+G+D),l2=.5f*(E+G-D);F vx=l1-E,vy=-f;F th=(fabsf(vx)+fabsf(vy)>1e-12f)?atan2f(vy,vx):0;F A=(l1+l2>1e-9f)?(l1-l2)/(l1+l2):0;
  F a=R*(1+A)*1.0f,b=R/(1+A);if(a>R*2)a=R*2;F cs=cosf(th),sn=sinf(th);F m[8][4];memset(m,0,sizeof m);F sd[8][3];memset(sd,0,sizeof sd);int RR=(int)ceilf(a);
  for(int j=-RR;j<=RR;j++)for(int i=-RR;i<=RR;i++){F u=(i*cs+j*sn)/a,v=(-i*sn+j*cs)/b,d=u*u+v*v;if(d>1)continue;F an=atan2f(v,u)/(6.2831853f)*N;if(an<0)an+=N;F w0=expf(-d*2.2f);int k0=(int)an;F fr=an-k0;int kk[2]={k0%N,(k0+1)%N};F ww[2]={1-fr,fr};if(i==0&&j==0){for(int k=0;k<N;k++){for(int c=0;c<3;c++){F q0=AT(x,y,c);m[k][c]+=q0;sd[k][c]+=q0*q0;}m[k][3]+=1;}continue;}
   for(int z=0;z<2;z++){F w=w0*ww[z];int k=kk[z];for(int c=0;c<3;c++){F q0=AT(x+i,y+j,c);m[k][c]+=q0*w;sd[k][c]+=q0*q0*w;}m[k][3]+=w;}}
  F o[3]={0,0,0},ow=0;for(int k=0;k<N;k++){F s2=0;for(int c=0;c<3;c++){F mm=m[k][c]/m[k][3];m[k][c]=mm;s2+=fabsf(sd[k][c]/m[k][3]-mm*mm);}F w=1/(1+powf(255.f*sqrtf(s2)*.35f,q));for(int c=0;c<3;c++)o[c]+=m[k][c]*w;ow+=w;}for(int c=0;c<3;c++)O[(y*W+x)*3+c]=o[c]/ow;}
 free(sx);free(t);}
