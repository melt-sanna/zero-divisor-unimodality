using System;
using System.IO;
public static class ShortStates {
    static int n,k,bound;
    static int[] colors,counts;
    static long[] masks;
    static StreamWriter output;
    static long left,right;
    static bool Connected(long m) {
        long s=m&(-m);
        while(true) {
            long next=s|(m&(((s&~right)<<1)|((s&~left)>>1)|(s<<n)|(s>>n)));
            if(next==s)return s==m;
            s=next;
        }
    }
    static void Visit(int p,int largest,int cost) {
        if(p==n*n) {
            if(Connected(masks[0])&&Connected(masks[1])&&Connected(masks[2]))
                output.WriteLine("{0} {1} {2} {3}",cost,masks[0],masks[1],masks[2]);
            return;
        }
        int above=p>=n?colors[p-n]:-1, before=p%n>0?colors[p-1]:-1;
        long bit=1L<<p;
        for(int j=0;j<3&&j<=largest+1;j++) {
            if(counts[j]>=k)continue;
            int next=cost+(above>=0&&above!=j?1:0)+(before>=0&&before!=j?1:0);
            if(next>bound)continue;
            colors[p]=j;counts[j]++;masks[j]|=bit;
            Visit(p+1,Math.Max(j,largest),next);
            counts[j]--;masks[j]^=bit;
        }
    }
    public static void Run(string dest,int b) {
        n=6;k=12;bound=b;colors=new int[n*n];counts=new int[3];masks=new long[3];
        left=0;for(int j=0;j<n;j++)left|=1L<<(n*j);
        right=left<<(n-1);
        using(output=new StreamWriter(dest))Visit(0,-1,0);
    }
}
