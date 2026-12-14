// Local light visibility, computed once in model space. Scene units are metres.
#include <algorithm>
#include <cmath>
#include <thread>
#include <vector>
#include <array>
#include <cstdint>
using namespace std;
struct V {
 float x,y,z;
 float operator[](int i)const{return i?i==1?y:z:x;}
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(float t)const{return {x*t,y*t,z*t};}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V normalized()const{return *this*(1.f/sqrtf(max(1.e-10f,dot(*this))));}
 V low(V b)const{return {min(x,b.x),min(y,b.y),min(z,b.z)};}
 V high(V b)const{return {max(x,b.x),max(y,b.y),max(z,b.z)};}
};
struct tri { V a,u,v,c; };
struct box {V l,h;int a,b,left,right;};
struct scene {
 vector<tri> mesh;vector<box> nodes;
 void push(V a,V b,V c){mesh.push_back({a,b-a,c-a,(a+b+c)*(1.f/3.f)});}
 int make(int a,int b){
  int i=nodes.size();nodes.emplace_back();
  V l={1e6f,1e6f,1e6f},h=l*(-1.f);
  for(int k=a;k<b;k++){auto t=mesh[k];l=l.low(t.a).low(t.a+t.u).low(t.a+t.v);h=h.high(t.a).high(t.a+t.u).high(t.a+t.v);}
  box q={l,h,a,b,-1,-1};
  if(b-a>7){
   V w=h-l;int axis=w.x>w.y?(w.x>w.z?0:2):(w.y>w.z?1:2);int m=(a+b)>>1;
   nth_element(mesh.begin()+a,mesh.begin()+m,mesh.begin()+b,[axis](const tri&p,const tri&q){return p.c[axis]<q.c[axis];});
   q.left=make(a,m);q.right=make(m,b);
  }
  nodes[i]=q;return i;
 }
 inline bool intersect(V o,V ray,V inv,int i,float &t) const {
  const auto &node=nodes[i];V l=node.l-o,h=node.h-o;
  float d0=l.x*inv.x,d1=h.x*inv.x,a0=l.y*inv.y,a1=h.y*inv.y,b0=l.z*inv.z,b1=h.z*inv.z;
  if(max(max(0.f,min(d0,d1)),max(min(a0,a1),min(b0,b1)))>min(min(t,max(d0,d1)),min(max(a0,a1),max(b0,b1))))return false;
  if(node.left>=0){
   bool hit=intersect(o,ray,inv,node.left,t);
   return intersect(o,ray,inv,node.right,t)||hit;
  }
  bool hit=false;
  for(int k=node.a;k<node.b;k++){
   auto &f=mesh[k];V P=ray.cross(f.v);float det=f.u.dot(P);
   if(fabs(det)<1.e-8f)continue;
   V T=o-f.a;float u=T.dot(P)/det;if(u<0||u>1)continue;
   V Q=T.cross(f.u);float v=ray.dot(Q)/det;if(v<0||u+v>1)continue;
   float z=f.v.dot(Q)/det;if(z>.018f&&z<t){hit=true;t=z;}
  }
  return hit;
 }
};
extern "C" void bake(const V*faces,int nf,const V*q,int n,float*dst){
 scene s;
 for(int i=0;i<nf;i++){auto v=faces+i*4;s.push(v[0],v[2],v[1]);s.push(v[0],v[3],v[2]);}
 s.make(0,s.mesh.size());
 constexpr int N=32;array<V,N> hemisphere;
 for(int j=0;j<N;j++){float x=(j+.5f)/N,u=sqrtf(x),a=j*2.399963f+.58f;hemisphere[j]={cosf(a)*u,sinf(a)*u,sqrtf(1-x)};}
 vector<thread> tasks;
 for(int m=0;m<7;m++)tasks.emplace_back([&,m](){
  for(int i=m;i<n;i+=7){
   auto v=q+i*4;V f=(v[3]-v[1]).cross(v[2]-v[0]).normalized();
   V u=f.cross(abs(f.y)<.9f?V{0,1,0}:V{1,0,0}).normalized();V w=u.cross(f);
   V c=(v[0]+v[1]+v[2]+v[3])*.25f;
   for(int a=0;a<4;a++){
    V o=v[a]+(c-v[a]).normalized()*.042f+f*.038f;
    float occ=0,wsum=0;
    for(auto b:hemisphere){
     V d=f*b.z+u*b.x+w*b.y;V k={1/(d.x+1e-8f),1/(d.y+1e-8f),1/(d.z+1e-8f)};float l=5.6f;
     float weight=.68f+.32f*d.y;wsum+=weight;
     if(s.intersect(o,d,k,0,l))occ+=weight/(1+.60f*l);
    }
    dst[i*4+a]=1.f-.44f*occ/wsum;
   }
  }
 });
 for(auto&t:tasks)t.join();
}
