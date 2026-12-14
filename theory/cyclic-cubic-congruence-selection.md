# Cyclic-cubic congruence selection and the square-discriminant barrier

## Research question

Can the simplest/cyclic cubic family combine nonlinear congruence selection
with its square discriminant in a way that amplifies hidden discriminant
divisibility into equation-order-index divisibility or a direct factor gcd?

## Scaled family and exact discriminant

Use the scaled simplest-cubic family

```math
F_{A,B}(x)=A x^3+B x^2-(B+3A)x+A.
```

It is the simplest-cubic family after denominator clearing. Its discriminant
has the exact square form

```math
\operatorname{disc}(F_{A,B})=(B^2+3AB+9A^2)^2.
```

Consequently any hidden prime dividing the positive-definite base form

```math
D_0(A,B)=B^2+3AB+9A^2
```

appears to even valuation in the polynomial discriminant. For ordinary cubic
index behavior this is exactly the kind of amplification missing from the
first-power critical-defect family: even discriminant valuation can interact
with Dedekind/index criteria rather than leaving only `N | disc(F)`.

## Finite nonlinear-congruence evidence

The root congruence is

```math
A(m^3-3m+1)+B(m^2-m)\equiv0\pmod N.
```

For fixed `m` this is a rank-two modular linear congruence in `(A,B)`, and a
two-dimensional lattice reduction gives short coefficient vectors. Scanning
`m` with that reduction found primitive, irreducible, nonzero-quotient
certificates summarized in `evidence/cyclic-cubic-congruence-selection.json`:

| bits | `N` | `A` | `B` | `m` | max-height exponent |
|---:|---:|---:|---:|---:|---:|
| 40 | 1000036000099 | 169 | -3164 | 1815 | 0.292 |
| 47 | 100000980001501 | -53270 | 61349 | 4545 | 0.342 |
| 54 | 10000004400000259 | -100499 | 32839 | 295781 | 0.342 |

These exponents count `max(|A|,|B|,|m|)` against `N`. They are finite
existence data only: the scan is deliberately enumerative and is not a
selection algorithm. They do, however, show that the cyclic constraint does
not visibly force the fixed-root `N^{1/2}` coefficient scale at these sizes.
This makes the family a useful testbed for nonlinear polynomial selection
with additional field structure.

## Positive-definite square barrier

The square-discriminant mechanism does **not** combine for free with those
small heights. The base form `D_0` is positive definite. Indeed its Hessian
in variables `(B,A)` has positive eigenvalues, so `D_0` is within explicit
constants of `A^2+B^2`; in particular there is no indefinite cancellation.
If `A,B` have nonlinear height substantially below `N^{1/2}`, then nonzero
`D_0` is smaller than `N` and therefore cannot be divisible by `N`. Thus
full-modulus discriminant divisibility forces coefficient height near the
fixed-root `N^{1/2}` barrier. This is a sharper obstruction than the generic
counting argument: cyclic-cubic squareness amplifies valuations, but the
positive definite square base itself blocks low-height full ramification.

In the finite certificates above, `gcd(D_0,N)=1`; the root congruence alone
did not produce hidden discriminant divisibility.

## Elimination to a sixth-root hidden-divisor equation

The joint root-plus-discriminant conditions collapse more strongly than the
coefficient formulation suggests. Modulo a nondegenerate prime `p`, set
`r=B/A`. Then

```math
r^2+3r+9=0,\qquad m^3+r m^2-(r+3)m+1=0.
```

Eliminating `r` gives

```math
(m^2-m+1)^3=0.
```

Thus every nondegenerate common root/discriminant configuration forces
`m` to be a primitive sixth root modulo `p`. Conversely, choosing
`B=-3Am` gives the exact identities

```math
D_0(A,-3Am)=9A^2(m^2-m+1),
```

```math
F_{A,-3Am}(m)=-A(2m-1)(m^2-m+1).
```

So the entire asymmetric cyclic-cubic construction reduces to

```text
find m such that gcd(m^2-m+1,N) is a proper factor of N.
```

This connects the mechanism to classical cyclotomic factorization methods
(for `Phi_6(m)=m^2-m+1`). It also explains the `p=1 mod 3` locality: the
required roots exist only when `p` contains sixth roots of unity. The
reduction is elegant but does not solve the hidden root problem; finding a
proper cyclotomic gcd remains the hard computational core.

## Asymmetric refinement

The positive-definite barrier is weaker for the direct asymmetric objective.
At height `H\approx N^{1/3}`, typical nonzero `D_0` has size about
`N^{2/3}`, large enough to be divisible by one balanced hidden prime
`p\approx N^{1/2}` even though it cannot be divisible by `N`. Counting alone
suggests roughly `H^2/p\approx N^{1/6}` coefficient pairs for which `p | D_0`.
If exactly one hidden prime divides `D_0`, then

```math
\gcd(D_0,N)
```

already factors `N`; no sieving or index computation is needed. Thus the
cyclic-cubic mechanism reduces to a precise hidden-divisor problem for a
small positive-definite binary quadratic form:

```text
find small nonzero (A,B) such that exactly one hidden prime factor of N
divides B^2+3AB+9A^2.
```

This is formulation-level progress, not an algorithm. Random trials still
cost about `p`, and no small-root or lattice method is presently known here
that beats known factoring bounds. The local congruence structure of the
cyclic family may nevertheless provide more structure than a generic dense
hidden-divisor polynomial.

## Consequences for the research program

1. Cyclic cubics remain attractive because units are explicit, totally
   positive units are squares, and the discriminant is exactly square.
2. They cannot provide low-height full discriminant divisibility because
   the squared base is positive definite.
3. The asymmetric one-prime formulation survives and is sharply separated
   from full-index NFS polynomial selection.
4. To evade the positive-definite barrier for both primes, a squared
   discriminant factor must instead be indefinite or high-degree with
   cancellation—precisely the role played by critical-value factors such as
   `A+27M^4` in the power-critical family.

No complexity theorem, complete factoring improvement, RSA consequence, or
SHA-256 consequence follows.
