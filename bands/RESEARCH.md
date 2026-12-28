# Research record for the lower bound in Erdős 425(i)

## Question and scope

See the [problem](https://erdosproblemaday.com/problem/425), [formal formulation](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/425.lean) and [Erdős's 1969 discussion, equation (4)](https://www.renyi.hu/~p_erdos/1969-14.pdf). For the two-element subset condition the question is whether the normalized excess over the prime count tends to a positive constant. The lower limit is at least 4.45816279 by Corollary 2. The [separate upper-bound paper](../core/core425.pdf) proves that the upper limit is below 8.78. The two estimates leave a gap.

## Construction and antecedents

* [Woett](https://github.com/Woett/Lean-files/blob/main/ErdosProblem425Lower.lean) and [KitaKen1](https://github.com/KitaKen1/erdos-425-lower-bound-3499-attempt) use distinct ranges of primes. The latter reports 3.499 from polarity graphs on pairs of ranges. We use their window idea. We did not rerun their Lean developments.
* [Blackburn and McKee, Theorem 5.3](https://arxiv.org/pdf/1006.5812) give the underlying connection between logarithm maps and lattice tilings. Here we encode one integer coordinate for each distinct capacity, lift all the maps simultaneously and translate the packed sets within a finite-field incidence construction.
* An edge with multiplier $m$ gives the integer $mpp'$. The product condition only forbids four-cycles on which the opposite pairs of labels have equal products. Giving each prime its own capacity allows very short intervals to carry large multipliers while keeping the cost of the longer intervals small. The proof uses the prime number theorem directly, so it can be read independently of the graph reduction.

## Search history

A trial with eight bands and just prime pairs gave about 3.494. A single constant capacity per band gave about 3.893. Varying the capacity within a band led to values above 4.34. The remaining inefficiency was the narrow interval of small normalized primes, where the number of available multipliers can be very large.

The [search script](search.py) normalizes a lower interval $(a,b]$ to $(a/b,1]$ and the upper one by multiplying its endpoints by $b$. On the lower square it replaces the integer count by a continuous hyperbolic cutoff. In normalized coordinates the capacity is proportional to $1/\max(x,\theta)$. A run that reached 500 iterations of L-BFGS-B returned a relaxed objective near 4.458576. This is a search heuristic. Endpoints were rounded, the lower profiles were replaced by nonincreasing step functions with each capacity one below a prime, and the floor loss was subtracted. The fixed [data](windows.py) and [certificate](certify.py) are sufficient to check Corollary 2.

## Checks on 28 December 2026

1. A first adversarial AI review checked the prime-exponent version of the packing, the prohibition of balanced four-cycles, the normalization and the order of limits. We specify positive weight and fixed windows, take the limit inferior at fixed slack, then send the slack to zero.
2. A separate AI review checked the seven-window certificate, including a direct primality test and independent numerical quadrature. An early sketch described only smaller capacities. Sections 4 and 5 give all the values, the large-capacity argument and the area calculation.
3. A fresh AI review examined the entire manuscript, including the one-digit-per-capacity packing, the direct prime construction and the finite tables. Independent integration with 75-digit decimal arithmetic reproduced the seven downward roundings. See [reproduction instructions](README.md) for the exact certificate and complementary experiments.

## Next question

The companion reduction places the dependence on scale in an extremal graph problem. A possible route to convergence is to transfer nearly extremal labelled graphs between scales. Simply replacing each edge by a dense bipartite incidence graph fails when two incident edges reuse the same vertex pairs as common neighbours. A useful transfer would control these four-cycles and preserve the edge count at the power $3/2$. The present construction only gives a specific class of graphs.
