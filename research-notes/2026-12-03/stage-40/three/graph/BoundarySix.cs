using System;
using System.Collections.Generic;

// All partitions of the 6x6 board with a specified interior district.
public static class BoundarySix {
    const long Full=(1L<<36)-1;
    const long Left=(1L<<0)|(1L<<6)|(1L<<12)|(1L<<18)|(1L<<24)|(1L<<30);
    const long Right=Left<<5;
    const long Rim=Left|Right|63L|(63L<<30);
    static long Neighbors(long s) {
        return ((s&~Left)>>1)|((s&~Right)<<1)|(s>>6)|((s<<6)&Full);
    }
    static bool Connected(long m) {
        long s=m&-m;
        while(true) {
            long t=s|(Neighbors(s)&m);
            if(t==s)return s==m;
            s=t;
        }
    }
    static bool Grow(long h,long s,long active,long excluded,int size,Func<long,bool> accept) {
        if(size==12) return Connected(h^s)&&accept(s);
        while(active!=0) {
            long x=active&-active;active^=x;
            long next=active|(Neighbors(x)&h&~(s|x|excluded));
            if(Grow(h,s|x,next,excluded,size+1,accept))return true;
            excluded|=x;
        }
        return false;
    }
    static bool Splits(long h,Func<long,bool> accept) {
        if(!Connected(h))return false;
        long root=h&-h;
        return Grow(h,root,Neighbors(root)&h,0,1,accept);
    }
    static Dictionary<long,bool> good=new Dictionary<long,bool>();
    static Dictionary<long,bool> thetaGood=new Dictionary<long,bool>();
    static bool Exposable(long frozen,bool theta) {
        bool val;
        var memo=theta?thetaGood:good;
        if(memo.TryGetValue(frozen,out val))return val;
        long h=Full^frozen;
        val=Splits(h,s=>(s&Rim)!=0&&((h^s)&Rim)!=0 && (!theta || ((Neighbors(s)&frozen)!=0 && (Neighbors(h^s)&frozen)!=0)));
        memo.Add(frozen,val);
        return val;
    }
    public static void Run() {
        long inner=Full^Rim;
        int connected=0,states=0,miss=0,thetaMiss=0;
        for(long p=inner;p!=0;p=(p-1)&inner) {
            int count=0;for(long x=p;x!=0;x&=x-1)count++;
            if(count!=12||!Connected(p))continue;
            connected++;
            long h=Full^p;
            Splits(h,a=>{
                long b=h^a;states++;
                if(!Exposable(a,true)&&!Exposable(b,true))thetaMiss++;
                if(!Exposable(a,false)&&!Exposable(b,false)) {
                    if(miss==0)Console.WriteLine("one-step obstruction "+p+" "+a+" "+b);
                    miss++;
                }
                return false;
            });
        }
        Console.WriteLine("6x6 connected interior masks "+connected+"; two-exposed states "+states+"; states with no one-step full exposure "+miss+"; states with no one-step outer theta "+thetaMiss+"; tested frozen masks "+good.Count);
    }
}

