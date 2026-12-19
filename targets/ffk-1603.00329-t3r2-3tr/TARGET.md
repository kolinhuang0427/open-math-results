---
id: ffk-1603.00329-t3r2-3tr
title: "Conjecture Ct3r2: 3-trade robustness implies weightedness for complete simple games with t=3 voter types and r=2 shift-minimal winning coalitions"
source_id: arXiv:1603.00329
source_year: 2016
source_url: https://arxiv.org/abs/1603.00329
status: reported
verdict: proved
updated: 2026-12-13T11:02:00Z
age_years: 10.8
venue: "arXiv:1603.00329v1/v2 (1 Mar 2016), Theory and Decision 2017 (doi:10.1007/s11238-017-9606-z), §8"
tags: [game-theory, simple-games, weighted-voting, trade-robustness, combinatorics]
---

# Target: Conjecture~\ref{Ct3r2} of Freixas, Freixas, and Kurz (`arXiv:1603.00329v1`, 2016)

## Exact Source Citation

- **Paper:** Josep Freixas, Marc Freixas, and Sascha Kurz, *"Characterization of threshold functions: state of the art, some new contributions and open problems"*, `arXiv:1603.00329v1` (1 March 2016), Section 8 (*"Open problems and conjectures"*), lines 1519–1543 of `main.tex`; retained verbatim as **Lemma 8.3 / Conjecture 8.4** in `arXiv:1603.00329v2`, published in *Theory and Decision* (2017), `doi:10.1007/s11238-017-9606-z` (Gate 2 PASS `notes/novelty-gate2.md`, `09:31Z`).
- **Note on source convention:** In `Lemma~\ref{Lt3r2}` (L1521), $\mathbb{N}$ denotes $\{0, 1, 2, \dots\}$ (as confirmed by the leading term $x^{11}$ of the generating function at L1532, corresponding to $k_1 = k_2 = k_3 = l = 0$ and $\overline{n}_1 = \overline{n}_2 = (3, 3, 5)$). Also note a harmless sign typo at L1532: the numerator is written $(x-2)$ instead of $(2-x)$.

## Verbatim Conjecture Statement (`main.tex` L1519–1540)

> **Lemma~\ref{Lt3r2}.** For each $k_1,k_2,k_3,l\in\mathbb{N}$ the games uniquely characterized by $\overline{n}_1=(n_1,n_2,n_3)$,
> $$\mathcal{M}_1=\begin{pmatrix}n_1-(l+1)&n_2-1&n_3-(l+2)\\n_1-2(l+1)&n_2-1&n_3\end{pmatrix},$$
> where $n_1=3+k_1+2l$, $n_2=3+k_2$, $n_3=5+k_3+2l$, and $\overline{n}_2=(n_1,n_2,5+2l)$,
> $$\mathcal{M}_2=\begin{pmatrix}l+1&1&l+2\\0&1&2(l+2)\end{pmatrix}$$
> are $2$-trade robust but not $3$-trade robust.
>
> **Conjecture~\ref{Ct3r2}.** All $3$-trade robust complete simple games with $t=3$ and $r=2$ are weighted. Additionally, the $2$-trade robust but not $3$-trade robust games are exactly those from Lemma~\ref{Lt3r2}.

## Claim & Scope

- **Verdict:** **PROVED** (unconditionally, completely self-contained, zero external black boxes, zero computer-assisted oracle steps in `PROOF.md`).
- **Scope:** Proves the entirety of `Conjecture~\ref{Ct3r2}` (both sentences) and gives a complete self-contained proof of `Lemma~\ref{Lt3r2}` (whose proof was skipped in `1603.00329v1` L1529), plus a general equivalence `2-TR` $\iff$ `shift-2-I-TR` for all complete simple games (all $t, r, \overline{n}$).
- **Explicitly excluded:** The two subsequent general open questions at L1545–1553 (arbitrary $t$ and arbitrary $r$, e.g. $t=3$ with $r\ge 3$ or $r=2$ with $t\ge 4$) are **not** settled here.

## Prior-Work / Dedup Notes

- Preliminary checks needed before Gate 5: full Gate 2 citation sweep of `arXiv:1603.00329` and published journal version (*Theory and Decision* / *Int. J. Game Theory* / *Discrete Appl. Math.* — Kurz et al. papers on trade robustness, `2-trade robust`, `3-trade robust`, `t=3`, `r=2`), `origin/main` dedup, `hexagonmath`, `isitsolved`, `gh api search/code`, and web search.
