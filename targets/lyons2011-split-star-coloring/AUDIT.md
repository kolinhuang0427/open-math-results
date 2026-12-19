# Blind Audit: `targets/lyons2011-split-star-coloring`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Audited Proof Version:** Antipodal-Double + $Q$-signature `3-SAT` proof currently on disk in `TARGET.md` and `PROOF.md` (v2 `#1183`)
- **Verdict:** **PASS (v2 re-audit)** (written proof, internally audited; primary source verified verbatim from `arXiv:2008.09415v6`; independently verified by exact zero-float CP-SAT and raw star-forest checking)

## 1. Resolution of v1 Blind Audit Findings

Both findings from v1 (`#1153`) and the `verify.py` runtime trim (`#1165`) have been cleanly and completely fixed in v2 (`#1183`):
1. **Lemma 4 Soundness (`PROOF.md` L191):** Corrected the in-neighborhood of $b_P$ in $K_0$ from $P \cup \{a_4\}$ to **$P \cup \{b_L, a_4\}$**, and cleanly eliminated $b_L$ via $t_i \in B_{\mathrm{var}, i}$ with $t_i \to_T b_L$ (non-free, Rule 5), yielding $c_i \in P \cup \{a_4\}$ and hence $c_i \in \{p(t_i), p(f_i)\}$ via $h_i \in B_{\mathrm{var}, i}$ (L192). Airtight.
2. **Bibliographic attribution (`TARGET.md` L10/L29 & `PROOF.md` L5/L18):** Added missing 6th coauthor **Siani Smith** for `arXiv:2008.09415v6` (Bok, Jedličková, Martin, Ochem, Paulusma, & Smith, rev. Jan. 29, 2026).
3. **`verify.py` runtime trim:** Trimmed Stage 3/4 to 12/12 SAT/UNSAT formulas (up to `4-var`, $N = 133, |V| = 276$) + Stage 5 direct raw no-tournament Star-$N$-Coloring SAT so `verify.py` completes cleanly with exit `0`, **`ALL CHECKS PASSED`**.

## 2. Primary Source & Complete Proof Audit

- **Primary source (`arXiv:2008.09415v6`, `arxiv5plus.tex` L183–189, L916–918, L928–930):** Verbatim match on Open Problem `\ref{o-split}` (Lyons 2009 / *DAM* 2011: `Star Colouring` on split graphs), Open Problem `\ref{o-2p2}`, and Theorem `\ref{t-star}`(i) (closing the **unique missing graph $H = 2P_2$** to complete the full $H$-free dichotomy for `Star Colouring`: in $\mathsf{P}$ iff $H \subseteq_i P_4$, $\mathsf{NP}$-complete otherwise). Scope exclusions honestly exclude `Acyclic Colouring` on $2P_2$-free graphs and fixed-$k$ `Star $k$-Colouring`.
- **Complete 4-lemma proof verified 100% airtight:**
  - **Lemma 1 (Exact Tournament Characterization):** For any split graph $G = (K \sqcup I, E)$ with $|K| = N \ge 1$ and $|N_G(w)| < N$, $\omega(G) = N$ and $\chi_s(G) = N \iff$ there exists a tournament $T$ on $K$ where every $w \in I$ has a witness $c \in K \setminus N_G(w)$ beating all of $N_G(w)$ (no $2$-cycle in $D \iff$ no $2$-colored $P_4$).
  - **Layer 1 ($T_{\mathrm{gad}}$ on $K_0$, $M_0 = 5n + m + 7$) & Lemma 2 (`P1, P2, P3` on $T_{\mathrm{base}}$ on $U = K_0 \sqcup Q$):** Every unordered pair receives a unique orientation; `(P1)` transitive-triangle enclosure in $U \setminus L$, `(P2)` $p(\ell) \to h_i \to \ell$, and `(P3)` in-neighborhood antichain $N_b^-(x) \not\subseteq N_b^-(y)$ all verified line-by-line.
  - **Layer 3 ($T_0$ $2M_0$-regular Antipodal Double on $K = U \sqcup U' \sqcup \{\star\}$, $N = 4M_0 + 1 = 20n + 4m + 29$) & Lemma 3 (100% Antipodal Rigidity):** Claims 3.1, 3.2 ($\pi(\star) = \star$), 3.3 ($\pi(x') = x'$ and $\pi(x) \in U$), and 3.4 ($\pi(x) = x$) unconditionally force $\pi \equiv \mathrm{id}_K$ and lock every non-free pair $\binom{K}{2} \setminus E_{\mathrm{free}}$ to $T_0$.
  - **Lemma 4 (Completeness & Soundness):** Explicit $T_\alpha$ satisfies all $N + n + m$ hyperedges; Soundness (with patched L191) forces consistent truth assignment $\alpha$ satisfying every clause $C_j$.

## 3. Independent Zero-Float Verification

- **Independent pure-`int` + OR-Tools CP-SAT verification (written & executed before inspecting `verify.py`):**
  - Lemma 1: 50/50 random split graphs (`N=4..7`) matched raw Star $N$-Coloring CP-SAT forbidding all $2$-colored $P_4$'s (`0` mismatches).
  - Lemma 2 (`P1`–`P3`) & Lemma 3 (Antipodal Rigidity): Exhaustive CP-SAT on `N = 53` (`n = 1, m = 1`, locking vertices only) proved **INFEASIBLE** to deviate from $T_0$ on any non-free pair.
  - Lemma 4 End-to-End: Raw Tournament CP-SAT (zero rigidity hints) + direct star-forest checker on raw split graph $G_\Phi$ confirmed exact equivalence on `UNSAT_1var` (`N=57`), `SAT_2var` (`N=77`), `UNSAT_2var` (`N=85`), and `SAT_3var` (`N=105, |V|=217`).
- **Target `verify.py` (v2):** Pure `int` + `Cadical195`, AST zero-float / zero-complex / zero-`ast.Div`; ran `.venv/bin/python -B -W error -u targets/lyons2011-split-star-coloring/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (Stage 2 `60/60`, Stage 3/4 `12/12` formulas up to `4-var` $N = 133, |V| = 276$, Stage 5 direct raw no-tournament Star-$N$-Coloring SAT).
