"""Verify both prism closures in the finite range of the all-n proof."""


def advance(row, base, slope=1):
    return [base*a + slope*b for a,b in zip(row+[0],[0]+row)]


def get(row, k):
    return row[k] if 0 <= k < len(row) else 0


def run():
    lead = six = two = [1]
    for n in range(1,512):
        lead = advance(lead,6,3)
        six = advance(six,6)
        two = advance(two,2)
        for sign in (-1,1):
            coeff = []
            for k in range(n+3):
                v = 2*(get(lead,k)-get(six,k))
                v += get(six,k-1)-sign*get(two,k-1)
                v += get(six,k-2)+sign*get(two,k-2)
                assert v >= 0 and v % 2 == 0
                coeff.append(v//2)
            assert sum(coeff) == 9**n
            i = coeff.index(max(coeff))
            assert coeff[:i+1] == sorted(coeff[:i+1])
            assert coeff[i:] == sorted(coeff[i:],reverse=True)
    assert 3**64 > 440*521**3
    print("Both rail closures unimodal at every n from 1 to 511.")


if __name__ == "__main__":
    run()
