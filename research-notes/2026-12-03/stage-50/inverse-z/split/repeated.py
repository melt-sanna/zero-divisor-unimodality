from certificate import test
for r in range(2,13):
    one=[a for a in range(1,r) if not test(r,a,0,"one")]
    pairs=[(a,b) for a in range(1,r) for b in range((r+1)//2,r) if a+b>=r]
    bad=[(a,b) for a,b in pairs if not test(r,a,b,"many")]
    print(f"rank {r}, one-cap choices {r-1}, failed {one}; repeated-block rank pairs {len(pairs)}, failed {bad}",flush=True)
