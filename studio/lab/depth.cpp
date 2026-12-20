// Orthographic visibility for assembled, indexed triangles.
// Higher transformed Z is nearer. Transparent outer lenses count as part
// of their parent control. Tests use pixel centres and retain only nearest IDs.
#include <algorithm>
#include <cmath>
#include <vector>
struct Point { double x,y,z; };
extern "C" void raster(const int w,const int h,const int n,const float* v,
        const int nt,const int* tri,const int* ids,const double* view,int* out) {
    std::vector<Point> q(n);
    std::vector<double> depth(w*h,-1.e32);
    for(int i=0;i<n;i++){
        const float *p=v+i*3;
        auto mul=[&](int k){const double* a=view+k*4; return a[0]*p[0]+a[1]*p[1]+a[2]*p[2]+a[3];};
        q[i]={mul(0)-.5,mul(1)-.5,mul(2)};
    }
    for(int i=0;i<nt;i++){
        const auto& a=q[tri[i*3]];
        const auto& b=q[tri[i*3+1]];
        const auto& c=q[tri[i*3+2]];
        double x1=b.x-a.x,y1=b.y-a.y,x2=c.x-a.x,y2=c.y-a.y;
        double area=x1*y2-y1*x2;
        if(std::abs(area)<1e-9)continue;
        int bottom=std::max(0,(int)std::ceil(std::min({a.y,b.y,c.y})));
        int top=std::min(h-1,(int)std::floor(std::max({a.y,b.y,c.y})));
        int left=std::max(0,(int)std::ceil(std::min({a.x,b.x,c.x})));
        int right=std::min(w-1,(int)std::floor(std::max({a.x,b.x,c.x})));
        if(bottom>top||left>right)continue;
        x1/=area;y1/=area;x2/=area;y2/=area;
        for(int y=bottom;y<=top;y++){
            double u=(left-a.x)*y2-(y-a.y)*x2;
            double t=(y-a.y)*x1-(left-a.x)*y1;
            int k=y*w+left;
            for(int x=left;x<=right;x++,k++,u+=y2,t-=y1){
                if(u<-1.e-9||t<-1.e-9||u+t>1.000000001)continue;
                double z=a.z+u*(b.z-a.z)+t*(c.z-a.z);
                if(z>depth[k]){depth[k]=z;out[k]=ids[i];}
            }
        }
    }
}
