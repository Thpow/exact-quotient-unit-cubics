# Common-root unit composita

## Research question

Can a compositum of unit-rich congruence fields retain the prescribed modular
root while accumulating explicit units? This directly tests whether the
unit-reservoir and congruence-selection obstructions can be separated.

## Primitive-weight lemma

Suppose `f_1,...,f_t` are integral polynomials with prescribed integer/modular
roots:

```math
f_i(m_i)\equiv0\pmod N,\qquad f_i(0)=\pm1.
```

Then each corresponding algebraic root `alpha_i` is a unit in its own field.
If `alpha_1,...,alpha_t` embed in a compositum `K`, choose a candidate
primitive element

```math
\theta=\sum_i c_i\alpha_i,\qquad c_i\in\mathbf Z,
\qquad \sum_i c_i m_i\equiv r\pmod N,
```

Modulo every prime dividing `N`, each `alpha_i` maps to its prescribed
root `m_i`, so

```math
\theta\equiv\sum_i c_i m_i\equiv r\pmod N.
```

Thus, when `theta` is primitive, its minimal polynomial is a defining
polynomial for the compositum and retains the modular root `r`. The earlier
common-root case is simply `m_i=m` and `sum_i c_i=1`. More generally, the
parents need not share the same root: any small integer solution to
`sum_i c_i m_i=r mod N` transports the reservoir to root `r`. In
particular, two parents with roots `m_1,m_2` give root `0` through the
integer weights `(m_2,-m_1)`. The
point is that congruence and unit accumulation are no longer competing:
adding independent unit fields can be transported to any modular root
satisfying the displayed integer-weight congruence.

This is a mechanism, not an asymptotic height theorem. It does not prove that
the embedded units are multiplicatively independent or that the resulting
minimal polynomial has NFS-scale height.

## Exact-quotient supply

For odd `N`, the exact-quotient unit-cubic family gives arbitrarily many
constant-term-one cubics sharing `m=2`:

```math
f_{U,k}(x)=x^3+(U-4)x^2+
 \left(4+\frac{kN-1-4U}{2}\right)x+1,
```

with `f_{U,k}(2)=kN`. Varying `U` or `k` supplies candidate fields. The
remaining issue is selecting linearly disjoint, genuinely unit-rich fields
without exploding degree and coefficient height.

## Finite degree-nine certificate

For `N=10403`, the three irreducible exact-quotient cubics

```math
x^3-24x^2+5245x+1,\qquad
x^3-23x^2+5243x+1,\qquad
x^3-22x^2+5241x+1
```

all satisfy `f_i(2)\equiv0 mod N`, and all three pairwise composita have
degree 9, indicating linear disjointness.

For the first two fields, choosing the primitive element with integer weight
vector `(2,-1)` produces the irreducible degree-9 polynomial

```math
h(x)=x^9-75x^8+78336x^7-3607778x^6+1677782382x^5-31789597396x^4
 +11495747945180x^3-85339083900482x^2+26606612272544485x+5070820780283.
```

It satisfies

```math
h(2)=5091651432127\,N,
```

and PARI reports signature `(1,4)`, hence maximum possible unit rank `4`.
Both parent root units are embedded in the compositum. See
`tools/check_common_root_unit_compositum.gp` and
`evidence/common-root-unit-compositum.json`.

## Totally real simplest-cubic strengthening

The simplest-cubic congruence is affine in its parameter, so it supplies a
stronger reservoir than generic constant-term-one cubics. For odd `N` and a
chosen root `m` with `m^2-m` invertible modulo `N`, solve

```math
m^3+a m^2-(a+3)m+1\equiv0\pmod N
```

for `a_0`. Every translated parameter `a_t=a_0+tN` gives another simplest
 cubic with the same modular root `m`. These polynomials have square
 discriminant and, when irreducible, are totally real cyclic cubics with two
 explicit unit directions each.

If two such cubic fields are linearly disjoint, their intersection is `Q`.
Their unit lattices are then independent modulo torsion: a nontrivial
relation `u_1^r u_2^s=±1` would place `u_1^r` in the intersection and force
it to be torsion. Thus each disjoint totally real cubic contributes two
independent explicit unit directions.

At `N=10403,m=2`, the parameter congruence gives `a_0=5200`. The translates
`a=5200,15603,26006` give three irreducible totally real simplest cubics,
all with `f_i(2)\equiv0 mod N`, and all pairwise composita have degree 9.
For the first two fields, primitive weight vector `(2,-1)` produces an
irreducible degree-9 polynomial of signature `(9,0)` satisfying

```math
h(2)=25314684574229\,N.
```

The two disjoint parent unit lattices therefore give four explicit
independent unit directions in a rank-8 field. See
`tools/check_simplest_unit_compositum.gp` and
`evidence/simplest-unit-compositum.json`. This is the strongest finite
structural evidence yet that root congruence and unit accumulation can be
decoupled.

For the same two simplest-cubic parents, the root-transport weights
`(2,-2)` produce another irreducible degree-9 totally real primitive
polynomial whose constant coefficient is `55409873408*N`, hence whose
modular root is `0`. This demonstrates that the reservoir can be moved to a
different prescribed modular root without solving a new unit-field
congruence.


## Consequences and obstruction

This solves the **structural compatibility** problem: one compositum can have
a prescribed modular root and contain several explicitly known units. It does
not solve the quantitative task:

1. Both toy degree-9 defining polynomials have much larger coefficients than
   an ordinary NFS polynomial.
2. Linear disjointness, unit-lattice independence, and regulator growth must
   be certified as the number of fields increases; the toy data verify the
   first two for disjoint cubic parents.
3. Degree growth is exponential in the number of independent cubics, so the
   coefficient/height ledger may overwhelm unit-rank gains.
4. The exact-quotient parent coefficients are currently N-scale unless a
   lower-height nonlinear selection mechanism is found.

The sharp remaining target is therefore a bounded-degree or bounded-height
version of this construction, or a proof that disjoint unit fields can share
a modular root at acceptable total cost.

## Status

Positive finite construction, primitive-weight mechanism, and a totally
real degree-9 unit-reservoir certificate. No improved
factoring bound, no end-to-end break, and no RSA/SHA consequence.
