# The first failures of Sylvester's 1879 cubic-form prediction

Research note, 16 December 2026 · [PDF](sylvester-cubic-first-failures.pdf) · [LaTeX source](sylvester-cubic-first-failures.tex)

**Draft. The arguments have not been peer reviewed, and historical priority is unverified.**

## Credit

The prediction is J. J. Sylvester's, from *On certain ternary cubic-form equations* (1879). The facts about the cubic field used here are collected in E. S. Selmer, *Acta Mathematica* 85 (1951). The counting background is C. L. Stewart and S. Y. Xiao's theorem on values of binary forms. This note settles the examples Sylvester singled out.

## The question in plain words

Sylvester looked at the expression F(x, y) = x³ − 3xy² + y³ for whole numbers x and y. He noticed that for small primes n that leave remainder 1 or 17 on division by 18, either n or 3n is always one of its values, and he suggested a similar pattern for squares and products of such primes. In a footnote he named 557, 593 and 53² as cases where he could not find a value.

![Which eligible primes up to 1000 are reached](figures/fig1_eligible_primes.png)

## What was found

- **The first failures are proved.** 557 is the first eligible prime where neither n nor 3n is a value of F. 53² is the first failing square, and 19 · 197 is the first failing product of two different eligible primes.
- **A finite certificate.** Any solution would factor in the ring Z[θ] with θ³ − 3θ + 1 = 0. Units of that ring repeat with period 72 modulo M = 9 · 19 · 37 · 73, and checking all 72 × 72 unit exponents in each of 26 cases rules every solution out.
- **No congruence can see it.** Each excluded value is solvable modulo every whole number, so testing the original equation modulo any integer cannot prove these failures. The factorization is what does the work.
- **Failures up to 1000.** Of the 56 eligible primes up to 1000, exactly six fail: 557, 593, 647, 773, 881 and 991.
- **A uniform bound.** At most X^(2/3+ε) numbers n up to X have 3^e n^k as a value of F with coprime inputs, for e = 0 or 1, uniformly in k up to any fixed power of log X.

![The curve F = 19 passes through integer points; F = 557 does not](figures/fig2_curves.png)

### How a "no" is proved

Showing that something is a value of F only needs one example. Showing that it is never a value needs an argument that covers infinitely many pairs (x, y) at once. Here is how that infinite search is cut down to a finite one.

```mermaid
flowchart TD
  A["Suppose F(x, y) = 557"] --> B["Then x − θy has 'size' (norm) 557<br/>in the number system Z[θ], θ³ − 3θ + 1 = 0"]
  B --> C["Every element of size 557 is a fixed<br/>element times a unit: ± θ^a (θ − 1)^b"]
  C --> D["x − θy has no θ² part,<br/>so that unit times the fixed element<br/>must have θ² coefficient 0"]
  D --> E["Units repeat with period 72<br/>after taking remainders mod 9·19·37·73"]
  E --> F["Check all 2 × 72 × 72 choices"]
  F --> G["None has θ² coefficient 0<br/>so no (x, y) exists"]
```

The grid below is that check for 557. Each square is one choice of the exponents a and b, and its colour says which remainder test rules it out.

![The finite check for 557: every square is ruled out](figures/fig3_certificate_grid.png)

## Files

| Path | Contents |
|---|---|
| `sylvester-cubic-first-failures.pdf` / `.tex` | the note |
| `figures/` | the three figures and `make_figures.py` |
| `scripts/sylvester.py` | class number, unit basis, θ^72 = 1 modulo M, all 26 certificate counts |
| `scripts/cert_sanity.py` | checks the test finds represented targets |
| `scripts/sylvester2.py` | independent check with PARI/GP's unconditional Thue solver |
| `scripts/local.py` | solvability of each excluded value modulo prime powers |
| `scripts/*-out.txt` | saved outputs |
| `CHANGES.md` | changes from the first draft |

## Running the checks

Python 3.10 or later with `sympy`, `cypari2` and `matplotlib`:

```
pip install sympy cypari2 matplotlib
python3 scripts/sylvester.py
python3 scripts/sylvester2.py
python3 figures/make_figures.py
```

## Still to confirm

The wording of Sylvester's footnote, the Selmer section numbering, and some reference titles filled in from the citations (see `CHANGES.md`).
