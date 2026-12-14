# Common-root unit composita

## Research question

Can a compositum of unit-rich congruence fields retain the prescribed modular
root while accumulating explicit units? This directly tests whether the
unit-reservoir and congruence-selection obstructions can be separated.

## Primitive-weight lemma

Suppose `f_1,...,f_t` are integral polynomials with a common integer/modular
root:

```math
f_i(m)\equiv0\pmod N,\qquad f_i(0)=\pm1.
```

Then each corresponding algebraic root `alpha_i` is a unit in its own field.
If `alpha_1,...,alpha_t` embed in a compositum `K`, choose a candidate
primitive element

```math
\theta=\sum_i c_i\alpha_i,\qquad c_i\in\mathbf Z,
\qquad \sum_i c_i\equiv1\pmod N.
```

Modulo every prime dividing `N`, each `alpha_i` maps to `m`, so

```math
\theta\equiv\sum_i c_i m\equiv m\pmod N.
```

Thus, when `theta` is primitive, its minimal polynomial is a defining
polynomial for the compositum and retains the same modular root `m`. The
point is that congruence and unit accumulation are no longer competing:
adding independent unit fields does not move the root, provided the primitive
weights are chosen to sum to `1`.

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

## Consequences and obstruction

This solves the **structural compatibility** problem: one compositum can have
a prescribed modular root and contain several explicitly known units. It does
not solve the quantitative task:

1. The toy degree-9 defining polynomial has much larger coefficients than an
   ordinary NFS polynomial.
2. Pairwise/triple disjointness, unit independence, and regulator growth must
   be certified as the number of fields increases.
3. Degree growth is exponential in the number of independent cubics, so the
   coefficient/height ledger may overwhelm unit-rank gains.
4. The exact-quotient parent coefficients are currently N-scale unless a
   lower-height nonlinear selection mechanism is found.

The sharp remaining target is therefore a bounded-degree or bounded-height
version of this construction, or a proof that disjoint unit fields can share
a modular root at acceptable total cost.

## Status

Positive finite construction and primitive-weight mechanism. No improved
factoring bound, no end-to-end break, and no RSA/SHA consequence.
