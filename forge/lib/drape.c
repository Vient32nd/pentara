// thả vải thật (XPBD) lên người: giữ dáng tổng thể theo thiết kế, nếp gấp tự sinh do vải rộng hơn khung
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef float F;
static inline void con(F*p,const F*w,int a,int b,F r,F k,int mode){ // mode 0: hai chiều, 1: chỉ chống nén
  F dx=p[3*b]-p[3*a],dy=p[3*b+1]-p[3*a+1],dz=p[3*b+2]-p[3*a+2],l=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f,ws=w[a]+w[b];if(ws<=0||(mode==1&&l>=r))return;
  F c=(l-r)/l*k/ws;p[3*a]+=dx*c*w[a];p[3*a+1]+=dy*c*w[a];p[3*a+2]+=dz*c*w[a];p[3*b]-=dx*c*w[b];p[3*b+1]-=dy*c*w[b];p[3*b+2]-=dz*c*w[b];}
void drape(int nu,int nv,int wrap,F*p,const F*T,const F*ru,const F*rv,const F*w,const F*keep,int steps,int it,const F*g,F bend,F damp,
           int ny,int na,const F*R,const F*zc,F y0,F dy,F coff,int nc,const F*cap,F floor_,int win,F selfd){
  int n=nu*nv;F*q=malloc(sizeof(F)*3*n),*v=calloc(3*n,sizeof(F)),*av=malloc(sizeof(F)*3*(nu*3+4));
  // chiều dài gốc: ru[j*nu+i] giữa i và i+1; rv[j*nu+i] giữa j và j+1
  const F dt=1.f/240.f;
  for(int s=0;s<steps;s++){
    memcpy(q,p,sizeof(F)*3*n);
    for(int i=0;i<n;i++)if(w[i]>0)for(int c=0;c<3;c++){v[3*i+c]=(v[3*i+c]+g[c]*dt)*damp;p[3*i+c]+=v[3*i+c]*dt;}
    for(int k=0;k<it;k++){
      for(int j=0;j<nv;j++)for(int o=0;o<2;o++)for(int i=o;i<nu-(wrap?0:1);i+=2)con(p,w,j*nu+i,j*nu+(i+1)%nu,ru[j*nu+i],1.f,0);
      for(int j=0;j<nv-1;j++)for(int i=0;i<nu;i++)con(p,w,j*nu+i,(j+1)*nu+i,rv[j*nu+i],1.f,0);
      for(int j=0;j<nv-1;j++)for(int i=0;i<nu-(wrap?0:1);i++){int a=j*nu+i,b=(j+1)*nu+(i+1)%nu,c=j*nu+(i+1)%nu,d=(j+1)*nu+i;F r=sqrtf(ru[a]*ru[a]+rv[a]*rv[a]);con(p,w,a,b,r,.22f,0);con(p,w,c,d,r,.22f,0);}
      for(int j=0;j<nv;j++)for(int i=0;i<nu-(wrap?0:2);i++){int a=j*nu+i,b=j*nu+(i+1)%nu,c=j*nu+(i+2)%nu;con(p,w,a,c,(ru[a]+ru[b])*.96f,bend,1);}
      for(int j=0;j<nv;j++)for(int i=0;i<nu-(wrap?0:4);i++){int a=j*nu+i,c=j*nu+(i+4)%nu;F r=0;for(int z=0;z<4;z++)r+=ru[j*nu+(i+z)%nu];con(p,w,a,c,r*.62f,bend*.9f,1);}
      for(int j=0;j<nv-2;j++)for(int i=0;i<nu;i++){int a=j*nu+i;con(p,w,a,a+2*nu,(rv[a]+rv[a+nu])*.985f,bend*1.3f,1);}
    }
    // kéo dáng tổng thể (trung bình trượt theo chiều ngang) về bản thiết kế, không đụng tới nếp gấp
    for(int j=1;j<nv;j++){
      for(int i=0;i<nu;i++){F a[3]={0,0,0};int m=0;for(int d=-win;d<=win;d++){int z=i+d;if(wrap)z=(z+nu)%nu;else if(z<0||z>=nu)continue;for(int c=0;c<3;c++)a[c]+=T[3*(j*nu+z)+c]-p[3*(j*nu+z)+c];m++;}for(int c=0;c<3;c++)av[3*i+c]=a[c]/m;}
      for(int i=0;i<nu;i++){int a=j*nu+i;if(w[a]>0)for(int c=0;c<3;c++)p[3*a+c]+=av[3*i+c]*keep[a];}
    }
    // va chạm thân (bảng bán kính theo độ cao và góc) và các khối nang (chân, tay)
    for(int a=0;a<n;a++){if(w[a]<=0)continue;F*x=p+3*a;
      if(ny>1){F fy=(x[1]-y0)/dy;if(fy>-6&&fy<ny-1){if(fy<0)fy=0;int iy=(int)fy;F ty=fy-iy;if(iy>ny-2){iy=ny-2;ty=1;}F z0=zc[iy]*(1-ty)+zc[iy+1]*ty,dx=x[0],dz=x[2]-z0,r=sqrtf(dx*dx+dz*dz)+1e-9f,an=atan2f(dx,dz)*57.29578f;if(an<0)an+=360;an=an/360.f*na;int ia=(int)an;F ta=an-ia;ia%=na;int ib=(ia+1)%na;F rr=(R[iy*na+ia]*(1-ta)+R[iy*na+ib]*ta)*(1-ty)+(R[(iy+1)*na+ia]*(1-ta)+R[(iy+1)*na+ib]*ta)*ty+coff;if(r<rr){F k=rr/r;x[0]=dx*k;x[2]=z0+dz*k;}}}
      for(int c=0;c<nc;c++){const F*C=cap+8*c;F ax=C[3]-C[0],ay=C[4]-C[1],az=C[5]-C[2],l2=ax*ax+ay*ay+az*az+1e-9f,t=((x[0]-C[0])*ax+(x[1]-C[1])*ay+(x[2]-C[2])*az)/l2;t=t<0?0:t>1?1:t;F cx=C[0]+ax*t,cy=C[1]+ay*t,cz=C[2]+az*t,r=C[6]*(1-t)+C[7]*t+coff,ex=x[0]-cx,ey=x[1]-cy,ez=x[2]-cz,l=sqrtf(ex*ex+ey*ey+ez*ez)+1e-9f;if(l<r){F k=r/l;x[0]=cx+ex*k;x[1]=cy+ey*k;x[2]=cz+ez*k;}}
      if(x[1]<floor_)x[1]=floor_;}
    // các nếp gấp không xuyên nhau: đẩy các cột gần nhau ra khoảng cách tối thiểu
    if(selfd>0&&(s&3)==0)for(int j=1;j<nv;j++)for(int i=0;i<nu;i++)for(int d=3;d<14&&(wrap?d<nu/2:i+d<nu);d++){int a=j*nu+i,b=j*nu+(i+d)%nu;con(p,w,a,b,selfd,.5f,1);}
    for(int i=0;i<3*n;i++){v[i]=(p[i]-q[i])/dt;F m=3.f;if(v[i]>m)v[i]=m;if(v[i]<-m)v[i]=-m;}
  }
  free(q);free(v);free(av);}
