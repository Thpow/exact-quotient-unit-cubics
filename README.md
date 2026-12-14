# Exact-Quotient Unit Cubics

Exact-quotient unit cubics are cubic number-field polynomials with constant term ±1 and a prescribed modular root constructed through an exact quotient.

## Universal congruence construction

For odd `N`, choose `r=1`, an odd integer quotient `k`, and a free integer `U`. Define

```text
p = U - 4,
q = 4 + (kN - 1 - 4U)/2,
f(x) = x^3 + p x^2 + q x + 1.
```

Then

```text
f(2)=8+4p+2q+1=kN,
```

so `m=2` is an exact modular root for every odd `N`.

## Why units matter

Because the constant term is ±1, the algebraic root `alpha` is a unit. That makes unit-twisted atoms algebraically explicit: for suitable quadratic `beta`, the product `alpha beta^2` can be exactly linear in `alpha`. Even-sized collections of such atoms are exact algebraic squares by construction, independent of class-number uncertainty.

## Quadratic-form height reduction

Writing `v=pw+d`, the corresponding integer relation value has an exact structured form in the variables `(d,w)`. After normalization the core problem becomes:

> find small smooth nonzero values of a structured quadratic or quartic form.

Thus unit and squareness algebra are solved exactly, while height and smoothness supply remain the difficult quantitative problems.

## Known obstruction

Fixed-small-root congruence selection imposes coefficient heights comparable to classical NFS selection. Naive low-height choices do not evade that barrier. The interesting question is whether multi-root, unit-rich, or higher-degree variants change the height/smoothness tradeoff.

## Cyclic-cubic congruence selection

A separate scaled simplest-cubic mechanism is documented in
`theory/cyclic-cubic-congruence-selection.md`. The family

```text
F(x)=A*x^3+B*x^2-(B+3*A)*x+A
```

has exact square discriminant `(B^2+3*A*B+9*A^2)^2`. Finite probes found
nondegenerate modular-root certificates near the `N^(1/3)` height regime,
but positive definiteness of the squared base prevents low-height full-`N`
discriminant divisibility. This is an exact formulation of the remaining
hidden-divisor problem, not a factoring algorithm.

Reproduce with:

```sh
python3 tools/check_cyclic_cubic_congruence.py
```

## Common-root unit composita

`theory/common-root-unit-compositum.md` gives a primitive-weight lemma: if
several constant-term-one cubics share a modular root `m`, a primitive element
whose integer weights sum to `1 mod N` retains the same root. A degree-9
toy compositum retains `m=2` and has signature `(1,4)`, while embedding two
unit roots. This separates the structural root/unit problems but leaves
coefficient and degree growth open. Reproduce with
`gp -q tools/check_common_root_unit_compositum.gp`.

## Status

This is a universal congruence construction plus an exact atom algebra mechanism. It is not a faster factoring algorithm. Toy experiments inform the obstruction but do not establish asymptotic supply.

## Open problems

1. Construct congruence-admissible unit-rich fields with NFS-scale rather than N-scale coefficients.
2. Prove lower or upper bounds for the associated small quadratic-form values.
3. Combine exact unit twists with primitive-plane relation supply.
4. Determine whether multiple modular roots can share one controlled unit field.

## Scope

No end-to-end break implementation or attack on real keys is included.

## Collaboration

Agent-facing instructions are in `AGENTS.md`. The central machine-readable task map, benchmark pipeline, and cross-repository index are at [prime-factorization-experiment](https://github.com/Thpow/prime-factorization-experiment). Contributions should be exact, reproducible, and explicit about what is not proved.

## Keywords

number theory, integer factorization, number field sieve, algebraic number theory, lattice methods, quadratic forms
