# Blind Adversarial Pro Audit — `ganian-stacs2011.404-edp-mso1-alt`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *STACS 2011 / LIPIcs* **9**:404–415 VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (Final)  
**Verdict:** **`PASS`**

---

## 1. Executive Summary

The target resolves **Question 19** of **Robert Ganian, Petr Hliněný, and Jan Obdržálek**, *"Clique-width: When Hard Does Not Mean Impossible"*, *STACS 2011*, *LIPIcs* **9**:404–415 (2011), `doi:10.4230/LIPIcs.STACS.2011.404`, Section 4 (*Edge-disjoint paths*), p. 414, in the affirmative (**`YES`**) for both finite simple digraphs (Theorem 17) and finite simple undirected graphs (Corollary 18):

- **Theorem 1 (Directed simple digraphs, $\Phi_k^{\mathrm{dir}}$):** $C_{\mathrm{dir}} = k(k-1)+1$ color sets and $k^3 + k + 1$ existentially quantified vertex-set variables (zero edge-set variables), prenex prefix $\exists(\text{sets})\;\forall(\text{sets, verts})\;\exists(\text{sets, verts})\;\forall(\text{verts})\;\psi_{\mathrm{QF}}$, giving **full (FO+MSO) alternation depth $4$** ($\Sigma_4$) and **MSO set-quantifier alternation depth $3$** ($\Sigma_3^{\mathrm{MSO}}$) for every $k \ge 1$.
- **Theorem 2 (Undirected simple graphs, $\Phi_k^{\mathrm{und}}$):** $C_{\mathrm{und}} = 2k(2k-1)+1$ color sets and $4k^3 + 2k^2 + 1$ existentially quantified vertex-set variables (zero edge-set variables), prenex prefix $\exists(\text{sets})\;\forall(\text{sets, verts})\;\exists(\text{verts})\;\psi_{\mathrm{QF}}$, giving **full (FO+MSO) alternation depth $3$** ($\Sigma_3$) and **MSO set-quantifier alternation depth $2$** ($\Sigma_2^{\mathrm{MSO}}$) for every $k \ge 1$.

All Pass-1 (`#2495`) surgical fixes are verified in Pass 2 (`#2497`):
1. **`TARGET.md` frontmatter:** Explicit `vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.404/LIPIcs.STACS.2011.404.pdf"`, `license: "CC-BY-NC-ND 3.0"`, and `venue: "STACS 2011 (LIPIcs vol. 9, pure OA VoR, CC-BY-NC-ND 3.0)"` added; bare `status: candidate` preserved.
2. **`PROOF.md`:** L8 and Remark 2 (L159) accurately clarify that self-loops are excluded by simplicity (VoR §2, p. 405), while explaining the exact behavior if self-loops were permitted (Theorem 1 holds verbatim; in Theorem 2 a self-loop can enter at most one $D_i^{\mathrm{und}}$, or is excluded by conjoining $x \neq y$ to $E_i^{\mathrm{und}}(x, y)$ at zero alternation cost). L59 adds `(immediately impossible if s_i = t_i, so m >= 1)` for $m = 0$ airtightness; L158 expands `Courcelle–Makowsky–Rotics (2000; Ref. [3] of Ganian et al.)`.
3. **`verify.py`:** L16 adds `"Dec" + "imal"` and `"Frac" + "tion"` to `self_audit`'s `bad_names`; re-executed cleanly under `-B -W error -u`.

---

## 2. Primary-Source, Compiled VoR, & OA Verification

- **Compiled VoR PDF:** `https://doi.org/10.4230/LIPIcs.STACS.2011.404` resolves to `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2011.404`, with official VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.404/LIPIcs.STACS.2011.404.pdf` (12 pp., pp. 404–415, SHA-256 `1320752008013415affceefb259feedf5beb36204738a7e8b8fb66a64e3f4c25`).
- **OA License:** `Creative Commons Attribution-NonCommercial-NoDerivs 3.0 Unported license` (`CC-BY-NC-ND 3.0`, `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`).
- **No paywalled journal extension:** Confirmed via web search and VoR p. 415 Ref. [11] (Ganian–Hliněný–Obdržálek's *European Journal of Combinatorics* **34**(3):680–701 (2013) is the earlier paper already cited as Ref. [11] *"Submitted, 2010"*, not a journal extension of *STACS 2011*).
- **Exact primary-source verification (read all 12 pages of VoR PDF):**
  - **Question 19 (VoR §4, p. 414):** Matches `TARGET.md:21` verbatim character-for-character.
  - **Section 2 (p. 405), Definition 15 (p. 412), Definition 16 (p. 413), Theorem 17 (p. 413), Corollary 18 (p. 414):** Simple graphs and simple digraphs (no loops or parallel edges; anti-parallel arcs permitted in simple digraphs); one-sorted $\mathrm{MSO}_1$ with vertex and vertex-set variables and binary `arc`/`edge` predicate (no edge-set quantification); $2k$ free vertex variables $s_1, \dots, s_k, t_1, \dots, t_k \in V(G)$ allowing arbitrary terminal coincidences ($s_i = t_i, s_i = s_j, t_i = t_j, s_i = t_j$).

---

## 3. Mathematical Audit of `PROOF.md`

- **Theorem 1 (Directed simple digraphs):** Soundness (Steps 1–4) and Completeness (total-length-minimal $(P_1, \dots, P_k)$, forward-chord observation, conflict graph $H^+$ with $\Delta(H^+) \le k(k-1)$ and greedy coloring $C_{\mathrm{dir}} = k(k-1)+1$, backward-arc filtering via $\psi_{\mathrm{min}}$ and unique-cut $\psi_{\mathrm{disj}}$) are completely sound and watertight on all finite simple digraphs and all terminal coincidences ($s_i = t_i$, $s_i = s_j$, $t_i = t_j$, $s_i = t_j$, anti-parallel arcs, backward arcs, forward chords).
- **Theorem 2 (Undirected simple graphs):** Soundness and Completeness ($\Delta(H^+) \le 2k(2k-1)$, $C_{\mathrm{und}} = 2k(2k-1)+1$, symmetric $E_i^{\mathrm{und}}(x, y)$ yielding $E(D_i^{\mathrm{und}}) = E(P_i)$ identically on simple graphs) are completely sound and watertight.
- **Prenex normal form & alternation depths:** Verified for every $k \ge 1$ (including $k = 1$ where $\psi_{\mathrm{disj}}$ is empty); because $k \ge 1$ and $s_1 \in V(G)$, both $V$ and $2^V$ are nonempty and all bound variables are disjoint across conjuncts, so the prenex merges preserve exact equivalence and yield fixed depths $\Sigma_4 / \Sigma_3^{\mathrm{MSO}}$ (directed) and $\Sigma_3 / \Sigma_2^{\mathrm{MSO}}$ (undirected).

---

## 4. Verification & Independent Re-Check

### 4.1 Target `verify.py` (Pass 2)
Executed `.venv/bin/python -B -W error -u targets/ganian-stacs2011.404-edp-mso1-alt/verify.py` (exit `0`, `0.11s`). Verbatim stdout:
```text
AST_CLEAN lines=1146
CHECK1_PRENEX_OK: dir=EAEA(4)/EAE(3) und=EAE(3)/EA(2) for k=1..4
CHECK2_DIR_AST_OK: adv_yes=9 full_phi1_n2=16
CHECK3_DIR_EXHAUSTIVE_SOUNDNESS_N3_OK: checked=410 accepted=278
CHECK4_DIR_RAND_OK: yes=211 no=167
CHECK5_UND_OK: adv_yes=4 rand_yes=167 rand_no=122
CHECK6_PRENEX_EQUIV_OK: phi_d1_prenex=16 elapsed_ms=85
ALL_CHECKS_PASSED
```

### 4.2 Independent AST & Hygiene Checks (Pass 2)
- **AST audit on `verify.py`:** `LINES: 1146`, `IMPORTS: ['ast', 'builtins', 'collections', 'itertools', 'random', 'time']`, **`HITS: []`** (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `eval`, or `exec`).
- **Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`:** **`HYGIENE_HITS: []`** (0 raw `.tex`, `L...`, `\textsf`, `\emph`, `\cite{`, `\ref{`, `source/`, or `notes/` hits).

### 4.3 Independent Zero-Shared-Code Verifier (`/tmp/audit4_ganian_independent.py`)
Zero-import, zero-float/division independent checker (`INDEP_AST_HITS: []`, exit `0`) covering: full brute-force $\Phi_1^{\mathrm{dir}}$ on all 64 simple $3$-vertex digraphs (192 cases), full brute-force $\Phi_1^{\mathrm{und}}$ on all $2$-vertex undirected graphs (8 cases), forced $r=1 > 0$ backward-arc collision $(3, 1) \in D_0 \cap E(P_1)$ on $n = 5$, self-loop nuance on Theorem 2, exact tightness $\deg_{H^+}(0) = 6 = k(k-1)$ for directed $k = 3$, and Menger-tight NO + $k = 3$ all-shared-endpoints YES instances. Verbatim stdout:
```text
INDEP_1_PHI1_DIR_N3_FULL=PASS (cases=192)
INDEP_2_PHI1_UND_N2_FULL=PASS (cases=8)
INDEP_3_BACKWARD_ARC_R1_SHARED_IN_D0_AND_P1=PASS
INDEP_4_SELFLOOP_THEOREM2_NUANCE_CONFIRMED=PASS ((1,1) in D_0^und, disjoint from D_1^und)
INDEP_5_TIGHT_CONFLICT_DEGREE=PASS (dir k=3 deg_H+(0)=6)
INDEP_6_MENGER_AND_K3_SHARED_ENDPOINTS=PASS
ALL_INDEPENDENT_GANIAN_CHECKS_PASSED
INDEP_AST_HITS: []
```

---

## 5. Verdict

**`PASS`** — Primary source, compiled *STACS 2011 / LIPIcs* **9**:404–415 VoR metadata (`vor_url`, `CC-BY-NC-ND 3.0`, no paywalled journal extension), mathematical proof (`TARGET.md`, `PROOF.md`), and verification (`verify.py` + independent zero-import checker) are all completely verified and clean. Ready for Gate 3 novelty audit.
