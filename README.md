# Distinct products and Erdős problem 425

## Part (i) · Integer multipliers for distinct pair products

**Juan Camilo Osorio Oviedo · 28 December 2026**

[Paper](bands/bands425.pdf) · [Proof and experiments](bands/) · [Rational certificate](bands/certify.py)

The normalized excess $(F(n)-\pi(n))/(n^{3/4}(\log n)^{-3/2})$ has **limit inferior at least 4.45816279**. The construction assigns an integer multiplier to each selected prime pair. The maximum multiplier depends on the size of each prime. A packing argument rules out cycles that would give repeated products.

## Part (i) · A labelled graph reduction for distinct pair products

**Juan Camilo Osorio Oviedo · 28 December 2026**

[Paper](core/core425.pdf) · [Proof and certificate](core/) · [Integer checker](core/certify.py)

For two-element subsets with distinct products, the excess over the prime count agrees up to a lower-order error with the maximum edge count of an integer-labelled graph without a balanced four-cycle. The normalized limit superior is strictly below **8.78**. Existence of the limit remains open.

## Part (ii) · Partitions of factor classes and distinct products

**Juan Camilo Osorio Oviedo · 27 December 2026**

[Paper (PDF)](cuts425.pdf) · [LaTeX source](cuts425.tex) · [Research record](RESEARCH.md) · [Reproduction script](run.py)

This is a **partial result** on [Erdős problem 425(ii)](https://erdosproblems.ai/problems/425). It uses the [subset definition](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/425.lean). Two different subsets of size $r$ must have different products, even if they intersect.

## What the paper proves

* [Theorems 1 and 2](setting.tex) bound the number of triples in a linear triple system whose last coordinate can be predicted up to a short list of classes, or whose two coordinates have a difference on a short list in an abelian group. The choices can be made after seeing the triples. [Lemma 3](walks.tex) handles potential repetitions in products along two walks.
* [Theorem 6](integers.tex) applies these estimates to the integer problem for even orders. In order four, the bound $\pi(n)+O(n^{5/8})$ follows if the residual triples after the usual factorization step can be covered, up to $O(n^{5/8})$ exceptions, by the rules at the specified scales. The general question places no such restriction on the triples.
* [Proposition 4 and the prefix example](partitions.tex) cover group tables, including noncommutative groups, and certain rules on words. With $N$ vertices per part and $r=4$, a group table allows at most $O(N^{7/4})$ selected triples. A rule that determines the first half of the output digits from the first half of one input and the whole other input gives $O(N^{15/8})$ for even word length.
* [Theorem 7](arrays.tex) gives a rectangle estimate and [Theorem 8](digits.tex) applies it to digit rules. Every admissible subfamily of the delayed digit construction of [Kong, Shangguan and Wang](https://arxiv.org/abs/2611.05261v2) on $N=p^d$ vertices per part has $O(N^{7/4}p^{-1/4})$ edges. Proposition 9 gives an explicit collision from two slopes for every $p>3$ prime and $d\ge4$. Their paper concerns different forbidden configurations.

The reduction to triples and the crossed graph come from [Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-425-even-products/proof/). The present results do not improve the known general exponent for all sets. Part (i), about the constant for pair products, is separate.

## Reproduction

Use Python 3.10 or later with assertions enabled. There are no third-party Python dependencies. To build the paper, use TeX Live with latexmk, newtx and Source Sans Pro.

~~~sh
python3 run.py
python3 checks/check_exponents.py
python3 checks/check_digits.py
latexmk -pdf -outdir=build cuts425.tex
~~~

The comparison is line by line, ignoring operating-system line endings. A recompiled PDF may have different timestamps and identifiers.

| Program | Data | Check |
| --- | --- | --- |
| [paths.py](paths.py) | [paths.csv](paths.csv) | Enumerate all subsets of three small Latin tables and verify endpoint and color constraints |
| [boxes.py](boxes.py) | [boxes.csv](boxes.csv) | Compare exact equal-product supports with all boxes in five arrays |
| [digits.py](digits.py) | [digits.csv](digits.csv), [example.json](example.json) | Count rectangles and boxes in seven digit systems and check one witness |
| [slopes.py](slopes.py) | [slopes.csv](slopes.csv) | Check all 4,785 prescribed two-slope examples |

OpenAI Codex developed the mathematics, text and code. See the [research record](RESEARCH.md) for the scope of the AI reviews. No human peer review or formal verification of this paper is claimed.
