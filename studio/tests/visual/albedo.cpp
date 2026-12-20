// Nearest visible, unlit, bilinear base-color samples. Each (x,y) pixel
// center uses the same orthographic coordinates as visibility.py.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>
struct Point { double x,y,z; };
extern "C" void paint(int w,int h,int n,const float* v,int nt,const int* tri,
  const float* uv,const int* materials,const int* dims,const uint8_t* atlas,
  const double* m,uint8_t* output) {
  std::vector<Point> q(n);
  std::vector<double> depth(w*h,-1.e32);
  auto dot=[&](int i,int j){return m[j]*v[3*i]+m[j+1]*v[3*i+1]+m[j+2]*v[3*i+2]+m[j+3];};
  for(int i=0;i<n;i++)q[i]={dot(i,0)-.5,dot(i,4)-.5,dot(i,8)};
  for(int t=0;t<nt;t++){
    int ia=tri[3*t],ib=tri[3*t+1],ic=tri[3*t+2];
    const auto& a=q[ia]; const auto& b=q[ib];const auto& c=q[ic];
    double x1=b.x-a.x,y1=b.y-a.y,x2=c.x-a.x,y2=c.y-a.y;
    double area=x1*y2-y1*x2;
    if(std::abs(area)<1e-8) continue;
    int bottom=std::max(0,(int)std::ceil(std::min({a.y,b.y,c.y})));
    int top=std::min(h-1,(int)std::floor(std::max({a.y,b.y,c.y})));
    int left=std::max(0,(int)std::ceil(std::min({a.x,b.x,c.x})));
    int right=std::min(w-1,(int)std::floor(std::max({a.x,b.x,c.x})));
    if(left>right||bottom>top)continue;
    x1/=area;y1/=area;x2/=area;y2/=area;
    const auto* spec=dims+3*materials[t];
    const int tw=spec[1], th=spec[2];
    const auto* pixels=atlas+spec[0];
    for(int y=bottom;y<=top;y++){
      double u=(left-a.x)*y2-(y-a.y)*x2,s=(y-a.y)*x1-(left-a.x)*y1;
      for(int x=left;x<=right;x++,u+=y2,s-=y1){
        if(u<-1e-8||s<-1e-8||u+s>1+1e-8)continue;
        double z=a.z+(b.z-a.z)*u+(c.z-a.z)*s;
        int k=y*w+x;
        if(z<=depth[k])continue;
        depth[k]=z;
        if(tw==1&&th==1){for(int i=0;i<3;i++)output[k*3+i]=pixels[i];continue;}
        auto sample=[&](int axis,int dim){
          double coord=uv[2*ia+axis]*(1-u-s)+uv[2*ib+axis]*u+uv[2*ic+axis]*s;
          return std::clamp((coord-std::floor(coord))*dim-.5,0.,dim-1.);
        };
        double a1=sample(0,tw),a2=sample(1,th);
        int xx=int(a1),yy=int(a2),xx1=std::min(xx+1,tw-1),yy1=std::min(yy+1,th-1);
        double alpha=a1-xx,beta=a2-yy;
        for(int i=0;i<3;i++){
          double upper=(1-alpha)*pixels[3*(yy*tw+xx)+i]+alpha*pixels[3*(yy*tw+xx1)+i];
          double lower=(1-alpha)*pixels[3*(yy1*tw+xx)+i]+alpha*pixels[3*(yy1*tw+xx1)+i];
          output[k*3+i]=uint8_t(upper*(1-beta)+lower*beta+.5);
        }
      }
    }
  }
}
