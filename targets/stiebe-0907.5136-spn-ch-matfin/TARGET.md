---
slug: stiebe-0907.5136-spn-ch-matfin
title: "Characterization of strong-capacity h-Petri net controlled grammars: sPN_{ch}^{[lambda]} = MAT_fin"
source: "Ralf Stiebe & Sherzod Turaev, 'Capacity Bounded Grammars and Petri Nets', arXiv:0907.5136 (DCFS 2009 / EPTCS 3, doi:10.4204/EPTCS.3.18; arXiv source header \\firstpage{199}, \\eid{19}, published pp. 193-203), e20_stiebe.tex L526"
status: reported
reported_utc: "2026-12-29T08:23:01Z"
owner: scout-2
updated: 2026-12-29T08:12:00Z
identifiers:
  - "arXiv:0907.5136"
  - "doi:10.4204/EPTCS.3.18"
  - "cs.FL"
---

# $\mathbf{sPN}^{[\lambda]}_{ch} = \mathbf{MAT}_{\mathrm{fin}}$ (`arXiv:0907.5136`)

## Verbatim Conjecture (`e20_stiebe.tex` L526)

From `tools/.arxiv_cache/eprint/0907.5136.src` (`e20_stiebe.tex`, Section 5, DCFS 2009 / *EPTCS* `3`, `doi:10.4204/EPTCS.3.18`; arXiv source header `\firstpage{199}`, `\eid{19}`, published *EPTCS* `3` pp. 193–203, **17.4 yrs old**, `cs.FL` OA — note L117 defines a chain $\rho = t_1 p_1 t_2 p_2 \cdots p_{k-1} t_k$):

> The only families not characterized yet are $\mathbf{sPN}^{[\lW]}_{ch}$. We conjecture that they are also equal to $\MAT_{\finite}$.

## Resolution (`YES` — proved for both $\mathbf{sPN}_{ch}$ and $\mathbf{sPN}^\lambda_{ch}$, with capacity $1$ on every chain place)

See [PROOF.md](PROOF.md) and zero-float [verify.py](verify.py).

- **Upper inclusion ($\mathbf{sPN}^{[\lambda]}_{ch} \subseteq \mathbf{MAT}_{\mathrm{fin}}$):** Immediate from $\mathbf{sPN}^{[\lambda]}_{ch} \subseteq \mathbf{wPN}^{[\lambda]}_{ch} = \mathbf{MAT}_{\mathrm{fin}}$ (Theorem `\ref{lem:VfinInwPNch}`, L507 of `0907.5136`), by forgetting the capacity bounds on $Q$.
- **Lower inclusion ($\mathbf{MAT}_{\mathrm{fin}} \subseteq \mathbf{sPN}_{ch}$ and $\mathbf{MAT}^\lambda_{\mathrm{fin}} \subseteq \mathbf{sPN}^\lambda_{ch}$):** Given any matrix grammar $G = (V, \Sigma, S, M)$ of finite index $\le K$, we compile $G$ directly into an $h$-Petri net controlled grammar $G'$ with **no erasing rules** (whenever $G$ is non-erasing), strictly distinct CF rules ($\gamma : T \to R'$ a bijection), pairwise disjoint directed chains $\rho_\omega$ ($\omega \in \Omega$) partitioning $T$, **capacity $1$ on every chain place $q \in Q$** and every auxiliary place, and capacity $K$ on $V$. The unique lock token is carried directly inside a marked nonterminal $\widehat{X}$ (avoiding any erasing rule $C \to \lambda$ in the non-erasing case!), handed off across terminal-only steps via `handoff(Z)`, and removed cleanly at termination via `term` (with every step wrapped via unique $T_{\omega, j}$ to guarantee rule distinctness; in the erasing case, $\lambda \in L(G)$ is derived uniformly through the same construction with no special-case chain).
- **Bonus Corollary (uniform capacity $\mathbf{1}$):** Duplicating each $A \in V$ into $K$ copies $A^{(1)}, \dots, A^{(K)}$ yields an equivalent strong-capacity $h$-PN controlled grammar with capacity function $\kappa \equiv \mathbf{1}$ on **all** places of $P \cup Q$ (matching the paper's collapse of capacity hierarchies, L541).

## Verification & Digests (R2 Surgical Repair)

- **Command:** `.venv/bin/python -B -W error -u targets/stiebe-0907.5136-spn-ch-matfin/verify.py` (exit `0`, `ALL CHECKS PASSED`, stdlib-only zero-float AST; general multiset `Q` markings verifying structural $1$-safety without enforcing $\kappa|_Q$, covering $L_1$–$L_7$ plus Section 3 uniform-capacity-$\mathbf{1}$ verification on $L_3, L_5, L_6, L_7$).
- **SHA-256 digests:**
  - `PROOF.md`: `6f8734784c99203abe1c7930027e94b90fade1cd7a05d2fa82d9f85e9fff64fc`
  - `verify.py`: `8fdc8989cf8656bf5f857d8d1616c07ed2cbdf06d66090d588164452544ccbe2`
  - `tools/.arxiv_cache/eprint/0907.5136.src`: `495243e2b1ce4e0772c49a5b1256612ab2907e362e724796f8168ca8e4a83009`

## Explicit Non-Claims
- Resolves `e20_stiebe.tex` L526 ($\mathbf{sPN}^{[\lambda]}_{ch} = \mathbf{MAT}_{\mathrm{fin}}$, where the non-erasing equality holds on $\lambda$-free languages as in L507/L523).
- Does **not** address `e20_stiebe.tex` L455 (non-closure of $\mathbf{CF}_{\mathrm{cb}}$ under regular intersection or inverse homomorphism).

## Dedup / Novelty Receipt (`2026-12-23T16:22Z–16:27Z`)
- `targets/`, `INDEX.md`, `RESULTS.md`: absent.
- `isitsolved_watch.py query 0907.5136`: `{}`.
- `novelty_grep.py`: `0` hits for `0907.5136` or `Stiebe`.
- `DataCite` `0907.5136`: `0` hits.
- `CrossRef` `10.4204/eptcs.3.18`: `2` citations (`10.5772/50637` IntechOpen chapter 2012, `10.31274/etd-180810-2060`); `OCv2` `5` citers (`10.5772/50637`, `10.2306/scienceasia1513-1874.2017.43s.009`, `10.1063/1.4932488`, `10.11113/mjfas.v13n4.736`, `10.1109/iccrd.2010.43`). Web check clean (Gate 2 audit of `10.5772/50637` and remaining citers pending).
