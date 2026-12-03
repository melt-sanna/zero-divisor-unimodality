"""Integer coefficient certificate for every one-preferred-transition K4 signature."""
from collections import Counter
from itertools import product

ONE={0:1}
SETTINGS=list(product(range(3),repeat=4))


def plus(p,q,scale=1):
    out=p.copy()
    for monomial,coefficient in q.items():
        out[monomial]=out.get(monomial,0)+scale*coefficient
    return {m:c for m,c in out.items() if c}


def times(p,q):
    out=Counter()
    for m,a in p.items():
        for n,b in q.items():
            # Base-16 packed exponents. No individual variable degree exceeds two.
            out[m+n]+=a*b
    return dict(out)


def terminal_channel(setting):
    # Port 0 leads to the terminal; ports 1,2,3 lead to neighbors in label order.
    ends=[]
    steps=0
    neighbors=[[u for u in range(4) if u!=v] for v in range(4)]
    for start in range(4):
        if start in ends:
            continue
        v=start
        port=0
        while True:
            steps+=1
            exit_port=port^(1+setting[v])
            if exit_port==0:
                break
            w=neighbors[v][exit_port-1]
            port=1+neighbors[w].index(v)
            v=w
        ends.extend((start,v))
    # There are exactly eight local pairs across four vertices.
    return ends[1]-1 if steps==8 else None


def main():
    channels={s:terminal_channel(s) for s in SETTINGS}
    totals=Counter(channels.values())
    assert totals[0]==totals[1]==totals[2] and sum(totals.values())==81
    # k_i=1+x_i with independent nonnegative x_i.
    weights=[ONE]
    for i in range(4):
        weights += [times(p,{0:1,16**i:1}) for p in weights]
    certified=Counter()

    for default in SETTINGS:
        h=[{}, {}, {}]
        for row,ch in channels.items():
            if ch is not None:
                mask=sum(2**i for i in range(4) if row[i]==default[i])
                h[ch]=plus(h[ch],weights[mask])
        for j in range(3):
            c=h[j]
            a,b=(h[i] for i in range(3) if i!=j)
            flags=[]
            for l,r in ((a,b),(b,a)):
                witness=plus(times(c,c),times(l,plus(r,c,-1)),-1)
                assert witness[0]==totals[0]**2
                flags.append(all(v>=0 for v in witness.values()))
            assert any(flags),(default,j)
            certified[sum(flags)]+=1
    assert sum(certified.values())==243
    print('unweighted macro settings by channel',dict(totals))
    print('certified default/channel pairs',sum(certified.values()),
          'one positive orientation',certified[1],'both',certified[2],
          'constant in every certificate',totals[0]**2)


if __name__=='__main__':
    main()

