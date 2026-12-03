from wreath import run
for b,maximum in [(3,8),(4,5),(5,4),(6,3),(7,3)]:
    for n in range(2,maximum+1):
        run(b,n,range(2,b))
