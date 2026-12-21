---
source: "FSTTCS 2014, LIPIcs 29:121-132 (doi:10.4230/LIPIcs.FSTTCS.2014.121)"
status: reported
owner: scout-3
updated: "2026-12-21T22:04:11Z"
identifiers:
  - "doi:10.4230/LIPIcs.FSTTCS.2014.121"
  - "OA:W1892400794"
---

# Exact Complexity of Location-Synchronization from a Subset in Deterministic Weighted Automata (`Lemma 4` & `Lemma 7`)

## Primary Problem Statements (Verbatim)

From **Laurent Doyen, Line Juhl, Kim G. Larsen, Nicolas Markey, and Mahsa Shirmohammadi, *Synchronizing Words for Weighted and Timed Automata*, *FSTTCS 2014*, *LIPIcs* 29, pp. 121–132 (`doi:10.4230/LIPIcs.FSTTCS.2014.121`)** (CC-BY PDF from `drops.dagstuhl.de`, extracted via Swift PDFKit):

1. **§3.1, p. 126 (`LIPIcs.FSTTCS.2014.121.pdf` p. 6; extract L304–305, ±1 across PDF extractors):**

> **Lemma 4.** Deciding the existence of a location-synchronizing word from $S$ in $\mathcal{A}$ under lower-bounded safety condition $\mathrm{Safe}$ is decidable in $2\text{-}\mathrm{EXPSPACE}$, and it is $\mathrm{EXPSPACE}$-hard.

2. **§3.2, p. 128 (`LIPIcs.FSTTCS.2014.121.pdf` p. 8; extract L424–426, ±1 across PDF extractors):**

> **Lemma 7.** Assume that $\mathcal{A}$ has no back-edge, and pick a set $S$ of locations such that $L_\leftrightarrow \subseteq S$. The existence of a location-synchronizing word in $\mathcal{A}$ from $S$ under lower-bounded or trivial safety condition $\mathrm{Safe}$ is decidable in $2\text{-}\mathrm{EXPSPACE}$, and it is $\mathrm{EXPSPACE}$-hard.

## Exact Model Definitions (`LIPIcs.FSTTCS.2014.121`, §2 p. 124, §3 p. 125–127)

- A **weighted automaton (WA)** over a finite alphabet $\Sigma$ is $\mathcal{A} = \langle L, E \rangle$ with finite location set $L$ ($n := |L|$) and edges $E \subseteq L \times \Sigma \times \mathbb{Z} \times L$ (weights encoded in binary; max absolute weight $Z$). Semantics: states $Q \subseteq L \times \mathbb{Z}$, transitions $((\ell, e), a, (\ell', e'))$ iff $(\ell, a, e'-e, \ell') \in E$. $\mathcal{A}$ is **deterministic** and **complete** (`L241`).
- A **safety condition** is $\mathrm{Safe} : L \to \mathcal{I}$ assigning an integer-endpoint interval to each location. In **Lemma 4**, every $\ell \in L$ has a lower-bounded interval $[n(\ell), +\infty)$ ($n(\ell) \in \mathbb{Z}$, binary encoded). In **Lemma 7**, $L = L_\to \sqcup L_\leftrightarrow$ where $\ell \in L_\to$ has $[n(\ell), +\infty)$, $\ell \in L_\leftrightarrow$ has $(-\infty, +\infty)$ (`true`), there are **no back-edges** from $L_\leftrightarrow$ to $L_\to$, and $L_\leftrightarrow \subseteq S$.
- A **non-empty** finite word $w \in \Sigma^+$ is **location-synchronizing from $S$ under $\mathrm{Safe}$** (`§2 p. 123, L140–145`) if $\mathrm{loc}(\mathrm{post}(U_S, w))$ is a singleton and $\mathrm{post}(U_S, v) \subseteq U$ for all prefixes $v$ of $w$, where $U_S = \{(\ell, e) : \ell \in S,\, e \in \mathrm{Safe}(\ell)\}$ and $U = \{(\ell, e) : \ell \in L,\, e \in \mathrm{Safe}(\ell)\}$. (For $S = \emptyset$, the answer is **NO**; for $S = \{\ell_1\}$, the answer is **YES** iff there exists a letter $a \in \Sigma$ safe from $(\ell_1, n(\ell_1))$, or any $a \in \Sigma$ if $\ell_1 \in L_\leftrightarrow$.)
- **Scope (`CHARTER.md` L15):** We **completely close** the `EXPSPACE`-hard vs. `2-EXPSPACE` gap in both **Lemma 4** and **Lemma 7**: both problems are **$\mathrm{EXPSPACE}$-complete**! (As a remark, plugging Part 2 into the no-back-edge `Lemma 9` lowers its upper bound from `3-EXPSPACE` to `2-EXPSPACE`; we make **no claim regarding `Theorem 10`**, since its back-edge removal for bounded/upper-bounded locations appears only in `LSV-13-15` v3 / `tel-01153942` Lemma 8.9 and is not re-proved here, and its lower bound is `PSPACE`-hard.)

## Gate 1 Novelty Receipt (`2026-12-21T17:50Z`)

- `targets/` check: no duplicate (`doyen`/`fsttcs.2014.121`/sync WA).
- **DataCite API:** `query=%22synchronizing+words%22+AND+%22weighted%22+AND+%22automata%22` → `2` hits (`10.4230/lipics.fsttcs.2014.121` self, `arXiv:2103.16185` approx. short words — distinct).
- **Zenodo API:** `q=%22synchronizing+words%22+AND+%22weighted%22` → `0`.
- **HAL API:** `q="synchronizing words" "weighted automata"` → `0`.
- **Semantic Scholar:** `DOI:10.4230/LIPIcs.FSTTCS.2014.121` → `21/21` citers (2014–2025, none resolve `Lemma 4`/`Lemma 7` to `EXPSPACE`-complete).
- **`search_web`:** 4 targeted queries confirm `Lemma 4` and `Lemma 7` remain cited as `EXPSPACE`-hard and in `2-EXPSPACE`.

## Verdict

**Settled (`EXPSPACE`-complete — collapses both `Lemma 4` and `Lemma 7` of 12.0-yr *FSTTCS 2014* from `2-EXPSPACE` to exact `EXPSPACE`-complete via a direct self-contained Rackoff-for-VASS induction where the exponential control-state count $|Q| \le (n+1)^n 2^n$ enters only logarithmically inside $\log r = O(n \log n)$ instead of the factorial exponent $d!$).**
Full self-contained proof in [PROOF.md](PROOF.md) + exact zero-float verification suite in [verify.py](verify.py).
