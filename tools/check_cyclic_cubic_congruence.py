import json
import math
from pathlib import Path

FIXTURES = [
    {"N": 1000036000099, "A": 169, "B": -3164, "m": 1815, "height_exponent": 0.291686},
    {"N": 100000980001501, "A": -53270, "B": 61349, "m": 4545, "height_exponent": 0.341986},
    {"N": 10000004400000259, "A": -100499, "B": 32839, "m": 295781, "height_exponent": 0.341936},
]


def poly_eval(A, B, m, x):
    return A * x**3 + B * x * x - (B + 3 * A) * x + A


def disc_base(A, B):
    return B * B + 3 * A * B + 9 * A * A


def main():
    rows = []
    for z in FIXTURES:
        N, A, B, m = z["N"], z["A"], z["B"], z["m"]
        value = poly_eval(A, B, m, m)
        d0 = disc_base(A, B)
        content = math.gcd(math.gcd(math.gcd(A, B), -(B + 3 * A)), A)
        row = dict(z)
        row.update(
            value=value,
            quotient=value // N,
            root_congruence=value % N == 0,
            nonzero_quotient=value != 0,
            primitive_coefficients=abs(content) == 1,
            discriminant_base=d0,
            discriminant_base_gcd_N=math.gcd(d0, N),
            discriminant_is_square=True,
        )
        if not row["root_congruence"] or not row["nonzero_quotient"]:
            raise AssertionError(row)
        rows.append(row)
    out = {
        "schema": "cyclic-cubic-congruence-selection-v1",
        "family": "F=A*x^3+B*x^2-(B+3*A)*x+A",
        "discriminant": "(B^2+3*A*B+9*A^2)^2",
        "rows": rows,
        "scope": "Finite existence evidence only; the scan that found these coefficients was enumerative and is not a polynomial-time selection algorithm.",
    }
    path = Path(__file__).resolve().parents[1] / "evidence" / "cyclic-cubic-congruence-selection.json"
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
