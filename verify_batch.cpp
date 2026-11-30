// Batch verifier for 2 <= n <= 2^34. Build with clang++ or g++ -std=c++17 -O3.
// Read decimal moduli from stdin. Each output line is n, status and optional runs.
// FALLBACK means run verify_coefficient_signs.py for this n; never count it as proved.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using U = std::uint64_t;
using I = std::int64_t;
using Wide = unsigned __int128;
using Signed = __int128;
using Mask = std::vector<U>;
using Terms = std::map<U, I>;
constexpr Wide unit = Wide(1) << 64;

template<class T> T safe_add(T a, T b) {
    T result;
    if (__builtin_add_overflow(a, b, &result)) throw std::overflow_error("addition");
    return result;
}
template<class T> T safe_mul(T a, T b) {
    T result;
    if (__builtin_mul_overflow(a, b, &result)) throw std::overflow_error("multiply");
    return result;
}

// Compute short products of at most 16 factors <= 2^34. Long division only
// needs the 64 fractional bits of a quotient in [0,1). Ten limbs suffice.
struct Product {
    std::array<U, 10> limb{};
    explicit Product(U val = 1) { limb[0] = val; }
    void multiply(U x) {
        U carry = 0;
        for (auto &v : limb) {
            Wide t = Wide(v) * x + carry;
            v = U(t);
            carry = U(t >> 64);
        }
        if (carry) throw std::overflow_error("short product");
    }
    bool at_least(const Product &b) const {
        for (std::size_t i = limb.size(); i-- > 0;)
            if (limb[i] != b.limb[i]) return limb[i] > b.limb[i];
        return true;
    }
    void subtract(const Product &b) {
        U borrow = 0;
        for (std::size_t i = 0; i < limb.size(); ++i) {
            U old = limb[i], right = b.limb[i];
            limb[i] = old - right - borrow;
            borrow = old < right || (old == right && borrow);
        }
        if (borrow) throw std::logic_error("subtraction");
    }
};

struct Interval { Wide lo, hi; };

Interval short_ratio(U a, U b, U count) {
    U top = 1, bottom = 1;
    for (U i = 0; i < count; ++i) {
        if (bottom > std::numeric_limits<U>::max()/(b-i)) {
            Product x(top), y(bottom);
            for (; i < count; ++i) { x.multiply(a-i); y.multiply(b-i); }
            U quotient = 0;
            for (int bit = 0; bit < 64; ++bit) {
                x.multiply(2);
                quotient <<= 1;
                if (x.at_least(y)) { x.subtract(y); quotient |= 1; }
            }
            return {quotient, Wide(quotient) + x.at_least(Product(1))};
        }
        top *= a-i;
        bottom *= b-i;
    }
    Wide scaled = Wide(top) << 64;
    return {scaled/bottom, scaled/bottom + (scaled % bottom != 0)};
}

Wide dyadic_mul(Wide a, Wide b, bool up) {
    if (a == unit) return b;
    if (b == unit) return a;
    Wide product = a*b;
    return (product >> 64) + (up && U(product) != 0);
}
Wide fixed_power(Wide base, U exp, bool up) {
    Wide result = unit;
    while (exp) {
        if (exp & 1) result = dyadic_mul(result, base, up);
        exp >>= 1;
        if (exp) base = dyadic_mul(base, base, up);
    }
    return result;
}
Interval ratio(U alpha, U degree, U k) {
    if (k > degree) return {0, 0};
    U gap = alpha - degree;
    if (!gap || !k) return {unit, unit};
    if (Wide(k)*gap >= Wide(alpha)*64) return {0, 1};
    U count = std::min(k, gap), exclude = std::max(k, gap);
    if (count <= 16) return short_ratio(alpha-exclude, alpha, count);
    Wide lower = unit*(alpha-count+1-exclude)/(alpha-count+1);
    Wide upper = (unit*(alpha-exclude)+alpha-1)/alpha;
    return {fixed_power(lower,count,false), fixed_power(upper,count,true)};
}

struct Block { U order, weight; bool clique; Mask neighbors; };
struct Graph {
    U n, vertices = 0;
    Wide degree_sum = 0;
    std::vector<Block> blocks;
    std::vector<std::size_t> greedy_order;
    std::map<Mask, Terms> memo;
    std::size_t entries = 0;

    explicit Graph(U modulus) : n(modulus) {
        std::vector<std::pair<U,U>> divs{{1,1}};
        U rest = n;
        auto prime = [&](U p, unsigned exp) {
            auto size = divs.size();
            U power = 1;
            for (unsigned e = 0; e < exp; ++e) {
                power *= p;
                for (std::size_t i=0; i<size; ++i)
                    divs.emplace_back(divs[i].first*power, divs[i].second*(power-power/p));
            }
        };
        for (U p=2; p<=rest/p; p+=(p==2 ? 1 : 2)) {
            if (rest%p) continue;
            unsigned exp = 0;
            do {rest /= p; ++exp;} while (rest%p==0);
            prime(p, exp);
        }
        if (rest>1) prime(rest,1);
        std::sort(divs.begin(),divs.end());
        for (auto [s,w] : divs) if (s>1 && s<n) {
            bool clique = (n/s)%s==0;
            blocks.push_back({s,w,clique,{}});
            vertices+=w;
            degree_sum+=Wide(w)*(n/s-1-clique);
        }
        for (std::size_t i=0;i<blocks.size();++i) {
            auto &row=blocks[i].neighbors;
            row.resize((blocks.size()+63)/64);
            for (std::size_t j=0;j<blocks.size();++j)
                if (i!=j && (n/blocks[i].order)%blocks[j].order==0)
                    row[j/64] |= U(1)<<(j%64);
        }
    }
    U greedy(const Mask &mask) {
        if (greedy_order.empty()) {
            for (std::size_t i=0;i<blocks.size();++i) greedy_order.push_back(i);
            std::sort(greedy_order.begin(),greedy_order.end(),[&](auto i,auto j) {
                auto weight=[&](auto k)->U {return blocks[k].clique ? 1 : blocks[k].weight;};
                return std::make_pair(weight(i),i)>std::make_pair(weight(j),j);
            });
        }
        Mask live=mask;
        U total=0;
        for (auto i:greedy_order) if ((live[i/64]>>(i%64))&1) {
            total+=blocks[i].clique ? 1 : blocks[i].weight;
            for (std::size_t j=0;j<live.size();++j) live[j]&=~blocks[i].neighbors[j];
        }
        return total;
    }
    const Terms &visit(Mask mask) {
        auto found=memo.find(mask);
        if (found!=memo.end()) return found->second;
        if (memo.size()>100000 || entries>2000000) throw std::runtime_error("state-budget");
        std::size_t best=0, best_degree=0;
        U free=0, clique_weight=0;
        for (std::size_t i=0;i<blocks.size();++i) if ((mask[i/64]>>(i%64))&1) {
            const auto &block=blocks[i];
            std::size_t degree=0;
            for (std::size_t j=0;j<mask.size();++j)
                degree+=__builtin_popcountll(mask[j]&block.neighbors[j]);
            if (degree>best_degree) {best=i;best_degree=degree;}
            if (block.clique) clique_weight=block.weight;
            else free+=block.weight;
        }
        Terms poly;
        if (!best_degree) {
            if (clique_weight) {
                if (clique_weight!=1) poly[free]=1-I(clique_weight);
                poly[free+1]=I(clique_weight);
            } else poly[free]=1;
        } else {
            Mask rest=mask;
            rest[best/64]^=U(1)<<(best%64);
            poly=visit(rest);
            const Block &b=blocks[best];
            for (std::size_t i=0;i<mask.size();++i) rest[i]&=~b.neighbors[i];
            auto change=[&](U deg, I delta) {
                I value=safe_add(poly[deg],delta);
                if (value) poly[deg]=value;
                else poly.erase(deg);
            };
            for (auto [degree,coefficient] : visit(rest)) {
                I delta=safe_mul(coefficient,I(b.clique ? b.weight : 1));
                change(degree+(b.clique ? 1 : b.weight),delta);
                change(degree,safe_mul(delta,I(-1)));
            }
        }
        entries+=poly.size();
        return memo.emplace(std::move(mask),std::move(poly)).first->second;
    }
    std::map<Mask,U> max_memo;
    std::size_t tail_calls=0, tail_entries=0;
    struct Split {
        Mask rest;
        U free=0, clique=0, capacity=0;
        std::size_t pivot=0;
        bool has_edge=false;
    };
    Split split(const Mask &mask) const {
        Split s;
        s.rest=mask;
        std::size_t best=0;
        for (std::size_t i=0;i<blocks.size();++i) if ((mask[i/64]>>(i%64))&1) {
            auto &v=blocks[i];
            std::size_t degree=0;
            for (std::size_t j=0;j<mask.size();++j)
                degree+=__builtin_popcountll(mask[j]&v.neighbors[j]);
            s.capacity+=v.clique ? 1 : v.weight;
            if (!degree) {
                s.rest[i/64]^=U(1)<<(i%64);
                if (v.clique) {
                    if (s.clique) throw std::logic_error("isolated clique mismatch");
                    s.clique=v.weight;
                } else s.free+=v.weight;
            } else if (degree>best) {best=degree;s.pivot=i;s.has_edge=true;}
        }
        return s;
    }
    Mask include_mask(Mask m,std::size_t i) const {
        for (std::size_t j=0;j<m.size();++j) m[j]&=~blocks[i].neighbors[j];
        return m;
    }
    // Adjacent complementary orders s,n/s cannot both be used. Combining that
    // disjoint collection of exclusions yields a weighted independence bound.
    U cap(const Mask &m) const {
        U value=0;
        for (std::size_t i=0;i<(blocks.size()+1)/2;++i) {
            std::size_t j=blocks.size()-1-i;
            auto w=[&](std::size_t k)->U {
                return ((m[k/64]>>(k%64))&1) ? (blocks[k].clique ? 1 : blocks[k].weight) : 0;
            };
            value+=std::max(w(i),w(j));
        }
        return value;
    }
    U maximum(const Mask &mask) {
        auto s=split(mask);
        U base=s.free+(s.clique!=0);
        if (!s.has_edge) return base;
        auto found=max_memo.find(s.rest);
        if (found!=max_memo.end()) return base+found->second;
        U upper=cap(s.rest);
        if (greedy(s.rest)==upper) return base+upper;
        if (max_memo.size()>100000) throw std::runtime_error("max-state-budget");
        auto m=s.rest;
        auto i=s.pivot;
        m[i/64]^=U(1)<<(i%64);
        U a=maximum(m);
        auto inc=include_mask(m,i);
        U w=blocks[i].clique ? 1 : blocks[i].weight;
        if (w+cap(inc)>a) a=std::max(a,w+maximum(inc));
        max_memo.emplace(std::move(s.rest),a);
        return base+a;
    }
    static void bump(Terms &v,U degree,I delta) {
        if (!delta) return;
        I c=safe_add(v[degree],delta);
        if (!c) v.erase(degree);
        else v[degree]=c;
    }
    Terms tail_poly(const Mask &mask,U cutoff) {
        if (++tail_calls>1000000 || tail_entries>8000000)
            throw std::runtime_error("tail-budget");
        if (cap(mask)<cutoff) return {};
        auto s=split(mask);
        U top=s.free+(s.clique!=0);
        if (!s.has_edge) {
            Terms v;
            if (top<cutoff) return v;
            if (!s.clique) v[top]=1;
            else {
                v[top]=I(s.clique);
                if (s.free>=cutoff) bump(v,s.free,1-I(s.clique));
            }
            return v;
        }
        if (maximum(mask)<cutoff) return {};
        U target=cutoff>top ? cutoff-top : 0;
        auto m=s.rest;
        auto i=s.pivot;
        m[i/64]^=U(1)<<(i%64);
        Terms poly=tail_poly(m,target);
        U shift=blocks[i].clique ? 1 : blocks[i].weight;
        I scale=blocks[i].clique ? I(blocks[i].weight) : 1;
        auto tail=tail_poly(include_mask(m,i),target>shift ? target-shift : 0);
        for (auto [d,c]:tail) {
            I v=safe_mul(scale,c);
            bump(poly,d+shift,v);
            if (d>=target) bump(poly,d,safe_mul(I(-1),v));
        }
        tail_entries+=poly.size();
        if (!top) return poly;
        Terms result;
        for (auto [d,c]:poly) {
            if (!s.clique) bump(result,d+s.free,c);
            else {
                bump(result,d+top,safe_mul(I(s.clique),c));
                if (d+s.free>=cutoff) bump(result,d+s.free,safe_mul(I(1)-I(s.clique),c));
            }
        }
        return result;
    }
    Mask full_mask() const {
        Mask all((blocks.size()+63)/64,~U(0));
        if (blocks.size()%64) all.back()=(U(1)<<(blocks.size()%64))-1;
        return all;
    }
    Terms polynomial() {
        Mask all((blocks.size()+63)/64,~U(0));
        if (blocks.size()%64) all.back()=(U(1)<<(blocks.size()%64))-1;
        return visit(std::move(all));
    }
};

struct Run { U a,b; int sign; };
struct Verifier {
    std::vector<std::pair<U,I>> terms;
    U alpha;
    std::vector<Run> runs;
    std::size_t calls=0; bool truncated=false;
    explicit Verifier(const Terms &t):terms(t.begin(),t.end()),alpha(terms.back().first) {}
    std::vector<Interval> endpoint(U k) const {
        std::vector<Interval> out;
        out.reserve(terms.size());
        for (auto term:terms) out.push_back(ratio(alpha,term.first,k));
        return out;
    }
    void add(U a,U b,int sign) {
        if (sign && !runs.empty() && runs.back().sign==sign) runs.back().b=b;
        else runs.push_back({a,b,sign});
    }
    void visit(U a,U b,const std::vector<Interval>& at_a,const std::vector<Interval>& at_b) {
        if (++calls>500000) throw std::runtime_error("interval-budget");
        Signed lower=truncated ? -1 : 0,upper=truncated ? 1 : 0;
        for (std::size_t i=0;i<terms.size();++i) {
            auto [deg,c]=terms[i];
            Wide hi=at_a[i].hi, lo=at_b[i].lo;
            if (!hi) continue;
            Signed x=Signed(deg)-2*Signed(b)-1,y=Signed(deg)-2*Signed(a)-1;
            Signed left=x*Signed(x<0 ? hi : lo);
            Signed right=y*Signed(y<0 ? lo : hi);
            if (c<0) std::swap(left,right);
            lower=safe_add(lower,safe_mul(Signed(c),left));
            upper=safe_add(upper,safe_mul(Signed(c),right));
        }
        if (lower>=0 && upper>0) add(a,b,1);
        else if (upper<=0 && lower<0) add(a,b,-1);
        else if (a==b) add(a,b,0);
        else {
            U mid=(a+b)/2;
            if (mid==a) visit(a,mid,at_a,at_a);
            else visit(a,mid,at_a,endpoint(mid));
            if (mid+1==b) visit(b,b,at_b,at_b);
            else visit(mid+1,b,endpoint(mid+1),at_b);
        }
    }
    bool check(const Graph &g, I forced=-1) {
        if (!alpha) return true;
        U N=g.vertices;
        I start=std::min({I(alpha)-1,I(N/2)-1,
            I(Wide(N)*N/(2*Wide(N)+4*g.degree_sum))});
        start=std::max(forced,start);
        if (start>=0) add(0,U(start),1);
        U lo=U(start+1);
        if (lo<alpha) visit(lo,alpha-1,endpoint(lo),endpoint(alpha-1));
        bool drop=false;
        for (auto r:runs) {
            if (drop && r.sign>=0) return false;
            if (!r.sign && r.a!=r.b) return false;
            if (r.sign<=0) drop=true;
        }
        return true;
    }
};
unsigned ceil_log(U x) {
    return x<=1 ? 0 : 64-__builtin_clzll(x-1);
}
struct TailCheck {
    Terms terms;
    I last=-1;
    bool truncated=false;
};
TailCheck build_tail(Graph &g) {
    auto all=g.full_mask();
    U alpha=g.maximum(all);
    if (!alpha) return {{{0,1}},-1,false};
    U n=g.n, d=g.blocks.size()+2, N=g.vertices;
    U H=d+3*ceil_log(n)+12;
    I first=std::min({I(alpha)-1,I(N/2)-1,
        I(Wide(N)*N/(2*Wide(N)+4*g.degree_sum))});
    // The middle and small-rank proofs from CUTOFF use no central hypothesis.
    // Seed the middle range when its lower boundary is covered.
    I last=first;
    // For k between first+1 and 2H, C(alpha,k)/4^k >=
    // (alpha/(8H))^k. Bad mass <= 2*4^k*(1+sqrt(n))*2^d.
    // Round all quantities against the certificate; use 1+n for simplicity.
    U quotient=alpha/(8*H);
    U power=quotient ? 63-__builtin_clzll(quotient) : 0;
    U demand=d+ceil_log(1+n)+ceil_log(2*(2*H+2))+1;
    U a0=U(first+1), b0=2*H-1;
    auto log_lower=[&](U k)->Wide {
        if (!k || 4*k>alpha) return 0;
        U base=alpha/(4*k);return Wide(k)*(63-__builtin_clzll(base));
    };
    // C(alpha,k)/4^k is log-concave; the minimum on an integer
    // interval is attained at an endpoint.
    bool ends=a0<=b0 && log_lower(a0)>=demand && log_lower(b0)>=demand;
    if (first>=0 && (Wide(a0)*power>=demand || ends) && alpha>=2*H+1)
        last=std::max(last,I(2*H)-1);
    if (last>=I(2*H)-1) {
        I center=I(alpha/2)-I(H);
        last=std::max(last,center);
    }
    U a=U(last+1);
    // All signed coefficients together have l1 norm <= 3^d(1+2n).
    // T overestimates log2(norm*(2alpha+1))+64. Discard degrees
    // with a*(alpha-l)>=alpha*T. The total scaled error is <=1.
    U T=64+2*d+ceil_log(1+2*n)+ceil_log(2*alpha+1);
    U gap=a ? U((Wide(alpha)*T+a-1)/a) : alpha+1;
    if (16*a>=7*alpha) {
        U threshold=8*ceil_log(8*d), paired_cap=0, bad=0;
        for (std::size_t i=0;i<(g.blocks.size()+1)/2;++i) {
            std::size_t j=g.blocks.size()-1-i;
            U x=g.blocks[i].clique ? 0 : g.blocks[i].weight;
            U y=(i==j || g.blocks[j].clique) ? 0 : g.blocks[j].weight;
            if (x<y) std::swap(x,y);
            if (!x) continue;
            paired_cap+=x;
            bad+=(x-y<threshold);
        }
        U excess=paired_cap>alpha ? paired_cap-alpha : 0;
        // z=2^(1/8). Sum |c_l| z^(l-alpha) is at most
        // (1+3n)*2^(1+3*bad+ceil(excess/8)); see CUTOFF and proof notes.
        U exponent=64+ceil_log(1+3*n)+1+3*bad+(excess+7)/8+ceil_log(2*alpha+1);
        gap=std::min(gap,(8*exponent+4)/5);
    }
    U cutoff=gap<=alpha ? alpha-gap+1 : 0;
    auto terms=g.tail_poly(all,cutoff);
    if (terms.empty() || terms.rbegin()->first!=alpha)
        throw std::logic_error("maximum-certificate");
    return {std::move(terms),last,cutoff>0};
}
int main(int argc,char **argv) {
    bool details=false,tail=false; for(int i=1;i<argc;++i) {std::string opt=argv[i]; if(opt=="--runs") details=true; else if(opt=="--tail") tail=true; else return 2;}

    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::string token;
    while (std::cin>>token) {
        if (token.empty() || token.find_first_not_of("0123456789")!=std::string::npos) {
            std::cerr<<"invalid decimal input\n";return 2;
        }
        try {
            U n=std::stoull(token);
            if (n<2 || n>(U(1)<<34)) throw std::runtime_error("modulus-range");
            Graph graph(n);
            auto check=tail ? build_tail(graph) : TailCheck{graph.polynomial(),-1,false};
            Verifier verifier(check.terms); verifier.truncated=check.truncated;
            bool certified=verifier.check(graph,check.last);
            std::cout<<n<<' '<<(certified?"PASS":"UNRESOLVED");
            if (details) for(auto r:verifier.runs) std::cout<<' '<<r.a<<':'<<r.b<<':'<<r.sign;
            std::cout<<'\n';
        } catch (const std::exception &e) {
            std::cout<<token<<" FALLBACK "<<e.what()<<'\n';
        }
    }
    if (std::cin.bad()) return 2;
    return 0;
}



