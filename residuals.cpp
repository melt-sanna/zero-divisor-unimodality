/*
  Enumerate moduli up to an inclusive upper limit (at most 2^34-1) still
  requiring a certificate after CUTOFF.md, the named small-factor families
  and the large-prime CRT lemma. Output one decimal modulus per line.
  Build: c++ -O3 -std=c++17 residuals.cpp -o residuals
  Run:   residuals 17179869183 residuals.txt
  Small-factor exclusions: primes, p², pq (CUTOFF.md §3); p³ and
  p²q with p<q (Rather, arXiv:2606.04789, §§2–3); three distinct
  primes (Omega Institute, Rather 2026 zero-divisor problem one, SOURCES.md).
  Integer shape enumeration is unique by the fundamental theorem of arithmetic.
  Eleven distinct primes already have product at least 200560490130 > 2^34.
  Add --include-three to use only the elementary exclusions of order at most two.
  A new output filename is required. Use --direct for independent traversal
  by trial factorization on small bounds (up to 1,000,000).
*/
#if __has_include(<stdio.h>)
#include <stdio.h>
#else
// Minimal C runtime declarations for the Lean 4.19 Windows clang distribution.
extern "C" { struct FILE; FILE *fopen(const char*,const char*);
int fclose(FILE*); int fprintf(FILE*,const char*,...); int printf(const char*,...); }
#endif

using U = unsigned long long;
constexpr int maxFactors = 10;
constexpr U fullLimit = (1ULL << 34) - 1;
constexpr int sieveLimit = 227024; // 227024^2 > 3*2^34
constexpr int divisorCapacity = 4096;

struct Factor { int prime, exponent; };
struct Divisor { U value, phi; int omega; };
static Factor factors[maxFactors];
static int exponents[maxFactors];
static bool composite[sieveLimit+1];
static int primes[sieveLimit], primeCount;
static U limit, leaves, survivors, shapes, outputBytes;
static U oddComplement, oddNeighborhood, orientedNeighborhood;
static bool failed, includeThree;
static FILE *out;

static U minU(U a,U b){return a<b?a:b;}
static U maxU(U a,U b){return a>b?a:b;}
static U ceilLog2(U n) {
    U bits=0;
    for (--n;n;n>>=1) ++bits;
    return bits;
}
static void sieve() {
    for (int i=2;i<=sieveLimit;++i) {
        if(composite[i]) continue;
        primes[primeCount++]=i;
        if(i<=sieveLimit/i)
            for(int j=i*i;j<=sieveLimit;j+=i) composite[j]=true;
    }
}
// Large-prime CRT exclusion. For n=mP, P prime, P≥3m and m≥2, let U
// consist of nonzero zero-divisors with a nonzero coordinate modulo P.
// Products of any two members stay nonzero modulo P. The other B=m-1
// vertices each exclude the P-1 vertices of U with second coordinate 0.
// For outside independent S of size s>0, let d be the number of excluded
// vertices in U, L=|U|, r=L-d. Its contribution is x^s(1+x)^r, while
// S empty contributes (1+x)^L. Hence d≥3B+2. Write
// D_t(k)=binom(t,k)-binom(t,k-1), with out-of-range coefficients zero.
// At 2k≤L, Vandermonde expresses D_L(k) as Σ_i binom(d,i)D_r(k-i).
// A negative D_r(k-i) pairs with its positive mirror at i'=2k-r-1-i;
// i<i'≤d-i-1, so each pair contributes nonnegatively. If i=s is
// negative, this pair alone contributes at least
// [binom(d,s+1)-binom(d,s)]·[-D_r(k-s)] ≥ binom(d,s)·[-D_r(k-s)].
// Summing the relative losses over S costs at most
// Σ_{s≥1} binom(B,s)/binom(3B+2,s) ≤ Σ_{s≥1}(1/3)^s < 1.
// Above the central rank, r+2s≤L, so each shifted binomial has
// nonpositive differences when 2k≥L+1. This proves unimodality.
static bool coveredShape(int length) {
    if(includeThree) {
        int total=0;
        for(int j=0;j<length;++j) total+=exponents[j];
        return total<=2;
    }
    if(length==1) return exponents[0]<=3; // prime, p², p³
    if(length==2 && exponents[1]==1 && exponents[0]<=2) return true;
    return length==3 && exponents[0]==1 && exponents[1]==1 && exponents[2]==1;
}
// φ(g) increases weakly under divisibility. Set F(g)=φ(n/g)/φ(g),
// which decreases weakly under divisibility and satisfies F(n/g)=1/F(g).
// Select all proper nontrivial gcd classes with F(g)>1, and those with
// F(g)=1 and g<sqrt(n). Two selected g,h cannot satisfy n|gh: this
// would imply F(h)≤F(n/g)=1/F(g); in the tied case gh<n. Thus their
// union, including all vertices in each class, is independent. For square
// n add ONE vertex of gcd sqrt(n): its possible neighbors have gcd a
// multiple of sqrt(n), hence F≤1 and gcd≥sqrt(n). Only a constructive
// lower bound is used; maximality is unnecessary.
static int buildDivisors(int length,Divisor* list) {
    list[0]={1,1,0}; int count=1;
    for(int i=0;i<length;++i) {
        const int p=factors[i].prime, e=factors[i].exponent;
        if(count>divisorCapacity/(e+1)){ failed=true; return 0; }
        U power=1;
        for(int j=1;j<=e;++j) {
            const U previous=power;
            power*=p;
            for(int k=0;k<count;++k)
                list[j*count+k]={list[k].value*power,list[k].phi*previous*(p-1),list[k].omega+j};
        }
        count*=e+1;
    }
    return count;
}
static bool oriented(const Divisor &g,const Divisor &partner) {
    return g.phi<partner.phi || (g.phi==partner.phi && g.value<partner.value);
}
static U constructedSize(const Divisor* list,int count) {
    U size=0;
    // Mixed-radix order: the complementary divisor occupies count-1-i.
    for(int i=1;i<count-1;++i) {
        const Divisor g=list[i], partner=list[count-1-i];
        if(oriented(g,partner))
            size+=partner.phi;
        if(g.value==partner.value) ++size;
    }
    return size;
}
// Every independent U with B outside vertices and min outside degree into U
// at least 3B+2 satisfies the same smoothing argument above. We test two
// explicit independent unions of whole gcd classes. In the odd-Ω variant,
// μ=Ω(n)=2h+1, classes with 1≤Ω(g)≤h cannot annihilate each other.
static bool smooth(U n,const Divisor *list,int count,bool oddRank) {
    const int mu=list[count-1].omega;
    if(oddRank && (mu<3 || mu%2==0))return false;
    bool inside[divisorCapacity];
    U outside=0, minComplement=n;
    for(int i=1;i<count-1;++i) {
        const Divisor g=list[i],partner=list[count-1-i];
        inside[i]=oddRank ? g.omega<=mu/2 : oriented(g,partner);
        if(!inside[i]) {
            outside+=partner.phi;
            // Complementary class n/g is in U for odd rank; self-paired
            // and tied oriented classes need the explicit adjacency test.
            if(g.phi<minComplement)minComplement=g.phi;
        }
    }
    const U threshold=3*outside+2;
    if(oddRank && minComplement>=threshold){++oddComplement;return true;}
    for(int i=1;i<count-1;++i) {
        if(inside[i])continue;
        const U need=list[count-1-i].value; // n/g
        U neighbors=0;
        for(int j=1;j<count-1;++j) {
            if(inside[j] && list[j].value%need==0)
                neighbors+=list[count-1-j].phi;
            if(neighbors>=threshold)break;
        }
        if(neighbors<threshold)return false;
    }
    if(oddRank)++oddNeighborhood;else ++orientedNeighborhood;
    return true;
}
static bool enough(U independent,U n,U H) {
    if(H<50 || independent<144*H*H) return false;
    // independent²≥576n without overflow; 576n fits in 64 bits.
    return independent>0 && independent >= (576*n+independent-1)/independent;
}
static void checkLeaf(U n,int length,U divisorCount) {
    ++leaves;
    const U p=factors[0].prime, q=factors[length-1].prime;
    if(factors[length-1].exponent==1 && q>=3*(n/q)) return;
    const U H=divisorCount+3*ceilLog2(n)+12;
    // Multiples of p not divisible by q (q different from p), or
    // multiples of exact valuation one in a prime power of exponent ≥3.
    const U simple=n/p-n/p/q;
    if(enough(simple,n,H))return;
    Divisor list[divisorCapacity];
    const int count=buildDivisors(length,list);
    if(!count)return;
    if(enough(constructedSize(list,count),n,H) || smooth(n,list,count,true) ||
       smooth(n,list,count,false))return;
    const int added=fprintf(out,"%llu\n",n);
    if(added<0) failed=true;
    else outputBytes+=added;
    ++survivors;
}
// All remaining shapes have Ω(n)≥3, so α≥n/(2p). If n≥288p H²
// and n≥2304p², both size hypotheses hold. For n≥2^13, H≥50;
// retain smaller n unconditionally here. Re-annexing an upper bound for
// H at a smaller endpoint cannot remove any actual residual modulus.
static U shapeCap(U upper,U p,U divisorCount) {
    while(true) {
        const U H=divisorCount+3*ceilLog2(upper)+12;
        const U next=minU(upper,maxU(8192,maxU(288*p*H*H,2304*p*p)));
        if(next==upper)return upper;
        upper=next;
    }
}
// Return the product with p^e if it stays under upper, or zero otherwise.
static U multiplyPower(U base,U p,int e,U upper) {
    for(int i=0;i<e;++i){if(base>upper/p)return 0;base*=p;}
    return base;
}
static void assignPrimes(int pos,int start,int length,U prefix,U upper,U divisorCount) {
    for(int i=start;i+length-pos<=primeCount;++i) {
        const U p=primes[i];
        const U lower=multiplyPower(prefix,p,exponents[pos],upper);
        if(!lower)break;
        U least=lower;
        for(int j=pos+1;j<length && least;++j)
            least=multiplyPower(least,primes[i+j-pos],exponents[j],upper);
        if(!least)break; // all larger prime choices give larger products
        const U cap=pos==0?shapeCap(upper,p,divisorCount):upper;
        if(least>cap)continue; // cap may increase with p
        factors[pos]={int(p),exponents[pos]};
        if(pos+1<length) assignPrimes(pos+1,i+1,length,lower,cap,divisorCount);
        else {
            // For fixed prefix m, largest prime of exponent one is
            // already covered by CRT once P≥3m.
            if(pos>0 && exponents[pos]==1 && p>=3*prefix)break;
            checkLeaf(lower,length,divisorCount);
        }
    }
}
static void enumerateShapes(int length,U least,U divisorCount) {
    if(length>0 && !coveredShape(length)) {
        ++shapes;
        assignPrimes(0,0,length,1,limit,divisorCount);
    }
    if(length==maxFactors)return;
    const U p=primes[length];
    for(int e=1;least<=limit/p;++e) {
        least*=p;
        exponents[length]=e;
        enumerateShapes(length+1,least,divisorCount*(e+1));
    }
}
static void directCheck() {
    for(U n=2;n<=limit;++n) {
        U m=n,divisorCount=1;int length=0;
        for(int j=0;U(primes[j])*primes[j]<=m;++j) {
            const int p=primes[j];int e=0;
            while(m%p==0){m/=p;++e;}
            if(e){exponents[length]=e;factors[length++]={p,e};divisorCount*=e+1;}
        }
        if(m>1){exponents[length]=1;factors[length++]={int(m),1};divisorCount*=2;}
        if(!coveredShape(length))checkLeaf(n,length,divisorCount);
    }
}
static bool strEq(const char*a,const char*b) {
    while(*a && *a==*b){++a;++b;}
    return *a==*b;
}
int main(int argc,char**argv) {
    if(argc<3 || argc>5){printf("usage: residuals LIMIT NEW_OUTPUT [--direct] [--include-three]\n");return 2;}
    bool direct=false;
    for(int j=3;j<argc;++j) {
        if(!direct && strEq(argv[j],"--direct")) direct=true;
        else if(!includeThree && strEq(argv[j],"--include-three")) includeThree=true;
        else return 2;
    }
    for(const char*s=argv[1];*s;++s) {
        if(*s<'0'||*s>'9'||limit>fullLimit/10+1)return 2;
        limit=10*limit+(*s-'0');
    }
    if(limit<2 || limit>fullLimit || (direct && limit>1000000))return 2;
    if(FILE* exists=fopen(argv[2],"rb")){fclose(exists);printf("Output exists\n");return 2;}
    out=fopen(argv[2],"wb");if(!out)return 2;
    sieve();
    if(direct)directCheck();else enumerateShapes(0,1,1);
    if(fclose(out)!=0)failed=true;
    printf("limit=%llu shapes=%llu leaves=%llu residual=%llu bytes=%llu failed=%d\n",
           limit,shapes,leaves,survivors,outputBytes,int(failed));
    printf("odd_complement=%llu odd_extra_neighbors=%llu oriented_extra=%llu\n",
           oddComplement,oddNeighborhood,orientedNeighborhood);
    return failed?1:0;
}



