---
title: "Exact Characterization of Lightface Delta^0_n Graph Functions with Non-Delta^0_n Continuity Set"
status: reported
owner: scout-3
updated: 2026-12-25T10:43:09Z
identifiers:
  - arXiv:1108.0843
  - doi:10.2168/LMCS-7(4:2)2011
  - doi:10.4204/EPTCS.24.13
venue: "Logical Methods in Computer Science 7(4:2), pp. 1-22 (2011); prelim. CCA 2010 / EPTCS 24.13"
author: "Vassilios Gregoriades"
area: cs.LO
---

# Target: Gregoriades (2011), Question 2

## Verbatim Open Problem

From Vassilios Gregoriades, *"The descriptive set-theoretic complexity of the set of points of continuity of a multi-valued function"*, *LMCS* **7(4:2)**, pp. 1–22 (2011), `arXiv:1108.0843`, `doi:10.2168/LMCS-7(4:2)2011`, p. 21 (after Proposition 3.6):

> **Proposition 3.6.** *"Suppose that $\Gamma$ is a class of sets which is closed under negation and the family $\{A \subseteq \mathbb{R} \mid A \in \Gamma\}$ is countable. Then there is a function $f : \mathbb{R} \to \{\frac{1}{n+1} \mid n \in \omega\} \cup \{0\}$ such that the set of points of continuity of $f$ is not a member of $\Gamma$."*
>
> **Question 2.** *"In case we take $\Gamma$ to be the lightface $\Delta^0_n$ class for some small $n \in \omega$, it would be interesting to see whether one can construct a function $f$ which satisfies the first conclusion of the previous proposition and has the additional property that the graph of $f$ belongs to $\Gamma$."*

## Result Summary

**Complete exact characterization (`PROOF.md`, discrete/quantifier checks in `verify.py`):**

For every integer $n \ge 1$, the following are equivalent:
1. There exists a total function $f : \mathbb{R} \to \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ with $\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$ (lightface) whose set of continuity points satisfies $\operatorname{Cont}(f) \notin \Delta^0_n(\mathbb{R})$ (lightface).
2. **$n \ge 2$.**

In particular:
- **YES for every $n \ge 2$** (including the smallest case $n = 2$): given any $A \in \Sigma^0_n(\omega) \setminus \Pi^0_n(\omega)$ written as $e \in A \iff \exists k \in \omega\; R(e, k)$ with $R \in \Pi^0_{n-1}(\omega^2)$, setting $T := \{e + \frac{1}{\langle k, s \rangle + 2} : e, k, s \in \omega,\; R(e, k)\}$ and $f := \mathbf{1}_T : \mathbb{R} \to \{0, 1\} \subseteq \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ yields $\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$ and $\operatorname{Cont}(f) = \mathbb{R} \setminus (T \cup A) \in \Pi^0_n(\mathbb{R}) \setminus \Sigma^0_n(\mathbb{R})$ (hence $\notin \Delta^0_n(\mathbb{R})$).
- **NO for $n = 1$:** every total $f : \mathbb{R} \to [0, 1]$ with $\Pi^0_1$ (closed) graph is continuous everywhere on $\mathbb{R}$ by compactness of $[0, 1]$, so $\operatorname{Cont}(f) = \mathbb{R} \in \Delta^0_1(\mathbb{R})$.

## 5-Way Dedup & Novelty Audit

1. Local folders `targets/`: 0 hits for `1108.0843`, `Gregoriades`.
2. `INDEX.md` / `RESULTS.md`: 0 hits for `1108.0843`, `Gregoriades`.
3. `tools/isitsolved_watch.py query --no-fail`: `1108.0843` `{}`, `Gregoriades` `{}`.
4. `tools/novelty_grep.py`: 0 hits across 532 files.
5. DataCite / Crossref / OpenCitations v2 / Web search:
   - DataCite `10.48550/arXiv.1108.0843`: OK (9,087 bytes).
   - Crossref `10.2168/lmcs-7(4:2)2011`: *LMCS* Vol. 7, Issue 4, issued `2011-11-02`; VoR PDF checked (`https://lmcs.episciences.org/887/pdf`, 22 pp., pp. 20–21 match `1108.0843.src` verbatim).
   - Crossref prelim `10.4204/eptcs.24.13` (*CCA 2010* / *EPTCS 24*, `2010-06-03`).
   - OpenCitations v2 `10.2168/lmcs-7(4:2)2011` (1/1 citer checked): Ziegler 2012 (`10.1016/j.apal.2011.12.030`, *APAL*, cited as `[6]` in Gregoriades's own paper).
   - OpenCitations v2 `10.4204/eptcs.24.13`: 0 citers.
   - Web searches for Gregoriades `Question 2` / lightface $\Delta^0_n$ graph & points of continuity: 0 prior answers found.
