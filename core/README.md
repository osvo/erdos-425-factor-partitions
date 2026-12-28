# A labelled graph reduction for distinct pair products

**Juan Camilo Osorio Oviedo · 28 December 2026**

[Paper](core425.pdf) · [Source](core425.tex) · [Integer certificate](certify.py) · [Weights](weights.txt) · [Research notes](RESEARCH.md)

This is a partial result on [Erdős problem 425(i)](https://erdosproblemaday.com/problem/425). In a set of positive integers at most $n$, all products of two **distinct** members must be different. Let $F(n)$ be the maximum size of such a set.

## Results

Take $R=\lfloor2\sqrt n/\log n\rfloor$. The graph maximum $B(R)$ uses simple graphs on integers at least $\lceil R^{3/4}\rceil$. Each edge $ij$ carries one positive integer label $m$ with $mij\le R^2$. A cycle of length four is forbidden exactly when the products of opposite labels coincide.

Theorem 1 gives

$$
F(n)=\pi(n)+B(R)+O\left(\frac{n^{3/4}(\log\log n)^3}{(\log n)^{9/4}}\right).
$$

Thus the leading constant exists if and only if $B(R)/R^{3/2}$ converges. This convergence remains open. Theorem 2 proves

$$
\limsup_{n\to\infty}\frac{F(n)-\pi(n)}{n^{3/4}/(\log n)^{3/2}}<8.78.
$$

The proof without any numerical certificate gives the weaker upper bound $\sqrt{27\zeta(4/3)}<10$.

## Reproduce the bound

Run these commands from this directory with Python 3.11 or later. The three checks use only the standard library. Leave assertions enabled.

~~~sh
python certify.py
python check.py
python independent.py
~~~

The first command suffices to check the numerical inequality in the paper. It evaluates 938 test heights on 440,391 pairs of intervals. It encloses every logarithm between two rational numbers by a positive series with a geometric remainder. All endpoints are integers divided by $Q=10^{22}$. The expected output includes

~~~text
upper I 31041166784561858717173
upper J 31041174902494630047075
439^2 Q^2 - 8*50^2 I J = 1014253258169926682175948948584397981620500000
PASS: sqrt(8 I J) / Q < 439/50
~~~

The other commands are diagnostics. The combinatorial checks cover 15,625 assignments on four vertices, 608,400 joint retention inequalities and 45 crossings of a divisor threshold. The separate Decimal implementation uses cumulative harmonic sums and 60 significant digits to check the integral estimates. The proof of the asymptotic reduction is in the paper.

To repeat the weight search, install NumPy and run **python search.py**. This optional floating-point search compares its estimates with the fixed weights and leaves them intact. It was tested with Python 3.13 and NumPy 2.5.5. Small rounding differences in the search do not affect the certificate.

To rebuild the paper, use **latexmk -pdf core425.tex** with a TeX Live installation containing newtx, sourcesanspro and cleveref.

OpenAI Codex developed the arguments and code. Separate AI reviewers examined the proofs and numerical checks. External peer review is outstanding.
