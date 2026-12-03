# Independent marks give a log-concave cycle histogram

For every b and independent marking probabilities p_i, let T be the number of marks, and let

    G(x)=E[T!/b! * product_{i=T}^{b-1}(x+i)].

Then its ordinary coefficient sequence is log-concave with interval support. In particular multiplying by the unsigned cycle enumerator of a uniform permutation of any size preserves log-concavity. Together with the two-feedback-vertex conditional enumeration and Poisson-binomial law for T, this proves log-concavity for that graph class.

Here is a coefficientwise certificate, using just polynomials in two variables. Assume p_i<1 by continuity and set z_i=p_i/(1-p_i). Ignore a positive normalization and write F(x)=sum_{S} z_S |S|! product_{i=|S|}^{b-1}(x+i). For a symmetric polynomial K(x,y), call its rows centrally increasing if, in each homogeneous degree, coefficients weakly increase from the edge to the center. Equivalently the coefficient of \(x^u y^v\) in \((x-y)K\) is nonnegative whenever \(u>v\ge0\). The coefficient at \(u=k+1,v=k\) for \(K=F(x)F(y)\) is exactly the log-concavity difference at \(k\).

Fix a monomial of the z variables in F(x)F(y). Suppose it contains d doubled variables and h singleton variables. The others have exponent zero. Put m=d+h and define P_r(x)=product_{i=m-r}^{m-1}(x+i), 0<=r<=h+1. The monomial's coefficient is Q(x)Q(y) S(x,y) with Q(x)=product_{i=m}^{b-1}(x+i) and

    S=sum_{r=0}^h W_r P_r(x)P_{h-r}(y),
    W_r=C(h,r)(d+r)!(d+h-r)!.

These symmetric weights decrease away from the center, since W_r/W_{r-1}=(h-r+1)(d+r)/(r(d+h-r+1)).

For 0<=s<r<=h, P_r(x)P_s(y)-P_s(x)P_r(y) has nonnegative coefficients at x^u y^v for u>v. Indeed P_s has log-concave coefficients with interval support, being a product of nonnegative linear factors. For each l>=0 the ratio ordering gives [x^{u-l}]P_s [x^v]P_s >= [x^{v-l}]P_s [x^u]P_s (extend coefficients by zero). Average these inequalities with the nonnegative coefficients of P_r/P_s. This proves the needed order also when some coefficients vanish.

Now write E_{r,s}=P_r(x)P_s(y)-P_s(x)P_r(y). Using xP_r=P_{r+1}-(m-r-1)P_r and grouping reflections gives

    (x-y)S = W_h E_{h+1,0}
      + sum_{(h+1)/2 < r <= h} (W_{r-1}-W_r) E_{r,h+1-r}
      + sum_{h/2 < r <= h} (2r-h) W_r E_{r,h-r}.

All interior terms have the required sign by the ordering just proved. The boundary E_{h+1,0} is a difference of univariate polynomials and hence contributes zero at u>v>=1. For v=0 the coefficient in (x-y)S is [x^{u-1}y^0]S>=0 directly, including when d=0 and P_{h+1} contains x-1. This proves centrally increasing rows for S.

Multiplication by (x+c)(y+c)=xy+c(x+y)+c² preserves centrally increasing rows for c>=0: xy shifts each row symmetrically, while x+y convolves each row with (1,1), preserving symmetry and unimodality. Therefore Q(x)Q(y)S has centrally increasing rows also. Summing over the odds monomials proves the desired log-concavity. Deterministic markings follow by limits. The support of each nonconditioned mixture is an interval because the conditional supports are intervals, all containing degree one except for a possibly constant term when T=b, adjacent to degree one. Multiplication by a rising factorial is a succession of multiplications by nonnegative linear factors and preserves ordinary log-concavity with interval support.

This is not a real-rootedness proof: when b=2 and both marking probabilities equal 1/2, G(x)=(x²+3x+4)/8. The finite script mark_coefficients.py independently checks every polarized coefficient for b<=34.
