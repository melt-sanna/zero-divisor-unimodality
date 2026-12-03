#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

// n is deliberately bounded. Each row stores a disconnected cograph and its
// connected complement under adjacent IDs 2*i and 2*i+1 respectively.
using U = uint32_t;
using W = uint64_t;
constexpr int limit = 18;
constexpr U prime = 2147483647;
constexpr U v = 348907811;
constexpr U points[] = {91834769, 1371289453};
using Row = std::array<std::array<U,2>,limit+1>;
U mod(W x) { return x % prime; }
U power(U x, int n) {
    U y = 1;
    while (n) {
        if (n & 1) y = mod(W(y)*x);
        x = mod(W(x)*x); n >>= 1;
    }
    return y;
}
std::array<std::array<U,2>,limit+1> factor;
struct Recipe { U first, rest; int a; };
struct Level {
    std::vector<Recipe> recipe;
    std::vector<std::array<U,2>> rows;
};
std::array<Level,limit+1> levels;
struct Hit { W value; U id; };
std::string tree(int n,U id) {
    if (n==1) return "x";
    auto r=levels[n].recipe.at(id/2);
    return std::string(id%2 ? "complement(union(" : "union(") +
        tree(r.a,2*r.first+1)+","+tree(n-r.a,r.rest)+(id%2 ? "))" : ")");
}
Row product(const Row& left,int a,const Row& right,int b) {
    Row result{};
    for(int k=0;k<=a;++k) for(int l=0;l<=b;++l)
        for(int j=0;j<2;++j)
            result[k+l][j]=mod(W(left[k][j])*right[l][j]+result[k+l][j]);
    return result;
}
Row values(int n, U id) {
    if (n==1) {
        Row x{}; x[0]=x[1]={1,1}; return x;
    }
    Row result{};
    Row scratch{};
    const std::array<U,2>* raw;
    if(levels[n].rows.empty()) {
        auto r=levels[n].recipe.at(id/2);
        scratch=product(values(r.a,2*r.first+1),r.a,values(n-r.a,r.rest),n-r.a);
        raw=scratch.data();
    } else raw=&levels[n].rows.at((id/2)*(n+1));
    for (int k=0;k<=n;++k)
        for(int j=0;j<2;++j)
            result[k][j]=id%2 ? mod(W(raw[k][1-j])*factor[k][j]) : raw[k][j];
    return result;
}
W signature(const Row& r,int n,bool complement) {
    U acc[2]={};
    for(int k=n;k>=0;--k) {
        U c=complement ? mod(W(r[k][1])*factor[k][0]) : r[k][0];
        for(int j=0;j<2;++j) acc[j]=mod(W(acc[j])*points[j]+c);
    }
    return W(acc[0])<<32 | acc[1];
}
using Graph=std::array<U,limit>;
Graph adjacency(int n,U id) {
    Graph g{};
    if(n==1) return g;
    auto r=levels[n].recipe.at(id/2);
    g=adjacency(r.a,2*r.first+1);
    auto right=adjacency(n-r.a,r.rest);
    for(int i=r.a;i<n;++i) g[i]=right[i-r.a]<<r.a;
    if(id%2) for(int i=0;i<n;++i) g[i]^=((1u<<n)-1)^(1u<<i);
    return g;
}
// Reconstruct the reduced cotree from the adjacency matrix.
std::string canonical(const Graph& g,U subset) {
    if(!(subset&(subset-1))) return "x";
    for(bool inverse : {false,true}) {
        U remaining=subset;
        std::vector<U> blocks;
        while(remaining) {
            U queue=remaining&-remaining, block=0;
            while(queue) {
                U bit=queue&-queue;
                queue^=bit; block|=bit;
                U nb=inverse ? ~g[__builtin_ctz(bit)] : g[__builtin_ctz(bit)];
                queue|=nb&subset&~block;
            }
            blocks.push_back(block); remaining&=~block;
        }
        if(blocks.size()==1) continue;
        std::vector<std::string> children;
        for(U block:blocks) children.push_back(canonical(g,block));
        std::sort(children.begin(),children.end());
        std::string result=inverse ? "J(" : "U(";
        for(const auto &c:children) result+=c;
        return result+")";
    }
    throw std::runtime_error("not a cograph");
}
using Exact=std::vector<std::vector<U>>;
Exact literal(int n,U id) {
    auto g=adjacency(n,id);
    Exact hist(n+1);
    for(int k=0;k<=n;++k) hist[k].resize(1+k*(k-1)/2);
    std::vector<uint8_t> edges(1u<<n);
    for(U s=0;s<(1u<<n);++s) {
        if(s) {
            int i=__builtin_ctz(s);
            U tail=s&(s-1);
            edges[s]=edges[tail]+__builtin_popcount(tail&g[i]);
        }
        ++hist[__builtin_popcount(s)][edges[s]];
    }
    return hist;
}
W literalSignature(const Exact& h) {
    Row r{};
    for(size_t k=0;k<h.size();++k)
        for(auto it=h[k].rbegin();it!=h[k].rend();++it)
            r[k][0]=mod(W(r[k][0])*v+*it);
    return signature(r,int(h.size()-1),false);
}
// Euler transform for multisets of previously available connected components.
size_t predicted(int n) {
    std::vector<W> counts(n+1); counts[0]=1;
    for(int a=1;a<n;++a) {
        W options=levels[a].recipe.size();
        std::vector<W> next=counts;
        W multi=1;
        for(int k=1;k*a<=n;++k) {
            multi=multi*(options+k-1)/k;
            for(int j=k*a;j<=n;++j) next[j]+=multi*counts[j-k*a];
        }
        counts.swap(next);
    }
    return counts[n];
}
void run(int n,int end) {
    auto &level=levels[n];
    size_t expected=predicted(n);
    level.recipe.reserve(expected);
    if(n<end-1) level.rows.reserve(expected*(n+1));
    std::vector<Hit> signatures; signatures.reserve(2*expected);
    for(int a=1;a<=n/2;++a) {
        int b=n-a;
        U countA=levels[a].recipe.size(), countB=levels[b].recipe.size();
        for(U h=(b==1);h<2*countB;++h) {
            U bound=countA;
            if(h%2) {
                if(a==b) bound=std::min(bound,h/2+1);
            } else {
                auto prior=levels[b].recipe[h/2];
                if(a>prior.a) continue;
                if(a==prior.a) bound=std::min(bound,prior.first+1);
            }
            Row right=values(b,h);
            for(U i=0;i<bound;++i) {
                Row result=product(values(a,2*i+1),a,right,b);
                U id=2*level.recipe.size();
                level.recipe.push_back({i,h,a});
                if(n<end-1) level.rows.insert(level.rows.end(),result.begin(),result.begin()+n+1);
                for(U c=0;c<2;++c) {
                    W key=signature(result,n,c);
                    signatures.push_back({key,id+c});
                    if(n<=7 || id/2==expected/2) {
                        if(key!=literalSignature(literal(n,id+c)))
                            throw std::runtime_error("literal subset checksum failed");
                    }
                }
            }
        }
    }
    if(level.recipe.size()!=expected || (n==12 && expected!=21965))
        throw std::runtime_error("enumeration count failed");
    std::sort(signatures.begin(),signatures.end(),[](Hit x,Hit y){return x.value<y.value;});
    int hashPairs=0, exactPairs=0;
    for(size_t start=0;start<signatures.size();) {
        size_t stop=start+1;
        while(stop<signatures.size() && signatures[stop].value==signatures[start].value) ++stop;
        for(size_t i=start;i<stop;++i) for(size_t j=i+1;j<stop;++j) {
            ++hashPairs;
            auto x=signatures[i].id, y=signatures[j].id;
            if(literal(n,x)==literal(n,y)) {
                if(canonical(adjacency(n,x),(1u<<n)-1)==canonical(adjacency(n,y),(1u<<n)-1))
                    throw std::runtime_error("duplicate isomorphism class");
                ++exactPairs;
                std::cout<<"exact pair n="<<n<<" ids "<<x<<" "<<y<<"\n"
                         <<tree(n,x)<<"\n"<<tree(n,y)<<std::endl;
            }
        }
        start=stop;
    }
    std::cout<<"n="<<n<<" graphs="<<2*expected<<" hashPairs="<<hashPairs
             <<" exactPairs="<<exactPairs<<std::endl;
}
int main(int argc,char** argv) {
    int end=argc==2 ? std::stoi(argv[1]) : limit;
    if(end<2 || end>limit) return 2;
    for(int k=0;k<=end;++k) {
        int e=k*(k-1)/2;
        factor[k]={power(v,e),power(power(v,prime-2),e)};
    }
    levels[1].recipe.push_back({});
    for(int n=2;n<=end;++n) run(n,end);
    return 0;
}
