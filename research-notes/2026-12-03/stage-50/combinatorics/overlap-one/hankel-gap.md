For fixed a,b and moment index r the moment m_r=N(r+1) is a polynomial
in the endpoint gap g of degree (a+b)r. Its leading coefficient is
(r!)^(a+b)/(a! b!)^r.

Indeed at attachment j=1,...,r the old chain union has n=1+j(a+b+g)
vertices. Let t count vertices above the last shared vertex and let i
be the number of these vertices put below the next shared vertex. The
new t is t'=t-i+b. Interleaving below, between and above the two joints gives
C(n-1-t+a,a) C(i+g-1,i) C(t',b).
Initially t=b; finally t>=b. Hence sum i <= rb, with equality iff t_final=b.
The first factors contribute leading coefficient (r!)^a/(a!)^r.
The other factors at maximal degree contribute the product of C(t',b)/i!,
and C(t',b)/i! = (t'!/t!)/b! * C(t,i).
After telescoping, summing products of C(t,i) counts labeled particle
histories: b particles appear before each step, and each must be removed by
step r. The cohort arriving before step j can individually be removed
at any of r-j+1 steps, giving (r!)^b histories. The final b particles
arrive after the last step and are excluded from this count.

Thus rescaling by [g^(a+b)/(a!b!)]^r yields limiting moments (r!)^(a+b),
the moments of a product of a+b independent unit exponentials. Its strictly
positive density on (0,infinity) makes every fixed leading ordinary and
shifted Hankel determinant strictly positive. For fixed a,b, any proposed
fixed-size minor obstruction therefore disappears for sufficiently large g.
This does not establish a threshold uniform in minor size.
