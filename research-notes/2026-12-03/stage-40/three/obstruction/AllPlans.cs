using System;
using System.IO;
using System.Collections.Generic;
using System.Numerics;
public static class AllPlans {
    const long board=(1L<<36)-1, left=1090785345L, right=left<<5;
    static long Neighbors(long s) {
        return board&(((s&~right)<<1)|((s&~left)>>1)|(s<<6)|(s>>6));
    }
    static bool Connected(long s) {
        long x=s&(-s);
        while(x!=s){long next=x|(Neighbors(x)&s);if(next==x)return false;x=next;}
        return true;
    }
    static int Interior(long m) {
        return BitOperations.PopCount((ulong)((m>>6)&m))+BitOperations.PopCount((ulong)((m>>1)&m&~right));
    }
    static void Grow(long current,long avail,long forbid,int size,long domain,Action<long> emit) {
        if(size==12){emit(current);return;}
        while(avail!=0){
            long bit=avail&(-avail);avail^=bit;
            long next=bit|current;
            Grow(next,avail|(Neighbors(bit)&domain&~(next|forbid)),forbid,size+1,domain,emit);
            forbid|=bit;
        }
    }
    public static void Run(string file) {
        if(left!=((1L<<0)|(1L<<6)|(1L<<12)|(1L<<18)|(1L<<24)|(1L<<30)))throw new Exception();
        using(var writer=new StreamWriter(file)) {
            Grow(1,Neighbors(1),0,1,board,a=>{
                long dom=board^a,bit=dom&(-dom);
                Grow(bit,Neighbors(bit)&dom,0,1,dom,b=>{
                    long c=dom^b;
                    if(Connected(c))writer.WriteLine("{0} {1} {2} {3}",60-Interior(a)-Interior(b)-Interior(c),a,b,c);
                });
            });
        }
    }
}
