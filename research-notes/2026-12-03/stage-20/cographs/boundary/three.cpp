#define main exhaustive_main
#include "../search/search.cpp"
#undef main
#include <unordered_map>
#include <set>

constexpr std::array<U,2> us={92751919,761394117}, vs={87291513,65537109};
struct Piece { int n; U id; int x,y,z; };
struct Class { uint64_t count=0; Piece first{}; };
using Types=std::unordered_map<U,Class>;
using Index=std::array<std::unordered_map<W,Types>,4>;
W key(U a,U b) { return W(a)<<32 | b; }
void save(Index &index,int boundary,W k,U type,Piece f) {
    auto &entry=index[boundary][k][type];
    if(!entry.count) entry.first=f;
    ++entry.count;
}
std::string colored(const Graph& g,U subset,int x,int y,int z) {
    if(!(subset&(subset-1))) {
        int i=__builtin_ctz(subset);
        return i==x ? "a" : i==y ? "b" : i==z ? "c" : "x";
    }
    for(bool inverse:{false,true}) {
        std::vector<U> blocks;
        U remaining=subset;
        while(remaining) {
            U queue=remaining&-remaining, block=0;
            while(queue) {
                U bit=queue&-queue; queue^=bit; block|=bit;
                U nb=inverse ? ~g[__builtin_ctz(bit)] : g[__builtin_ctz(bit)];
                queue|=nb&subset&~block;
            }
            blocks.push_back(block); remaining&=~block;
        }
        if(blocks.size()==1) continue;
        std::vector<std::string> children;
        for(auto block:blocks) children.push_back(colored(g,block,x,y,z));
        std::sort(children.begin(),children.end());
        std::string result=inverse ? "J(" : "U(";
        for(const auto& c:children) result+=c;
        return result+")";
    }
    throw std::runtime_error("non-cograph");
}
// A new induced P4 containing the added vertex has it as an endpoint
// either in G or in its complement. For an endpoint, its unique neighbor
// on the path distinguishes two adjacent outside vertices.
bool extension(const Graph& g,U full,U chosen) {
    for(int inverse=0;inverse<2;++inverse) {
        U neighbors=inverse ? full^chosen : chosen, outside=full^neighbors;
        for(U a=neighbors;a;a&=a-1) {
            U adj=g[__builtin_ctz(a)]^(inverse ? full : 0);
            U possible=outside&adj, other=outside&~adj;
            for(U b=possible;b;b&=b-1)
                if((g[__builtin_ctz(b)]^(inverse ? full : 0)) &other) return false;
        }
    }
    return true;
}
int sw(int t) { return (t&4)|((t&1)<<1)|((t&2)>>1); }
U boundaryType(const Graph& g,U full,int x,int y,int z,const std::vector<bool>& good) {
    U present=0, allowed=0;
    for(U w=full&~((1u<<x)|(1u<<y)|(1u<<z));w;w&=w-1) {
        U row=g[__builtin_ctz(w)];
        int t=((row>>x)&1)|(((row>>y)&1)<<1)|(((row>>z)&1)<<2);
        present|=(1u<<t)|(1u<<sw(t));
    }
    for(int t=0;t<8;++t) {
        auto mask=[&](int bits){ return ((U(bits&1))<<x)|
            (U((bits>>1)&1)<<y)|(U((bits>>2)&1)<<z); };
        if(good[mask(t)] && good[mask(sw(t))]) allowed|=1u<<t;
    }
    return present|(allowed<<8);
}
bool compatible(U a,U b) {
    return !((a&255)&~(b>>8)) && !((b&255)&~(a>>8));
}
std::vector<U> glue(Piece p,Piece q,bool twist) {
    int n=p.n+q.n-3;
    auto a=adjacency(p.n,p.id),b=adjacency(q.n,q.id);
    std::vector<U> g(n); std::copy_n(a.begin(),p.n,g.begin());
    std::vector<int> m(q.n);
    int next=p.n;
    for(int i=0;i<q.n;++i)
        m[i]=i==q.x ? (twist?p.y:p.x) : i==q.y ? (twist?p.x:p.y) : i==q.z ? p.z : next++;
    for(int i=0;i<q.n;++i) for(int j=0;j<q.n;++j) if(b[i]>>j&1) g[m[i]]|=1u<<m[j];
    return g;
}
int p4count(const std::vector<U>& g) {
    int count=0;
    for(int a=0;a<int(g.size());++a) for(int b=0;b<a;++b) for(int c=0;c<b;++c) for(int d=0;d<c;++d) {
        U mask=(1u<<a)|(1u<<b)|(1u<<c)|(1u<<d); int one=0,two=0;
        for(int i:{a,b,c,d}) {int deg=__builtin_popcount(g[i]&mask);one+=deg==1;two+=deg==2;}
        count+=one==2&&two==2;
    }
    return count;
}
Exact direct(const std::vector<U>& g) {
    int n=g.size(); Exact h(n+1,std::vector<U>(n*(n-1)/2+1));
    std::vector<uint8_t> e(1u<<n);
    for(U s=0;s<(1u<<n);++s) {
        if(s) e[s]=e[s&(s-1)]+__builtin_popcount(g[__builtin_ctz(s)]&(s-1)&s);
        ++h[__builtin_popcount(s)][e[s]];
    }
    return h;
}
int main(int argc,char** argv) {
    int maxN=argc==2 ? std::stoi(argv[1]):9;
    if(maxN<3 || maxN>11) return 2;
    for(int k=0;k<=maxN;++k) {
        int e=k*(k-1)/2;
        factor[k]={power(v,e),power(power(v,prime-2),e)};
    }
    levels[1].recipe.push_back({});
    for(int n=2;n<=maxN;++n) run(n,maxN);
    Index ratios, targets;
    std::array<W,4> only0{},only1{};
    W pieces=0,bothzero=0,asymmetricZero=0;
    for(int n=3;n<=maxN;++n) {
        const U full=(1u<<n)-1;
        for(U id=0;id<2*levels[n].recipe.size();++id) {
            auto g=adjacency(n,id);
            std::vector<bool> good(1u<<n);
            for(U mask=0;mask<=full;++mask)
                if(__builtin_popcount(mask)<=3) good[mask]=extension(g,full,mask);
            std::vector<std::array<U,2>> moments(1u<<n);
            std::vector<U> edges(1u<<n);
            std::array<std::array<U,56>,2> vp{};
            std::array<std::array<U,12>,2> up{};
            for(int j=0;j<2;++j) {
                vp[j][0]=up[j][0]=1;
                for(int e=1;e<=n*(n-1)/2;++e) vp[j][e]=mod(W(vp[j][e-1])*vs[j]);
                for(int k=1;k<=n;++k) up[j][k]=mod(W(up[j][k-1])*us[j]);
            }
            for(U s=0;s<=full;++s) {
                if(s) edges[s]=edges[s&(s-1)]+__builtin_popcount(g[__builtin_ctz(s)]&(s&(s-1)));
                int k=__builtin_popcount(s);
                for(int j=0;j<2;++j) moments[s][j]=mod(W(up[j][k])*vp[j][edges[s]]);
            }
            for(int i=0;i<n;++i)
                for(U s=0;s<=full;++s) if(!(s>>i&1))
                    for(int j=0;j<2;++j)
                        moments[s][j]=mod(W(moments[s][j])+moments[s|(1u<<i)][j]);
            for(int x=0;x<n;++x) for(int y=x+1;y<n;++y) for(int z=0;z<n;++z) {
                if(x==z || y==z || ((g[x]^g[y])>>z&1)) continue;
                ++pieces;
                int edge=g[x]>>z&1;
                int boundary=2*(g[x]>>y&1)+edge;
                U d0[2],d1[2],raw[2],want[2];
                for(int j=0;j<2;++j) {
                    d1[j]=mod(W(prime)+moments[(1u<<x)|(1u<<z)][j]-moments[(1u<<y)|(1u<<z)][j]);
                    d0[j]=mod(2*W(prime)+moments[1u<<x][j]-moments[1u<<y][j]-d1[j]);
                }
                if((d0[0]==0)!=(d0[1]==0) || (d1[0]==0)!=(d1[1]==0))
                    throw std::runtime_error("mixed zeros; requires extra evaluation");
                Piece f{n,id,x,y,z};
                if(!d0[0] && !d1[0]) {
                    ++bothzero;
                    if(colored(g,full,x,y,z)!=colored(g,full,y,x,z)) {
                        if(asymmetricZero<8) std::cout<<"asymmetric zero "<<n<<" "<<id<<" "<<x<<" "<<y<<" "<<z<<"\n";
                        ++asymmetricZero;
                    }
                } else if(!d0[0]) ++only1[boundary];
                else if(!d1[0]) ++only0[boundary];
                else {
                    for(int j=0;j<2;++j) {
                        raw[j]=mod(W(d1[j])*power(d0[j],prime-2));
                        U numerator=mod(W(us[j])*(edge ? vs[j]:1));
                        want[j]=prime-mod(W(numerator)*power(raw[j],prime-2));
                    }
                    U type=boundaryType(g,full,x,y,z,good);
                    save(ratios,boundary,key(raw[0],raw[1]),type,f);
                    save(targets,boundary,key(want[0],want[1]),type,f);
                }
            }
        }
        std::cout<<"through "<<n<<" triples="<<pieces<<" zeroBoth="<<bothzero
                 <<" asymmetricZero="<<asymmetricZero<<std::endl;
    }
    bool foundExample=false;
    for(int b=0;b<4;++b) {
        W candidatePairs=0;
        for(const auto& entry:targets[b]) {
            auto it=ratios[b].find(entry.first);
            if(it==ratios[b].end()) continue;
            for(const auto& left:entry.second) for(const auto& right:it->second) {
                if(!compatible(left.first,right.first)) {
                    auto p=left.second.first,q=right.second.first;
                    if(!foundExample && p.n+q.n<=15) {
                        auto g=glue(p,q,false), h=glue(p,q,true);
                        int a=p4count(g),bcount=p4count(h);
                        if(a!=bcount && direct(g)==direct(h)) {
                            foundExample=true;
                            std::cout<<"exact nonisomorphic general-graph switch n="<<g.size()
                                     <<" inducedP4="<<a<<","<<bcount<<" adj1";
                            for(U row:g) std::cout<<" "<<row;
                            std::cout<<" adj2"; for(U row:h) std::cout<<" "<<row;
                            std::cout<<std::endl;
                        }
                    }
                    continue;
                }
                candidatePairs+=left.second.count*right.second.count;
                if(candidatePairs==left.second.count*right.second.count) {
                    auto p=left.second.first,q=right.second.first;
                    std::cout<<"first admissible match "<<p.n<<" "<<p.id<<" "<<p.x<<" "<<p.y<<" "<<p.z
                             <<" and "<<q.n<<" "<<q.id<<" "<<q.x<<" "<<q.y<<" "<<q.z<<"\n";
                }
            }
        }
        std::cout<<"boundary="<<b<<" distinctRatios="<<ratios[b].size()
                 <<" cographMatchedOrderedPairs="<<candidatePairs<<" support0="<<only0[b]
                 <<" support1="<<only1[b]<<std::endl;
    }
    return 0;
}
