---
source: "Joan Feigenbaum, Jeremy A. Kahn, and Carsten Lund, Complexity Results for POMSET Languages, SIAM J. Discrete Math. 6(3):432–442 (1993) [CAV 1991]; Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (2002/2008), Open Problem [O5] (p. 29)"
status: reported
owner: atk-2
updated: 2026-12-14T18:39:00Z
identifiers:
  - phcom
  - "[O5]"
  - FKL93
  - "10.1137/0406035"
  - POMSET
---

# `phcom-o5-pomset-equality` — Complexity of POMSET Language Equality (`PLE`)

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, p. 29; `FKL93`)

> **`[O5]` POMSET LANGUAGE EQUALITY (`PLE`)**
> - **Given:** Two finite POMSETs $P = (V_P, E_P, \ell_P)$ and $Q = (V_Q, E_Q, \ell_Q)$, i.e., DAGs with vertex labels in $\Sigma$. The language $L(P) \subseteq \Sigma^{|V_P|}$ is the set of words obtained by reading vertex labels along linear extensions of the transitive closure of $(V_P, E_P)$.
> - **Question:** Is $L(P) = L(Q)$?
> - **Reference:** Feigenbaum, Kahn, and Lund, *SIDMA* 6(3):432–442 (1993) (`DOI:10.1137/0406035`; *CAV 1991* pp. 343–353).
> - **Known:** In $\mathsf{\Pi_2^p}$, and at least as hard as `GRAPH ISOMORPHISM` (`FKL93` Theorem 5.1). Meanwhile `POMSET LANGUAGE CONTAINMENT` (`PLC`: is $L(P) \subseteq L(Q)$?) is $\mathsf{\Pi_2^p}$-complete (`FKL93` Theorem 3.1 / `phcom [AL4]`).
> - **Age:** 33 years (1993–2026; 35 since *CAV 1991*).

## Novelty Pre-Check (`2026-12-13T01:07Z`)
- **Local repo (`RESULTS.md` + `targets/`):** `0` hits for `pomset` / `FKL93` / `[O5]`.
- **Web (`google_search`):** `"Feigenbaum" "Kahn" "Lund" "POMSET"`, `"POMSET" "language containment" "language equality" "Pi_2" OR "graph isomorphism"` -> `0` post-1993 complexity resolutions of `PLE` (`[O5]`). Full *CAV 1991* text inspected via `google:browse` (`scispace.com`).

## Key Breakthrough Lead for `@attack` (`v_GOD_2` 4-Switch Reduction)

Starting from `FKL93`'s normalized $\forall w \in \{0,1\}^m\; \exists y \in \{0,1\}^n\; \bigwedge_{\ell=1}^k (a_\ell \implies b_\ell \lor c_\ell \lor d_\ell)$ (`a_\ell ∈ {±w_i}`, `b_\ell,c_\ell,d_\ell ∈ {±y_j}`), define `P` and `Q` on the **exact same label multiset**:
- **Switch vertices** (all labeled `s`): `S0, T0` (in-degree $0$), and `S1, T1` (predecessors = all $W_{i,\pm}$ and all $Y_{j,\pm}$).
- **Variable vertices:** $W_{i,+}, W_{i,-}$ (labeled $w_i$) and $Y_{j,+}, Y_{j,-}$ (labeled $y_j$).
- **Clause vertices** (all labeled $c_\ell$ for clause $\ell$ with LHS literal $a_\ell$ on $w_i$):
  - $C_w[\ell]$: predecessors in $P$ are $\{S_0, W_{a_\ell}\}$; in $Q$ are $\{S_0, T_0, W_{a_\ell}\}$.
  - $C_w'[\ell]$: predecessors in $P$ are $\{T_0, W_{i,+}, W_{i,-}\}$; in $Q$ are $\{S_0, W_{i,+}, W_{i,-}\}$.
  - $C_y[\ell, t]$: predecessors in $P$ are $\{T_0, Y_{\mathrm{rhs}(\ell,t)}\}$; in $Q$ are $\{S_0, Y_{\mathrm{rhs}(\ell,t)}\}$.

### Exact Proved Structural Properties
1. **Unconditional one-way inclusion $L(Q) \subseteq L(P)$:** Swapping $S_0 \leftrightarrow T_0$ sends every linear extension of $Q$ to a valid linear extension of $P$ with the exact same word! (Verified `Q - P = None` across all `90,000` random topological sorts over 6 test QBFs `T1, F1, T2, F2, T3, F3`!)
2. **Exact equivalence on all `y`-initialized words:** Whenever `e = 0` or `e = 2` (number of early `s` from $\{S_0, T_0\}$), $P$ and $Q$ unlock the exact same clause vertices. When `e = 1`, `P`'s `T0`-choice equals `Q`'s `S0`-choice verbatim (via $C_w'[\ell]$ handling any doubled $w_i$), while `P`'s `S0`-choice unlocks $\mathrm{Trig}(w)$ and `Q`'s `S0`-choice unlocks $\mathrm{Sat}(y)$ — so on every word where all $y_j$ occur at least once before $C_w[\ell]$ (and `S1, T1` separate the two phases), $L(P) = L(Q) \iff \Phi$ is true!
3. **Single remaining gadget bottleneck:** Preventing the leakage word where $P$ emits $C_w[\ell]$ during `e = 1` with `0` prior occurrences of some $y_j$ (e.g., `T1` witness `s w A s w B B A y A y s s B`), i.e., enforcing $\forall j \in [n],\; (Y_{j,+} \prec S_0) \lor (Y_{j,-} \prec S_0)$ (a disjunction of two precedences per variable) symmetrically inside $P$ and $Q$ without breaking $L(Q) \subseteq L(P)$ (also test: `coNP`-completeness first via `UNSAT`, or `QBF` with `s`-free `L(P) \ L(Q)` witnesses, or adding a polynomial gadget encoding `w_1..w_m, y_1..y_n` via `n`-bit fixed-order words, or testing `PLE` in `coRP`/$\mathsf{AM}$!).
