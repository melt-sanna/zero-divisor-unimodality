typedef unsigned long long U;
enum { SLOTS=4096, CACHE_DEG=63, CACHE_N=2080, N=2080 };
static U keys[SLOTS],values[SLOTS][CACHE_N], adj[64], red;
static char degrees[SLOTS];
static U work[65][N];
static unsigned idx(int d){return d*(d+1)/2;}
static int rec(U mask,U *out,int level) {
 if(!mask){out[0]=1;return 0;}
 U h=mask;h^=h>>30;h*=0xbf58476d1ce4e5b9ULL;h^=h>>27;h*=0x94d049bb133111ebULL;
 unsigned slot=(h^(h>>31))&(SLOTS-1);
 if(keys[slot]==mask){int d=degrees[slot];for(unsigned j=0;j<idx(d+1);j++)out[j]=values[slot][j];return d;}
 int v=__builtin_ctzll(mask);U bit=1ULL<<v,rest=mask^bit;
 int a=rec(rest,out,level+1);U *sub=work[level];
 int b=rec(rest&adj[v],sub,level+1),r=(red&bit)!=0;
 if(a<b+1){a=b+1;for(unsigned j=idx(a);j<idx(a+1);j++)out[j]=0;}
 for(int d=0;d<=b;d++)for(int q=0;q<=d;q++)out[idx(d+1)+q+r]+=sub[idx(d)+q];
 if(a<=CACHE_DEG){keys[slot]=mask;degrees[slot]=a;for(unsigned j=0;j<idx(a+1);j++)values[slot][j]=out[j];}
 return a;
}
__declspec(dllexport) int count(int n,const U *rows,U colors,U *out){
 red=colors;for(int i=0;i<n;i++)adj[i]=rows[i];for(int j=0;j<SLOTS;j++)keys[j]=0;
 return rec((1ULL<<n)-1,out,0);
}
int dll_entry(void*a,unsigned b,void*c){return 1;}

