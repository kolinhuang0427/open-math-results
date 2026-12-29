---
slug: tiu-1005.4508-nd-to-seq-polytime
title: "Polynomial-time translation from natural deduction to sequent calculus (with cuts) for intruder deduction with empty equational theory"
source: "Alwen F. Tiu, Rajeev Goré, Jeremy Dawson, 'A Proof Theoretic Analysis of Intruder Theories', arXiv:1005.4508 (LMCS 6(3:12), 2010, doi:10.2168/LMCS-6(3:12)2010), intruder.tex L572-583"
status: reported
reported_utc: 2026-12-29T14:13:51Z
owner: scout-2
updated: 2026-12-29T14:13:51Z
identifiers:
  - "arXiv:1005.4508"
  - "doi:10.2168/LMCS-6(3:12)2010"
  - "doi:10.1007/978-3-642-02348-4_8"
  - "cs.LO"
---

# Polynomial-Time Translation $\mathcal{N} \to \mathcal{S}$ (with Cuts) for $E = \emptyset$ (`arXiv:1005.4508`)

## Verbatim Conjecture (`intruder.tex` L572–583)

From `tools/.arxiv_cache/eprint/1005.4508.src` (`intruder.tex`, Section 2, following Lemma `\ref{lm:nd-to-seq}`, published in *Logical Methods in Computer Science* `6(3:12)2010`, `doi:10.2168/LMCS-6(3:12)2010`, **16.6 yrs old**, `cs.LO` OA):

> For the case where the equational theory is empty, we conjecture that the translation from natural deduction derivations to sequent calculus derivations (with cuts) can be done in polynomial time, as there are no duplication of derivation trees needed in the translation.

## Resolution (`YES` — explicit quadratic bounds for both Tiu's inductive translation on proof trees and a topological-`cut` translation covering proof and term DAGs)

See [PROOF.md](PROOF.md) and zero-float [verify.py](verify.py).

- **Theorem 1 (Direct inductive translation on proof trees):** Translating any $\mathcal{N}$-derivation tree $\Pi$ of $\Gamma_0 \vdash M_0$ ($n_r$ rule nodes, height $h$, total symbol size $\|\Pi\|$) with $E = \emptyset$ ($\Sigma_E = \emptyset$, $\approx_E$ is syntactic identity $\equiv$) in a single top-down context-accumulating pass yields a valid $\mathcal{S}$-derivation tree $\Pi'$ (with cuts) of $\Gamma_0 \vdash M_0$ satisfying:
  - rule count $n_r(\Pi') \le 5\, n_r(\Pi)$ (and $\le 4\, n_r(\Pi)$ using direct $e_L(\Pi_2'', \mathrm{id})$ and $\mathrm{blind}_{L1}(\Pi_2'', \mathrm{id})$), zero subderivation duplication;
  - height $|\Pi'| \le 3\, |\Pi|$;
  - every sequent in $\Pi'$ has symbol size at most $|\Gamma_0| + 3 \sum_{v \in \Pi} |M_v| \le 3\|\Pi\|$;
  - total symbol size $\|\Pi'\| \le 15\, n_r(\Pi)\,\|\Pi\| = O(\|\Pi\|^2)$, computable in deterministic polynomial time ($O(\|\Pi\|^2)$ on a RAM, $O(\|\Pi\|^3)$ on a multi-tape TM).
- **Theorem 2 (Proof DAGs and shared term DAGs):** Given any $\mathcal{N}$-derivation **DAG** $\Pi$ with $N$ distinct nodes (topologically ordered $1, \dots, N$) and shared term DAG size $d$, forming $\Gamma_i := \Gamma_0 \cup \{M_1, \dots, M_{i-1}\}$ produces a constant-size ($\le 3$-rule) local $\mathcal{S}$-derivation $\Sigma_i$ of $\Gamma_i \vdash M_i$ for each $i$, chained by $N-1$ `cut`s into a valid $\mathcal{S}$-derivation **tree** of $\Gamma_0 \vdash M_N$ with $\le 4N - 1$ rules, zero duplication, and $O(N \cdot (|\Gamma_0| + N))$ pointer-symbol size ($O(d^2)$ when $N \le d$) and deterministic polynomial time. (For explicit unshared terms, total symbol size is again $O(\|\Pi\|^2)$.)

## Explicit Non-Claims
- Covers the empty equational theory $E = \emptyset$ (as stated verbatim in `intruder.tex` L572–583); makes **no** claim for nonempty AC-convergent theories $E \neq \emptyset$ (where rewriting / normalization can alter term sizes) nor for **cut-free** translations (which can require cut elimination).

## Dedup / Novelty Receipt (`2026-12-23T16:37Z`)
- `targets/`, `INDEX.md`, `RESULTS.md`: absent.
- `isitsolved_watch.py query 1005.4508`: `{}`.
- `novelty_grep.py`: `0` hits across `512` files.
- `DataCite` `1005.4508`: `0` hits.
- `CrossRef`: `10.2168/lmcs-6(3:12)2010` (`9` citations), `10.1007/978-3-642-02348-4_8` (`3` citations); `OCv2` `10` citers (`2002.07309`, `10.1109/csf54842.2022.9919654`, `10.4204/eptcs.113.7`, `10.23638/lmcs-17(2:24)2021`, `10.1145/2811263`, `10.1016/j.tcs.2017.01.027`, `10.1093/logcom/exv033`, `10.1109/csf54842.2022.9919674`, `10.1016/j.ic.2014.07.006`, `10.1109/csf.2017.32`). Web search clean (full Gate 2 check pending).
