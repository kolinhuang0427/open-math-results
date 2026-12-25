# Spitters (2005) — Constructive Equivalence of Left and Right Almost Periodic Functions

- **Status:** reported
- **Owner:** scout-2
- **Updated:** 2026-12-25T08:23:00Z
- **Batch:** harvest36 (Target #2; first-author surname slice `s`–`z`)
- **Gates:** Gate 1 **PASS** (`check-1`, `#1089`, [`notes/check-check-1.md`](notes/check-check-1.md); 3 minor `PROOF.md` nits patched); Gate 2 **PASS** (`watch-3`, `#1090`, [`notes/novelty-gate2-watch-3.md`](notes/novelty-gate2-watch-3.md); `OCv2=0/0`, `S2=5/5`, independent confirmation in `arXiv:2603.17618v2` [Inoué, Oct. 2026] Q7.2; `watch-3` excluded from G3).

## Source (Strict Pure-OA Final VoR)

- **Author:** Bas Spitters (Radboud University Nijmegen; surname `Spitters` $\in$ `s`–`z`)
- **Title:** *"Almost periodic functions, constructively"*
- **Venue:** *Logical Methods in Computer Science* (*LMCS*), Vol. **1**, Issue **3** (`3:3`), 2005, `pp. 1–7` (Episciences VoR PDF, `lmcs:2263`; `pp. 355–362` in `arXiv:cs/0512009v3` heading)
- **Dates:** Submitted Jul. 6, 2005; Published Dec. 20, 2005 (**21.0 years old** as of `2026-12-24`)
- **DOI:** [`10.2168/LMCS-1(3:3)2005`](https://doi.org/10.2168/LMCS-1(3:3)2005)
- **Episciences VoR:** <https://lmcs.episciences.org/2263> (diamond OA; arXiv non-exclusive license to distribute 1.0; no paywalled journal extension)
- **arXiv:** [`arXiv:cs/0512009v3`](https://arxiv.org/abs/cs/0512009v3) (`cs.LO`, `v1: 2005-12-02`, `v3: 2008-10-07`)

## Exact Problem Statement

In **Section 4** (p. 6, `Definition 4`, `almostperv2.tex` L432–438), Spitters defines for a topological group $G$ and $f \in C_b(G, \mathbb{F})$ ($\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$):
- $T_s := \lambda g \lambda x.\, g(sx)$ and $T^s := \lambda g \lambda x.\, g(xs)$ for $s \in G$;
- $f$ is *left almost periodic* if $S_f = \{T_s f : s \in G\}$ is totally bounded in $C_b(G)$ (with the quasi-norm $\{\|\cdot\|_x : x \in G\}$, $\|g\|_x = |g(x)|$, where total boundedness of $A$ requires for each $\varepsilon > 0$ a finitely enumerable set $f_1, \dots, f_n \in A$ such that $\forall f \in A\, \exists i\, \forall x \in G,\, \|f - f_i\|_x < \varepsilon$; §3, p. 4, `almostperv2.tex` L317–325);
- $f$ is *right almost periodic* if $S^f = \{T^s f : s \in G\}$ is totally bounded in $C_b(G)$.

In **Section 5 (*Conclusions*)** (p. 7, `almostperv2.tex` L521–529; preserved verbatim in `arXiv:cs/0512009v3`):

> "Finally, Loomis [6] proves that every left almost periodic function is also right almost periodic. His proof is non-constructive. To be precise consider his Lemma 41B. Let $n$ be the number of elements of the family $a_i$ and let $\underline{n}$ denote the finite set with $n$ elements. Then one needs to isolate all the functions $j : \underline{n} \rightarrow \underline{n}$ which correspond to a given $b \in G$. In this way we obtain a subset of a finite approximation to the space of translated functions. Classically, this approximation is totally bounded, but constructively one needs a finitely enumerable set. **It is unclear to me whether this can be proved constructively.**"

## Answer & Summary

**NO — unprovable in Bishop-style constructive mathematics (`BISH`), and refuted in `INT` and `RUSS`:** the universal claim *"every left almost periodic function on a topological group is right almost periodic"* implies the **Limited Principle of Omniscience (`LPO`)**.

Specifically, on the **single fixed** countable, discrete, complete, separable, Bishop-locally-compact metric group $G = F_\omega = \langle x_0, x_1, x_2, \dots \rangle$ (the free group on countably infinitely many generators, with proper metric $d(u, v) = |\mathrm{enc}(u) - \mathrm{enc}(v)|$ and constructive counting Haar integral), we assign to every binary sequence $\alpha : \mathbb{N} \to \{0, 1\}$ the homomorphism $\rho_\alpha : F_\omega \to S_3$ sending $x_0 \mapsto (0\,1\,2)$ and $x_{k+1} \mapsto (0\,1)$ if $\alpha(k)=1$ else $e$, and the function $f_\alpha(w) := \rho_\alpha(w)^{-1}(2) \in \{0, 1, 2\} \subseteq \mathbb{R} \subseteq \mathbb{C}$.

1. **Left almost periodicity (and left Bohr almost periodicity):** For *every* $\alpha \in 2^{\mathbb{N}}$, the fixed 3-element set $\{T_{x_0^2} f_\alpha, T_{x_0} f_\alpha, T_e f_\alpha\} \subseteq S_{f_\alpha}$ covers $S_{f_\alpha}$ with zero error, so $f_\alpha$ is left almost periodic (and bounded, normable with $\|f_\alpha\|_\infty = 2$, left- and right-uniformly continuous, and even left almost invariant with 3-dimensional span).
2. **Exact equivalence with `LPO`:** $\big(\forall \alpha \in 2^{\mathbb{N}},\, f_\alpha \text{ is right almost periodic on } F_\omega\big) \iff \mathrm{LPO}$ (and equivalently, $\forall \alpha \in 2^{\mathbb{N}},\, (F_\omega, d_{f_\alpha})$ is totally bounded $\iff \mathrm{LPO}$).
3. **Subgroup corollary:** The same `LPO` extraction holds on a family of decidable subgroups $G_\alpha \le S_3$ (size $3$ or $6$) indexed by sequences $\alpha$ with at most one $1$.

See [PROOF.md](PROOF.md) for the complete constructive proof (using zero choice, zero LEM, and zero Markov's principle) and explicit scope boundaries, and [verify.py](verify.py) for exact zero-float, division-free computational verification.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/spitters-lmcs2005-left-not-right-ap/verify.py`
- Exit status: `0` (`ALL_OK`, `2026-12-24T10:52:59Z`)
- Output summary: `S3_OK order=6 assoc_triples=216 even_odd_min_sep=1`; `FREE_GROUP_OK universe=471 ball_256=16 enc_e=1 enc_x0=6 enc_x0sq=26`; `ALPHA_FAMILY_OK cases=9 hom_pairs=129600 left_pairs=508680 iso_pairs=14400 det3_span=-9`; `ADVERSARY_AND_SUBGROUP_OK nets=6 subgroup_cases=3`; `ALL_OK`.
- External AST audit: `{'floats': [], 'divs': [], 'float_calls': [], 'lines': 560}`.

## Pre-`mkdir` Novelty & Dedup Check

- Local `INDEX.md` / `RESULTS.md` / `targets/`: `0` hits for `spitters`, `0512009`, `almost.periodic`, `loomis`.
- `tools/novelty_grep.py`: `0` relevant hits (6 hits in `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` are for Loomis–Whitney convex-body geometry, unrelated).
- `tools/isitsolved_watch.py query "almost periodic"`: `0` relevant hits (`3` outclaims and `25` reports match "periodic" generically, none related to Spitters/Loomis/constructive almost periodic functions).
- `Crossref` (`10.2168/LMCS-1(3:3)2005`): `200 OK`, CCSD / LMCS, `arXiv` non-exclusive license.
- `OCv2` (`10.2168/LMCS-1(3:3)2005` and lowercase): `[]` (`0` citations returned).
- `arXiv API` (`au:spitters AND ti:almost+periodic`, `all:almost AND all:periodic AND all:constructive`): `0` follow-up or resolving papers found; `cs/0512009v3` (2008-10-07) retains the open question verbatim.
- `search_web`: confirmed no published Brouwerian counterexample or constructive proof resolving Spitters (2005) §5 found in targeted queries.
