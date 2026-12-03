/* Exact clique counts for <=64 vertices. Every coefficient fits in uint64_t
   because it is bounded by binomial(64,32). Direct-mapped subproblem cache. */
typedef unsigned long long U;
#define SLOTS (1u<<16)
static U keys[SLOTS], coeff[SLOTS][65], adjacency[64];
static unsigned char degree[SLOTS];
static int rec(U mask,U *out) {
    if(!mask){out[0]=1;return 0;}
    U hash=mask;
    hash ^= hash>>30;hash*=0xbf58476d1ce4e5b9ULL;
    hash ^= hash>>27;hash*=0x94d049bb133111ebULL;
    unsigned slot=(unsigned)(hash^(hash>>31))&(SLOTS-1);
    if(keys[slot]==mask){
        int d=degree[slot];for(int i=0;i<=d;i++)out[i]=coeff[slot][i];return d;
    }
    int v=__builtin_ctzll(mask);
    U rest=mask & (mask-1);
    U sub[65];
    int a=rec(rest,out),b=rec(rest&adjacency[v],sub);
    if(b+1>a){a=b+1;out[a]=0;}
    for(int i=0;i<=b;i++)out[i+1]+=sub[i];
    keys[slot]=mask;degree[slot]=(unsigned char)a;
    for(int i=0;i<=a;i++)coeff[slot][i]=out[i];
    return a;
}
__declspec(dllexport) int spectrum(int n,const U *adj,U *out) {
    for(int i=0;i<n;i++)adjacency[i]=adj[i];
    for(unsigned i=0;i<SLOTS;i++)keys[i]=0;
    return rec(n==64?~0ULL:((1ULL<<n)-1),out);
}
int dll_entry(void *a,unsigned b,void *c){return 1;}
static U bivariate[65][65];
static void anisotropic(U selected,U iso,int depth){
    U counts[65];int d=rec(iso,counts);
    for(int j=0;j<=d;j++)bivariate[depth][j]+=counts[j];
    while(selected){
        int v=__builtin_ctzll(selected);selected &= selected-1;
        anisotropic(selected&adjacency[v],iso&adjacency[v],depth+1);
    }
}
__declspec(dllexport) void colored(int n,const U *adj,U ani,U *out) {
    for(int i=0;i<n;i++)adjacency[i]=adj[i];
    for(unsigned i=0;i<SLOTS;i++)keys[i]=0;
    for(int i=0;i<65;i++)for(int j=0;j<65;j++)bivariate[i][j]=0;
    anisotropic(ani,((1ULL<<n)-1)^ani,0);
    for(int i=0;i<65;i++)for(int j=0;j<65;j++)out[i*65+j]=bivariate[i][j];
}
