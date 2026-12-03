using System;
using System.Collections.Generic;

public static class CoreSix {
    const long Full=(1L<<36)-1;
    const long Left=(1L<<0)|(1L<<6)|(1L<<12)|(1L<<18)|(1L<<24)|(1L<<30);
    static long Adj(long s) {
        return ((s&~Left)>>1)|((s&~(Left<<5))<<1)|(s>>6)|((s<<6)&Full);
    }
    static bool Connected(long mask) {
        long s=mask&-mask;
        for (;;) {
            long next=s|(Adj(s)&mask);
            if(next==s)return s==mask;
            s=next;
        }
    }
    static void Grow(long h,long s,long options,long excluded,int size,Action<long> use) {
        if(size==12){use(s);return;}
        while(options!=0) {
            long x=options&-options;
            options^=x;
            Grow(h,s|x,options|(Adj(x)&h&~(s|x|excluded)),excluded,size+1,use);
            excluded|=x;
        }
    }
    static void Rooted(long h,Action<long> use) {
        long root=h&-h;
        Grow(h,root,Adj(root)&h,0,1,use);
    }
    static bool CoreMask(long s) {
        return (s&(Left<<2))!=0&&(s&(Left<<3))!=0&&(s&(63L<<12))!=0&&(s&(63L<<18))!=0;
    }
    public static void Run() {
        var good=new HashSet<long>();
        var narrow=new HashSet<long>();
        foreach(long slab in new[]{Left*7,Left*56,(1L<<18)-1,Full^((1L<<18)-1)}) {
            for(long b=slab;b!=0;b=(b-1)&slab) {
                int count=0;
                for(long z=b;z!=0;z&=z-1)count++;
                if(count!=12||!Connected(b)||!narrow.Add(b))continue;
                long h=Full^b;
                Rooted(h,a=>{
                    long c=h^a;
                    if(!Connected(c))return;
                    if((Adj(b)&c)!=0)good.Add(a);
                    if((Adj(b)&a)!=0)good.Add(c);
                });
            }
        }
        var goodTwo=new HashSet<long>();
        var misses=new List<long[]>();
        long core=0,miss=0,firstA=0,firstB=0,firstC=0;
        Rooted(Full,a=>{
            if(!CoreMask(a))return;
            long h=Full^a;
            Rooted(h,b=>{
                long c=h^b;
                if(!CoreMask(b)||!CoreMask(c)||!Connected(c))return;
                core++;
                if(!good.Contains(a)&&!good.Contains(b)&&!good.Contains(c)){
                    if(miss==0){firstA=a;firstB=b;firstC=c;}
                    misses.Add(new[]{a,b,c});
                    miss++;
                } else {
                    if((Adj(b)&c)!=0)goodTwo.Add(a);
                    if((Adj(a)&c)!=0)goodTwo.Add(b);
                    if((Adj(a)&b)!=0)goodTwo.Add(c);
                }
            });
        });
        Console.WriteLine("narrowMasks={0} usableFixedMasks={1} corePlans={2} noOneMoveExit={3}",narrow.Count,good.Count,core,miss);
        int beyondTwo=0,outerTheta=0;
        long rim=Left|(Left<<5)|63L|(63L<<30);
        foreach(var p in misses){
            if(!goodTwo.Contains(p[0])&&!goodTwo.Contains(p[1])&&!goodTwo.Contains(p[2]))beyondTwo++;
            if((p[0]&rim)!=0&&(p[1]&rim)!=0&&(p[2]&rim)!=0&&
               (Adj(p[0])&p[1])!=0&&(Adj(p[0])&p[2])!=0&&(Adj(p[1])&p[2])!=0)outerTheta++;
        }
        Console.WriteLine("distanceAboveTwo={0} outerThetaAmongMisses={1}",beyondTwo,outerTheta);
        if(miss>0){
            Console.WriteLine("masks {0} {1} {2}",firstA,firstB,firstC);
            for(int i=0;i<36;i++){
                Console.Write((firstA&(1L<<i))!=0?'A':(firstB&(1L<<i))!=0?'B':'C');
                if(i%6==5)Console.WriteLine();
            }
        }
    }
}
