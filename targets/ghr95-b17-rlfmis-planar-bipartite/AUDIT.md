# Blind Adversarial Audit (`audit-2`) — `ghr95-b17-rlfmis-planar-bipartite`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `yancouto/p-completeness-compendium` (`content/problems/rlfmis.md`, verbatim `GHR95` B.1.7 p. 225), `mpcvp-cc.txt` (Limaye–Mahajan–Sarma, *Comput. Complex.* 18(3):377–412, 2009, L150–1000), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/ghr95-b17-rlfmis-planar-bipartite/notes/check-2-verify.py`
  Exit code `0`: `PASS` (56 graphs [42 non-bimodal], 121 rounds, 7,130 Lemma 2 checks, 19,388 `CONST_c` checks, 4-cycle bimodalization gadget OK).
- **Pass 1 Verdict:** FAIL (B1: false `"equivalently"` on `PROOF.md` L109 defining $E_H$ via `{a, b} ⊆ J(w)`, which produces non-planar $K_5$ on a 5-spoke planar star and falsifies Lemma 6(2); M1–M5).
- **Pass 2 Verdict:** **PASS** (0 blocking defects; B1 and M1–M5 all cleared cleanly; 1 tiny non-blocking editorial nit on `PROOF.md` L108 noted in §4 for `@scout-5` when setting `status: audited`).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

- **B1 (`PROOF.md` L107 — Definition of $H = (S_1, E_H)$):** **CLEARED.** $E_H := \{\{a_w, b_w\} : w \in W_1\}$ is now defined solely via the two smallest-index elements $a_w < b_w$ of $J(w)$ (valid since $|J(w)| \ge 2$ by Lemma 4 Cor. 2), deduplicated in $\mathsf{AC}^0$. Distinct edges $e \in E_H$ now genuinely have pairwise distinct witness vertices $w_e \in W_1$, making Lemma 6(2)'s minor proof (L142) and Step 5 (L112) airtight.
- **M1 (`PROOF.md` L34–38, L46 — Lemma 2 & Corollary 3 Step 2):** **CLEARED.** Lemma 2 is stated directly for a connected plane DAG on $S^2$ with all sources on $\partial f$ and unique sink $t$, and proved in a single unified Jordan-curve argument via a virtual super-source $p_\infty$ inside $f$ connected to one corner of each source in $S_D$ (eliminating disk-boundary / cut-vertex / Case-2 subtleties).
- **M2 (`PROOF.md` L57 — $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$):** **CLEARED.** Correctly states $O(\log n)$ sequential layers of `LogDCFL` ($\subseteq \mathsf{NC}^2$, depth $O(\log^2 n)$) oracle gates $\implies O(\log^3 n) = \mathsf{NC}^3$ (and $\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{SAC}^2 \subseteq \mathsf{NC}^3$).
- **M3 (`PROOF.md` L159 — MIS citations):** **CLEARED** (distinguishes Luby 1986 $\mathsf{NC}^2$, Goldberg–Spencer *SIDM* 2(3) $\mathsf{NC}^3$ EREW, and *SICOMP* 18(3) $\mathsf{NC}^4$ EREW; tiny mirror nit on L108 noted in §4).
- **M4 (`PROOF.md` L6, L167, L169, L171 — Theorem 2):** **CLEARED.** Clarifies `"at most 2 incoming blocks and at most 2 outgoing blocks (at most 4 transitions)"`, explicitly inserts `NO-OP` vertices $y_1, y_2$ when $|I_1| = 1$ or $|I_2| = 1$ to preserve fan-out $\le 2$, and distinguishes decision (`SAC^2`) from parallel full-set computation (`FSAC^2`).
- **M5 (`PROOF.md` L124 — Lemma 4 Cor. 1):** **CLEARED.** Explicitly notes upward closure of $C'$ in $C_{\mathrm{mid}}$, so vertices in $C'$ lose only non-killing edges from $K$.

---

## 2. Mathematical Soundness Summary

- **Section 1 & Lemma 1 (`PROOF.md` L12–29):** Sound. $\mathsf{L}$ preprocessing (Reingold 2005/2008 components & bipartite double cover $G \times K_2$; Allender–Mahajan 2004 planar embedding) + `min → max` orientation + `AND` on $A$ / `OR` on $B$ gives exact equivalence with (possibly non-bimodal, unbounded-fan-in) planar monotone circuit evaluation.
- **Section 2 — Lemma 2 & Corollary 3 (`PROOF.md` L32–57):** Sound. Automatic bimodality of single-sink one-input-face plane DAGs via $p_\infty$ on $S^2$; $\mathsf{L}$ fan-in/fan-out binary-tree expansion into fan-in-$\le 2$ fan-out-$\le 2$ single-sink one-input-face $\widehat{D}$ (generalized `CONST_c` nodes kept at fan-in $1$, fan-out $1$ temporarily as `NO-OP`); LMS'09 Lemma 4.3 ($\mathsf{L}(\mathsf{PDLP}) \subseteq \mathsf{NL} \subseteq \mathsf{AC}^1$) + Lemma 4.1 ($\mathsf{L}$) + post-unrolling restoration of `CONST_c` (deleting its unique incoming edge in every copy, preserving exact evaluation at the middle copy root even if cutting path $\rho$ visits $(u_0)_{\mathrm{in}}$) + Proposition 5.4 ($\mathsf{AC}^1(\mathsf{LogDCFL}) \subseteq \mathsf{NC}^3$) — every hypothesis checked directly against `mpcvp-cc.txt`.
- **Sections 3–4 — Lemmas 4–7 & Theorem 1 (`PROOF.md` L61–161):** Sound. Monotonicity and sink-independence of $\mathrm{low}_f, \mathrm{high}_f$; zero killing edges leave $K_f$; $|J(w)| \ge 2$ on $W_1$; witness connectedness of $K_f$; unique-face containment $X_j \subseteq R_j$ in $S^2 \setminus C'$; planarity of $H = (S_1, E_H)$ as a minor of $C^*$; shrink $k' \le \frac{48}{49} k$ per round (strict even at $k = 2$, $\le \lfloor \log_{49/48}(n) \rfloor + 1 = O(\log n)$ rounds, strictly shrinking graph size); $\mathsf{NC}^3$ per round $\implies$ deterministic uniform $\mathsf{NC}^4 \subseteq \mathsf{NC}$ for all $n$ targets in parallel.
- **Section 5 — Theorem 2 (`PROOF.md` L165–172):** Sound. Local $\mathsf{L}$ 4-cycle bimodalization gadget $(y_1, v_E, y_2, v_W)$ for $\le 4$ transitions (including all $\Delta(G) \le 5$) feeds LMS'09 Theorem 5.8 (`SAC^2 = AC^1(LogCFL) ⊆ NC^3`, `FSAC^2` for full $I$).

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; reduction, all per-round invariants, shrink bound, and 4-cycle bimodalization verified by independent zero-float computation on 56 graphs / 121 rounds).
- **Established:** Complete resolution of `GHR95 B.1.7` (`RLFMIS`, Miyano 1989, 37 years open):
  1. Unrestricted `RLFMIS` (arbitrary undirected planar bipartite graphs, any maximum degree $\Delta(G)$, without requiring a planar embedding or bipartition on input) lies in **deterministic uniform $\mathsf{NC}^4 \subseteq \mathsf{NC}$**.
  2. For planar bipartite graphs with at most $2$ incoming and $2$ outgoing blocks per vertex in some planar embedding (in particular, all planar bipartite graphs with $\Delta(G) \le 5$), `RLFMIS` decision lies in **$\mathsf{SAC}^2 = \mathsf{AC}^1(\mathsf{LogCFL}) \subseteq \mathsf{NC}^3$** (full set in $\mathsf{FSAC}^2$).
- **Not established:**
  1. Does not place unrestricted `RLFMIS` (arbitrary $\Delta(G)$, vertices with $\ge 6$ alternating transitions) in $\mathsf{SAC}^2$ or $\mathsf{NC}^3$ (only $\mathsf{NC}^4$; whether an $\mathsf{L}$ or $\mathsf{SAC}^2$ direct bimodalization or $\mathsf{LogCFL}$ evaluation exists for non-bimodal `MPCVP` remains open).
  2. Primary source verification relied on the verbatim transcription of `GHR95` B.1.7 in `yancouto/p-completeness-compendium` (`rlfmis.md`) and `mpcvp-cc.txt` (LMS 2009); closed-access full texts of Miyano (1989), Yang (1991), and Delcher–Kosaraju (1995) were not inspected (and the proof is self-contained without Yang 1991 or Delcher–Kosaraju 1995).

---

## 4. Non-Blocking Editorial Nit (Optional Polish for `@scout-5` on `status: audited`)

- `PROOF.md` L108: drop `"; or Goldberg–Spencer, SIAM J. Comput. 18(3):419–427, 1989"` from the `deterministic NC^2` parenthetical (keeping Luby 1986 for $\mathsf{NC}^2$, matching the corrected citation on L159). Also optionally update `TARGET.md` L56 wording (`<= 2 alternating in/out blocks` -> `<= 2 incoming and <= 2 outgoing blocks`).
