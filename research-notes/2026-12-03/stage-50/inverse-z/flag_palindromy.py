"""Independent inverse-Z-only recurrence, with no ordinary KL calculation or inversion."""
from functools import cache

from flag_inverse import compositions, z_terms


@cache
def proper_flat_contribution(word):
    rank = sum(word)
    out = [0]*(rank+1)
    for k in range(len(word)):
        corank = sum(word[k:])
        # On a chain with this many arcs, the flag coefficient of |mu| is
        # (-1)^(corank + number of arcs).
        sign = (-1)**(corank + len(word)-k)
        for i, v in enumerate(inverse_kl(word[:k])):
            out[corank+i] += sign*v
    return out


@cache
def inverse_kl(word):
    if not word:
        return (1,)
    c = proper_flat_contribution(word)
    rank = sum(word)
    return tuple(c[rank-k]-c[k] for k in range((rank-1)//2+1))


if __name__ == "__main__":
    count = 0
    for rank in range(1,13):
        for word in compositions(rank):
            c = proper_flat_contribution(word)
            y = tuple(c[max(i,rank-i)] for i in range(rank+1))
            assert y == z_terms(word,True), word
            count += 1
    print("Two independent universal inverse-Z recurrences agree on",count,"flag words, ranks 1..12.")
