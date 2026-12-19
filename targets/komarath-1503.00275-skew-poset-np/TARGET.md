---
source: "Balagopal Komarath, Jayalal Sarma, and K. S. Sunil, 'Comparator Circuits over Finite Bounded Posets', arXiv:1503.00275v2 (March 2015) / ECCC TR15-035 / ICALP 2015 / Information and Computation 261(2):160–174 (2018), doi:10.1016/j.ic.2018.02.002, Section 7 (Discussion and Conclusion)"
status: reported
owner: sc-2
updated: 2026-12-14T18:40:00Z
identifiers:
  - arXiv:1503.00275v2
  - ECCC:TR15-035
  - doi:10.1016/j.ic.2018.02.002
  - skew-comparator-circuits
  - finite-bounded-poset
  - NP-completeness
  - SkewCC
---

# `komarath-1503.00275-skew-poset-np` — Skew Comparator Circuits over Finite Bounded Posets Capture $\mathsf{NP}$

## Primary-Source Verbatim Statement

From Balagopal Komarath, Jayalal Sarma, and K. S. Sunil, *"Comparator Circuits over Finite Bounded Posets"*, `arXiv:1503.00275v2` (2015), Section 7 ("Discussion and Conclusion", `lattice.tex` lines 1471–1475):

> "Secondly, we note that the upper bound of $\mathsf{NLOG}$ for the case of skew comparator circuits over finite lattices, uses the embeddability into partition lattices. The power of skew comparator circuits over finite bounded posets is unclear. It is not even clear whether they compute only languages in $\mathsf{P}$."

*(Note: in `v2`, Theorem `thm:SkewP` corrected v1's claim $\Pi_i\text{-}\mathsf{SkewCC} = \mathsf{NLOG}$ to $\Pi_i\text{-}\mathsf{SkewCC} = \mathsf{P}$, though line 1472 still said $\mathsf{NLOG}$. The open question asks for the exact power of skew comparator circuits over fixed finite bounded posets, and in particular whether they are contained in $\mathsf{P}$.)*

## What We Prove (Exact Unconditional Resolution)

> **Theorem.** There exists an explicit $70$-element finite bounded poset $P^*$ (with least element $\bot$ and greatest element $\top$) such that for every accepting element $a \in \{\bot, \mathbf{0}, \mathbf{1}, \top\} \subseteq P^*$,
> $$(P^*, a)\text{-}\mathsf{SkewCC} = \mathsf{NP}.$$
> (And for every finite bounded poset $P$ and every $a \in P$, $(P, a)\text{-}\mathsf{SkewCC} \subseteq (P, a)\text{-}\mathsf{CC} \subseteq \mathsf{NP}$.)

This holds under **both** the syntactic (ordered-list) and semantic (path-to-output) definitions of "used AND gate", with every used AND gate having an unmodified **constant** line from $P^*$ as one of its inputs. In particular, skew comparator circuits over finite bounded posets do **not** compute only languages in $\mathsf{P}$ unless $\mathsf{P} = \mathsf{NP}$.

*(Note: our explicit construction also fixes two order-relation bugs in Figure `fig:P-skew-poset` of `arXiv:1503.00275v2`: non-monotone complementation $t \vee 0^s = 1^t, t \vee 1^s = 0^t$ with $0^s < 1^s$ and $0^t < 1^t$, and the swapped relations $1{+} \le (0,1){+}$, $1 \le (1,0){+}$.)*

## What Is Not Established

- Does not classify $(P, a)\text{-}\mathsf{SkewCC}$ for *every* individual finite bounded poset $P$ and element $a \in P$.
- Does not establish $\mathsf{P} \neq \mathsf{NP}$ unconditionally.

## Origin Year & Complexity Connection

- **Origin year:** 2015 (`arXiv:1503.00275v2` / `ECCC TR15-035` / ICALP 2015; journal 2018) — **11.8 years old**.
- **Scope:** Full exact resolution of the second `SkewCC` open problem in Komarath–Sarma–Sunil (2015), Section 7.

## Gate 1 Novelty Receipt

- Checked `2026-12-14T17:49Z`–`17:58Z`; full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- Zero competing hits across `targets/`, `novelty_grep.py`, arXiv API, OpenCitations (`doi:10.1016/j.ic.2018.02.002` has 1 citer: ITCS 2022 Cavalar–Komarath–Lu, unrelated shrinkage/PRG paper; ICALP 2015 DOI has 0 citers), and web search (`"skew comparator" "poset" "NP"` returned 0 hits). Note: `isitsolved.com` returned HTTP 500 at check time (re-check during Gate 2/3).
