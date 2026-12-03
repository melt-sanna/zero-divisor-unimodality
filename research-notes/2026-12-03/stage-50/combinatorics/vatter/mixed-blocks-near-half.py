"""Exact checks of the explicit near-half criterion and the sharper cutoff."""
from structural_check import compositions,ranks,unimodal


def main():
    checked=boundary=0
    for total in range(4,17):
        for w in compositions(total):
            n=len(w)
            if n<4:
                continue
            h,k=sorted(w,reverse=True)[:2]
            s=total-h-k
            if h+k<s+n-3:
                continue
            f=ranks(w)
            left=(total+1)//2
            right=(total+n)//2
            assert all(f[j]-2*f[j-1]+f[j-2]<=0 for j in range(left+2,right+1))
            assert unimodal(f)
            checked+=1
            boundary+=h+k==s+n-3
    print('criterion checks:',checked,'on threshold:',boundary)


if __name__=='__main__':
    main()
