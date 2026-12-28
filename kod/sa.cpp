#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
int main(int c,char**v){ // lm ct seed iters shuffle
 const int V=34;static float L[V*V*V*V];FILE*f=fopen(v[1],"rb");if(fread(L,4,V*V*V*V,f)!=V*V*V*V)return 1;fclose(f);
 int K,n;f=fopen(v[2],"r");if(fscanf(f,"%d %d",&K,&n)!=2)return 1;vector<int>s(n);for(auto&x:s)if(fscanf(f,"%d",&x)!=1)return 1;fclose(f);
 int seed=atoi(v[3]);long it=atol(v[4]);mt19937 r(seed);
 if(atoi(v[5])){mt19937 q(1000+atoi(v[5]));vector<int>p;for(int i=0;i<n;i++)if(s[i]>=0)p.push_back(i);for(int i=p.size()-1;i>0;i--)swap(s[p[i]],s[p[q()%(i+1)]]);}
 vector<int>pos;for(int i=3;i<n;i++)if(s[i]>=0&&s[i-1]>=0&&s[i-2]>=0&&s[i-3]>=0)pos.push_back(i);
 int m=pos.size();vector<vector<int>>oc(K);for(int j=0;j<m;j++){int i=pos[j];int q[4]={s[i],s[i-1],s[i-2],s[i-3]};for(int a=0;a<4;a++){bool d=0;for(int b=0;b<a;b++)d|=q[b]==q[a];if(!d)oc[q[a]].push_back(j);}}
 vector<int>k(K);for(auto&x:k)x=r()%V;
 auto sc=[&](int j){int i=pos[j];return L[((k[s[i-3]]*V+k[s[i-2]])*V+k[s[i-1]])*V+k[s[i]]];};
 vector<float>cur(m);double E=0;for(int j=0;j<m;j++)E+=cur[j]=sc(j);vector<double>N(V,0);vector<int>cs(K,0);for(int x:s)if(x>=0)cs[x]++;for(int a=0;a<K;a++)N[k[a]]+=cs[a];auto h=[](double x){return x>0?-x*log(x):0.0;};for(int l=0;l<V;l++)E+=h(N[l]);
 double B=-1e18;vector<int>bk;vector<int>mark(m,-1),aff;uniform_real_distribution<double>U(0,1);
 for(long t=0;t<it;t++){double T=12*pow(0.6/12,(double)t/it);int a=r()%K,b=-1,oa=k[a],ob=0;aff.clear();
  if(r()%2){b=r()%K;if(k[a]==k[b])continue;ob=k[b];swap(k[a],k[b]);}else{k[a]=r()%V;if(k[a]==oa)continue;}
  for(int j:oc[a]){mark[j]=t&0x7fffffff;aff.push_back(j);}if(b>=0)for(int j:oc[b])if(mark[j]!=(int)(t&0x7fffffff))aff.push_back(j);
  double d=0;int l1=oa,l2=k[a];double mv=b>=0?cs[a]-cs[b]:cs[a];d+=h(N[l1]-mv)+h(N[l2]+mv)-h(N[l1])-h(N[l2]);for(int j:aff)d+=sc(j)-cur[j];
  if(d>=0||U(r)<exp(d/T)){for(int j:aff)cur[j]=sc(j);E+=d;N[l1]-=mv;N[l2]+=mv;if(E>B){B=E;bk=k;}}else{k[a]=oa;if(b>=0)k[b]=ob;}}
 {k=bk;double lm=0;for(int j=0;j<m;j++)lm+=sc(j);printf("%.4f %.4f %d %d",B/m,lm/m,seed,m);}for(int x:bk)printf(" %d",x);puts("");}
