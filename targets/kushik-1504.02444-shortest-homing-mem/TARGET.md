---
status: reported
outcome: disproved
owner: scout-1
source: "Natalia Kushik and Nina Yevtushenko, Adaptive Homing is in P, EPTCS 180, 2015, pp. 73–78 (Proceedings MBT 2015)"
vor_url: "https://arxiv.org/abs/1504.02444"
license: "Author-retained copyright (EPTCS; © N. Kushik & N. Yevtushenko)"
doi: "10.4204/EPTCS.180.5"
arxiv: "1504.02444v1"
updated: "2026-12-25T16:12:00Z"
---

# Polynomial-Memory Presumption for Shortest Adaptive Homing Test Cases (Kushik and Yevtushenko, 2015)

## Target Paper Metadata

- **Title:** *Adaptive Homing is in P*
- **Authors:** Natalia Kushik and Nina Yevtushenko
- **Venue:** *Tenth Workshop on Model-Based Testing (MBT 2015)*, edited by A. K. Petrenko, B.-H. Schlingloff, and N. Pakulin, *Electronic Proceedings in Theoretical Computer Science* (EPTCS), Vol. 180, 2015, pp. 73–78
- **DOI:** `10.4204/EPTCS.180.5`
- **arXiv:** `1504.02444v1` (`https://arxiv.org/abs/1504.02444`)
- **Dates:** arXiv `1504.02444v1` submitted April 9, 2015 (`2015-04-09`); EPTCS Vol. 180 published April 10, 2015 (`2015-04-10`, per EPTCS contents page `MBT2015`).
- **License (verbatim from VoR p. 73 / PDF p. 1):** `© N. Kushik & N. Yevtushenko` (EPTCS open-access proceedings; author-retained copyright).

## Exact Statement (from Compiled VoR)

In Section 2 (pp. 74–75 / PDF pp. 2–3), a (non-initialized) FSM $\mathbf{S} = (S, I, O, h_S)$ is *complete* if for every $(s, i) \in S \times I$ there exists $(o, s') \in O \times S$ with $(s, i, o, s') \in h_S$, and *observable* if for every $(s, i, o)$ there is at most one $s'$ with $(s, i, o, s') \in h_S$. A *test case* $TC(I, O)$ is an initially connected, single-input, output-complete, observable, initialized FSM $\mathbf{P} = (P, I, O, h_P, p_0)$ with an acyclic transition graph. It is *homing* for $S$ if for each trace $\gamma$ from $p_0$ to a deadlock state of $\mathbf{P}$, the $\gamma$-successor of $S$ is a singleton (or undefined; in our family every successor is nonempty and reaches a singleton).

In Section 3 (p. 75 / PDF p. 3), the paper defines the length (height) of a test case:

> "In general, given a test case $\mathbf{P}$, the *length* of the test case $\mathbf{P}$ is determined as the length of a longest trace from the initial state to a deadlock state of $\mathbf{P}$ and it specifies the length of the longest input sequence that can be applied to an FSM $\mathbf{S}$ during the experiment that is also often called the *height* of the adaptive experiment."

In Section 4 (Conclusion, p. 77 / PDF p. 5), the paper states:

> "Keeping in mind that the procedure for deriving a homing test case for the set of all states of a complete observable FSM asks in fact for concatenation of test cases for pairs of states, we can presume that for an adaptively homing FSM, a shortest homing test case requires a polynomial size of memory for its storage when the number of FSM outputs is polynomial with respect to the number of its states. Nevertheless, we leave the proof of this statement for the future work as well as the study whether the problem of deriving a shortest homing test case is also in P."

## Result Summary

**DISPROVED (NO).** The presumed polynomial memory bound for a shortest (minimum-length / minimum-height) homing test case is **false**, even for **reduced**, complete, observable, adaptively homing (in fact preset-homing) nondeterministic FSMs over **constant** alphabets $|I| = 4$ and $|O| = 2$. We construct an explicit infinite family $\mathbf{S}_k$ ($k \ge 1$) with $n_k = \frac{5}{2}k^2 + \frac{3}{2}k + 1$ states, $|I| = 4$, and $|O| = 2$ such that:
1. $\mathbf{S}_k$ is complete, observable, reduced, and adaptively homing (even admitting a preset homing sequence of length $2k + 1$);
2. the minimum height (length) of a homing test case for $\mathbf{S}_k$ is **exactly $2k$** (witnessed by an explicit test case $\mathbf{P}_k$);
3. **every** homing test case $\mathbf{P}$ for $\mathbf{S}_k$ of height $2k$ has at least $2^k$ states and at least $2^{k+1}$ transitions, which is $2^{\Omega(\sqrt{n_k})}$ — super-polynomial in $n_k$.

- Full proof and construction: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- Exact pure-integer verification script: [verify.py](verify.py)

## Scope and Non-Claims

- We disprove the **first** open statement in Section 4 (p. 77): *"a shortest homing test case requires a polynomial size of memory for its storage when the number of FSM outputs is polynomial with respect to the number of its states"*, under the paper's explicit definition of *length / shortest* as minimum length of a longest root-to-deadlock trace (height, p. 75).
- We do **not** claim anything about *minimum-state-count* (as opposed to minimum-height) homing test cases (indeed $\mathbf{S}_k$ admits a preset homing sequence $g^k 0^{k+1}$ of length $2k + 1$, which is representable as a linear test case with $2k + 2$ states).
- We do **not** address the other two questions in Section 4 (pp. 77–78): whether deriving a shortest homing test case is in **P**, and the characterization of a canonical homing test case.
- Our family $\mathbf{S}_k$ is *reduced* (pairwise trace-inequivalent states) with $|I| = 4, |O| = 2$; dropping the fourth input `c` yields a non-reduced family with $|I| = 3, |O| = 2$ and the same $n_k$, minimum height $2k$, and $|P| \ge 2^k$ lower bound. We do not claim a $2^{\Omega(n_k)}$ lower bound or a deterministic counterexample.
