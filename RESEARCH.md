# Research record for Erdős 425

## Part (i), 28 December 2026

The [integer multiplier construction](bands/bands425.pdf) gives a lower limit of at least 4.45816279 for the normalized excess. The [research record](bands/RESEARCH.md) describes the search and reviews. The [certificate](bands/certify.py) uses fixed rational input and checks all seven displayed values.

The [separate research record](core/RESEARCH.md) covers the reduction to integer-labelled graphs and the bound on the normalized limit superior. See the [paper](core/core425.pdf) and [reproduction commands](core/README.md). Convergence is open.

## Part (ii), partitions of factor classes

## Status on 27 December 2026

The paper proves bounds for families admitting the partitions in Theorems 1 and 2 and for specific candidate counterexamples. The full question remains open.

The [statement](https://erdosproblems.ai/problems/425) and the [formal formulation](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/425.lean) ask whether for every fixed positive integer $r$ there is a constant $C_r$ such that, for all large $n$, every $A\subseteq[1,n]$ with distinct products of its $r$-element subsets has size at most $\pi(n)+C_r n^{(r+1)/(2r)}$. The companion question asks for a leading constant in order two. We do not address the constant.

## Background and scope

* [Pach (2015)](https://www.sciencedirect.com/science/article/pii/S0022314X15002000) and [Pach (2018)](https://arxiv.org/abs/1801.08733) use the disjoint condition. One cannot transfer a lower bound that relies on an overlapping collision to the subset version.
* Left to Solve records the [R4 reduction](https://github.com/lefttosolve2/open-math-agents/pull/131450) and the [H1 proof](https://github.com/lefttosolve2/open-math-agents/pull/229701) of the remaining order-three step. We inspected the stated results and the public Lean sources. We did not rebuild that project. We do not claim the order-three estimate.
* [Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-425-even-products/) obtain an unconditional exponent $1/2+2/(3r)$ with a logarithmic saving for even orders, under the disjoint condition. See the [proof](https://itsdavis.com/solved-conjectures/results/erdos-425-even-products/proof/) for the reduction, the crossed graph and the use of Janzer's rainbow cycle bound. Our proof of the reduction uses the stricter subset hypothesis. We apply paired walks to restricted sets of endpoints and separately to blocks of the crossed graph.
* The usual asymmetric bounds for a fixed forbidden cycle are due to [Naor and Verstraëte](https://doi.org/10.1017/S0963548305007029). In the setting of the paper we can exclude all short cycles in the ordinary factor graphs. We give the elementary count as well as its version with paired labels.
* [Erdős](https://www.renyi.hu/~p_erdos/1964-13.pdf) gave the classical upper bound for boxes. [Menezes](https://arxiv.org/abs/2609.22381v2) gave a matching lower bound in the equal-side case. Section 5 uses a per-layer calculation adapted to uneven and restricted supports. We make no priority claim for the classical exponents.
* The [EPAD report](https://erdosproblemaday.com/report/425) and the public submissions [usb2gm](https://erdosproblemaday.com/submission/usb2gm), [q7bsjv](https://erdosproblemaday.com/submission/q7bsjv) and [fq6are](https://erdosproblemaday.com/submission/fq6are) concern finite values. Our experiments test different, auxiliary statements.

## Attempts that did not answer the full question

For $r=4$ one could disprove the requested estimate by constructing sufficiently large linear triple systems without balanced trades of volumes at most four. Assign different primes to the vertices and multiply along each edge. Products of two disjoint families of edges agree exactly when the vertex counts agree. Adding primes unused by the triples preserves the subset condition.

A near-quadratic construction excluding a grid of six edges need not work for eight edges. The [construction of Kong, Shangguan and Wang](https://arxiv.org/abs/2611.05261v2) was particularly attractive because of its triangular recurrence. Direct searches found eight-edge collisions. The two-slope formula in Proposition 9 shows why they occur even with very few slopes. An isolated witness can be destroyed by deleting an edge. We therefore sought a bound after arbitrary deletions. Cutting the digit arrays in two separates the coordinates once one boundary state is fixed. This led to Theorems 7 and 8.

For longer memory, the state space can be too large. The alternative is to match ordered pairs of triples in classes and compare two walks. Simply identifying the endpoints can give products with repeated labels within one side. Assigning a separate color to each position and role avoids that problem. We also considered the unconditional case with a single coarse class. In balanced boxes this returns the old power rather than reaching the predicted one.

## Remaining obstacle

The lists depend on the whole input family, but their success rate could be very small. Theorems 1, 2 and 6 limit the number of successes without assuming anything about the unsuccessful triples. We do not know how to bound that remainder. For odd orders a separate logarithmic loss occurs in summing the two-factor bounds over scales.

A concrete next question is whether a linear system on three parts of size $N$ that avoids all balanced trades of volume at most four can exceed $N^{15/8}$ by a power while escaping every partition at the scale $N^{4/5}$. Any such system would have to distribute its output classes widely, even for partitions chosen after the system is known.

## Reproducibility

The [paper](cuts425.pdf) gives complete proofs of the restricted estimates. The four independent finite calculations are documented in [checks.tex](checks.tex) and run with [run.py](run.py). They do not establish the asymptotic estimates. The literature search cannot establish absolute priority.

## Adversarial checks on 27 December 2026

Two AI reviewers received separate briefs without a proposed verdict. One checked the paired walks and the arithmetic reduction. The other read the whole paper, compared the references and ran the four programs. They found no counterexample or remaining proof objection to the **restricted** claims. The revisions make the lower bound on the size of the ambient set, one choice of factors, disjoint vertex copies, empty sides, uniform parameters and the prime-field assumption explicit. We also supplied the comparison script.

The [rational calculation](checks/check_exponents.py) checks exponent identities for even orders 4 through 200. An [independent program](checks/check_digits.py) reconstructs the digit system and counts by pairs of columns. For two slopes 0 and 1, it gave 0, 275 and 371 boxes at $(p,d)=(5,3),(5,4),(7,4)$ respectively. It also checked all eight triples of the JSON witness. Only its relative path to the witness changed for publication.

The three limits raised in review are reflected in the scope of the paper. The unrestricted remainder is unknown. The searches do not certify priority. The computations test finite cases. None of this review amounts to formal verification or independent human refereeing.
