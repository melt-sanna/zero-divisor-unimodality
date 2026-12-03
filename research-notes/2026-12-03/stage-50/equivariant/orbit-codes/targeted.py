from all_paving import run
for h in [8,9,10,11,12]:
    for small in [(1,2),(1,3),(2,2),(2,3),(3,3),(2,4),(3,4),(1,1,2),(1,2,2)]:
        typ=[(l,1) for l in (*small,h)]
        numbers=[0]*3
        for r in range(4,min(sum(small)+h,9)):
            row=run(typ,r,True)
            if row:
                for j,v in enumerate(row):numbers[j]+=v
        print(typ,"configurations / nontrivial uniform zeros / moved positive",*numbers,flush=True)
