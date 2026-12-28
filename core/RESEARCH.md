# Research record for Erdős 425(i)

## Status on 28 December 2026

The [paper](core425.pdf) reduces the existence of the limit to a problem on integer-labelled graphs and bounds the normalized limit superior by 8.78. The existence question remains open. The earlier [part (ii) paper](../cuts425.pdf) concerns higher orders and is logically independent.

## Sources and conventions

* [Catalogue](https://erdosproblemaday.com/problem/425), [both statements](https://erdosproblems.ai/problems/425), [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/425.lean). In part (i) each unordered pair must contain two different members.
* [Erdős, 1969, equation (4)](https://www.renyi.hu/~p_erdos/1969-14.pdf) gives the order of magnitude and explains the four-cycle method. [Liu and Pach, Section 3.2](https://arxiv.org/abs/1808.06182) partition by divisors for an enumeration problem.
* The [August working report](https://erdosproblemaday.com/report/425) highlights the need to reduce arbitrary integers to a graph and then to establish an asymptotic result for the graph. We give a quantitative reduction with a multiplicative label on each edge. No optimality or absolute priority claim is made.
* The prime number theorem is used with a logarithmic remainder, as in [Dusart, Section 6.2](https://arxiv.org/abs/1002.0442).

## What changed

An unlabelled graph of prime pairs works for semiprimes. For general integers an arbitrary choice of factors loses information. For example, the factorizations $2\cdot6,5\cdot7,3\cdot5,4\cdot7$ have no rectangle but $12\cdot35=15\cdot28$. Removing all integers with more than two factors would need its own estimate.

Instead one first counts entries with an intermediate divisor. Among the residual entries with at most one prime of scale $\sqrt n$ up to logarithmic factors, a product of small primes that crosses the divisor gap must use two primes near $n^{1/4}$. Their count yields a logarithmic saving. Each retained edge records its leftover multiplier. The index contraction uses one common shift to absorb the prime number theorem error in both directions.

The analytic estimate counts length-two paths whose two labels agree. Different allowed ratios of labels may impose further simultaneous constraints. A test function gives the explicit bound. We chose the integer heights via [a numerical search](search.py) and verified them with [integer enclosures](certify.py). Reproduction details and separate diagnostics are in the [README](README.md).

## Next problem

Determine whether $B(r)/r^{3/2}$ converges. A direct substitution of a dense incidence graph for each edge of a smaller graph fails. Two clones of the same vertex could then have common neighbours in two different adjacent groups with identical labels at each common neighbour. This creates a balanced four-cycle even when the base graph is a tree. A construction across scales must coordinate these pairs or a proof must avoid this type of substitution.
