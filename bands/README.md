# Integer multipliers for distinct pair products

**Juan Camilo Osorio Oviedo · 28 December 2026**

[Paper (PDF)](bands425.pdf) · [LaTeX source](bands425.tex) · [Research record](RESEARCH.md) · [Erdős problem 425](https://erdosproblemaday.com/problem/425)

Write $F(n)$ for the largest size of a subset of $\{1,\ldots,n\}$ with distinct products of its two-element subsets. We prove

$$
\liminf_{n\to\infty}\frac{F(n)-\pi(n)}{n^{3/4}(\log n)^{-3/2}}\ \ge\ 4.45816279 .
$$

This is a partial result on part (i). Existence of the limit remains open. The proof is independent of the [companion upper bound](../core/).

## Verification

Use Python 3.10 or later in this directory, with assertions enabled. The certificate and the finite graph tests use only the standard library.

~~~sh
python3 certify.py
python3 check.py
python3 audit.py
~~~

* [windows.py](windows.py) lists the fixed rational endpoints, capacities, primality witnesses and permutations.
* [certify.py](certify.py) checks the 474 small product identities, proves primality for the twelve large capacities plus one and evaluates all seven lower bounds. Its output ends with `6 0.00157845 4.45816279` and a strict comparison with $2229/500$. The rational lower bound in the theorem is the displayed sum, including the final eight decimal places.
* [check.py](check.py) implements the simultaneous packing with one digit per capacity and tests 144 finite examples. For each graph it builds integers from the edge labels and endpoints, adjoins two unused primes and checks every pair product directly. The tests support the implementation. The asymptotic statement follows from the proof in the paper.
* [audit.py](audit.py) compares the manuscript with the input, tests additional packings and graphs, and recomputes the area estimates by slicing at 75 decimal digits. It uses the certified exact weights and separate formulas for the areas.

## Optional numerical experiments

The following scripts require NumPy and SciPy. Neither is imported by the certificate.

~~~sh
python3 independent.py
python3 search.py
~~~

[Independent quadrature](independent.py) integrates sections with the opposite order of integration, enumerates all 976 multipliers of the first outer lower square and checks all twelve primality claims by trial division. It estimates the sum before rounding each contribution down as 4.458162813273.

[Search](search.py) optimizes a continuous approximation using logarithmic endpoints. It reports nearby parameters, which can vary with the numerical libraries and stopping conditions. The paper uses a separate fixed input with integer capacities. The relaxed objective is not a lower bound.

Build the paper with TeX Live, latexmk, newtx and Source Sans Pro.

~~~sh
latexmk -pdf -outdir=build bands425.tex
~~~

OpenAI Codex developed the proof, manuscript and code. The research record identifies the scope of the separate AI reviews. External peer review and formal verification are not claimed.
