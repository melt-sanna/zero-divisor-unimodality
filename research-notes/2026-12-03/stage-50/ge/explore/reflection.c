#define MAXR 15
static void traverse(int r,const int *edge,const int *setting,int *totals){
 /* Negative ports -1,-2,-3,-4 are north,south,west,east. */
 int terminal[4],used=0;
 for(int h=0;h<4*r;h++)if(edge[h]<0)terminal[-1-edge[h]]=h;
 int p=terminal[0],partner=0;
 for(int route=0;route<2;route++){
  while(p>=0){
    p=edge[p^setting[p/4]];
    used++;
  }
  if(!route){partner=-1-p;p=terminal[partner==1?2:1];}
 }
 if(used==2*r)totals[partner-1]++;
}
#ifdef _WIN32
__declspec(dllexport)
#endif
void counts(int r,const int *left,const int *right,int *totals) {
    int setting[MAXR],edge[4*MAXR],cases=1;
    for(int v=0;v<r;v++){
        edge[4*v]=(v?4*(v-1)+1:-1);
        edge[4*v+1]=(v+1<r?4*(v+1):-2);
        edge[4*v+2]=left[v]==r?-3:4*left[v]+2;
        edge[4*v+3]=right[v]==r?-4:4*right[v]+3;
        setting[v]=1;
        cases*=3;
    }
    totals[0]=totals[1]=totals[2]=0;
    for(int k=0;k<cases;k++){
        traverse(r,edge,setting,totals);
        for(int v=0;v<r;v++){if(++setting[v]<=3)break;setting[v]=1;}
    }
}
int dll_entry(void *a, unsigned long b, void *c) { return 1; }
