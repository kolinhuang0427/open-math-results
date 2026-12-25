# Blind Adversarial Pro Audit — `barcelo-1507.07911-wl-bip-even`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* **11**(4:1) (2015) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 VoR-citation and hygiene defects across `TARGET.md`, `PROOF.md`, and `verify.py` have been cleanly resolved (`vor_url` + `CC-BY-ND 2.0` metadata added, bare `status: candidate` preserved, all raw `pathsjournalrevised.tex` / `L...` / `\cite{BFW}` / `\cite{WL}` replaced with compiled *LMCS* **11**(4:1):1–39 (2015) VoR citations, `HYGIENE_CLEAN`). All mathematical proofs (Lemma 1, Theorem 1(a)–(b), Corollary 1, and Theorem 2 via Lemmas 2–3), compiled VoR provenance, `verify.py` execution (AST-clean), and independent zero-shared-code checks pass cleanly.

---

## 1. Pass-2 Patch Verification

Verified every Pass-1 fix directly against the updated `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **`TARGET.md`:** Preserves bare `status: candidate`, adds `vor_url: "https://lmcs.episciences.org/1602/pdf"` and `license: "CC-BY-ND 2.0"`, and replaces all `pathsjournalrevised.tex` / `L...` / `\cite{BFW}` / `\cite{WL}` / `.tex`-scanned occurrences with exact compiled *LMCS* **11**(4:1):1–39 (2015) VoR citations (`Section 2, The Data Model, VoR p. 4`; `Section 3, Definition 3.1 & semantics, VoR pp. 4–5`; `Section 5, Expressive power of RL, after Proposition 5.4, VoR p. 33`; `Section 5, VoR p. 34`; `Section 6, Conclusions and Future Work, VoR p. 38`; `[3]` and `[8]`).
2. **`PROOF.md`:** Replaces all `pathsjournalrevised.tex` / `L...` / `\cite{WL}` at L3, L6, L8, L18, L20, L122, L164, L210 with compiled VoR citations, `https://lmcs.episciences.org/1602/pdf`, and `CC-BY-ND 2.0`.
3. **`verify.py`:** Replaces `pathsjournalrevised.tex` / `L...` at L5, L12, L492, L1311 with compiled VoR citations (`LMCS 11(4:1) Sec. 3, Def. 3.1, p. 4`; `Sec. 5, p. 34`; `Sec. 3, p. 5`).
4. **Full hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`** (including `\ref`, `\label`, `\cite`, `.tex`, `pathsjournalrevised`, `L[0-9]{2,}`, raw TeX quotes): **`HYGIENE_CLEAN`** (0 hits).

---

## 2. Primary-Source VoR & OA Verification

### Compiled *LMCS* **11**(4:1) (2015) VoR PDF
- **Downloaded & inspected directly:** `https://lmcs.episciences.org/1602/pdf` (resolved from `https://doi.org/10.2168/LMCS-11(4:1)2015`; **39 pages**, SHA-256 `bb82f9c5666f81c5542f34b0a85cf17838d5550c0eeb19e2037c8cdd8cc05a2b`).
- **Venue & OA status:** Pure diamond-OA journal (*Logical Methods in Computer Science*, Vol. **11**(4:1) 2015, pp. 1–39; submitted Apr. 8, 2014, published Oct. 5, 2015; **`CC-BY-ND 2.0`** on p. 39). Full journal version of *LPAR 2013*, pp. 71–85 (`[3]`). No paywalled journal extension exists.
- **Exact verbatim quotes verified directly against compiled VoR PDF:**
  - **Section 2 (*The Data Model*), VoR p. 4:** Undirected-graph representation as symmetric graph database over $\Sigma = \{a\}$ with injective $\kappa$ (matches `TARGET.md` L30 verbatim).
  - **Section 3 (*Walk Logic*), Definition 3.1 & semantics, VoR pp. 4–5:** WL grammar and path/walk semantics (including clauses (1)–(3) for $\exists t^\pi$ and (1)–(2) for $\exists \pi$).
  - **Section 5 (*Expressive power of RL*, after Proposition 5.4), VoR p. 33:**
    > *"We shall now mention other examples: hamiltonicity (H), the existence of an eulerian trail (E), bipartiteness (B), and connected graphs with an even number of nodes (C2). The first two are expressible in WL, while (B) and (C2) are not known to be expressible in WL. We conjecture that they are not."*
    - Matches `TARGET.md` L24 verbatim.
  - **Section 5, VoR p. 34:** Bipartiteness definition and RL odd-size Hamiltonian-path remark (confirmed refuted on non-Hamiltonian $K_{1, 4}$).
  - **Section 6 (*Conclusions and Future Work*), VoR p. 38:**
    > *"Finally, we will also mention that expressibility of bipartiteness in WL is still open (an open question from [8]). We also leave open whether the query that a graph database is a connected graph with an even number of nodes is expressible in WL."*
    - Matches `TARGET.md` L27 verbatim (with `[8]` = Hellings–Kuijpers–van den Bussche–Zhang, *ICDT 2013*, pp. 117–128).

---

## 3. Adversarial Step-by-Step Mathematical Audit

- **§1 Preliminaries & Helper Formulas (`PROOF.md` L11–49) — PASS:** All helper macros (`∃v`, `Edge`, `NeqEdge`, `Reach`, `DegGe2`, `Loopless`, `Connected`, `Exactly2`, `Ge3`, `Empty`) strictly respect WL grammar/semantics (VoR pp. 4–5), keep every $t^\pi$ inside $\exists \pi$, and handle self-loops and empty/small graphs.
- **§2.1 Lemma 1 (3-Bounce Subset Encoding, `PROOF.md` L51–112) — PASS:**
  - Part (1) ($S_2 \subseteq V_2(C)$ via `Mark_2` and $G(v_j)$): $6$-edge core $\{v_j, b_j\}$ isolated by $2$-edge flanks $\{v_j, a_j\} \neq \{v_j, b_j\}$; simple connector paths $P_j$ cap all non-core contiguous runs at $2 + 1 + 2 = 5 < 6$; shifted-offset core matches impossible, forcing $t_1 = p_j + 2$ and $x = v_j$.
  - Part (2) ($S_1 \subseteq V_1(C)$ via `Mark_1` and $H(v_j)$): unique neighbor $u_j$ has $\deg_{C'}(u_j) \ge 2$ since $|V(C')| \ge 3$; $6$-edge core $\{u_j, v_j\}$ (with $v_j$ at odd positions `1, 3, 5`) isolated by $\{u_j, w_j\} \neq \{u_j, v_j\}$; non-core runs capped at $4$ ($|E(P_j)| = 0$), $5$ ($|E(P_j)| = 1$), or $3$ ($|E(P_j)| \ge 2$), all $< 6$, forcing $t_1 = q_j + 3$ and $x = v_j$.
- **§2.2–§2.4 Theorem 1(a) `(B)`, Theorem 1(b) `(C2)`, and Corollary 1 (`MSO_1`) (`PROOF.md` L114–176) — PASS:**
  - $\phi_B$ handles $V = \emptyset$, self-loops, disconnected graphs, $|V(C)| \le 2$, and leaf $2$-coloring from $C[V_2(C)]$.
  - $\phi_{C2}$ handles $|V| = 1, 2$, disconnected graphs, self-loops on $|V| \ge 3$, `First(π, t^π)` linear ordering, `InS` parity alternation, and explicit `Empty` convention for $V = \emptyset$.
  - Corollary 1 cleanly captures order-invariant $\mathrm{MSO}_1$ on connected undirected graphs with $|V| \ge 3$.
- **§3 Theorem 2 (General Directed Graphs: $H_{2r}$ vs $H_{2r+1}$, Lemmas 2–3, `PROOF.md` L178–251) — PASS:**
  - $H_m$ ($m \ge 2$) has $|V_m| = 3m$, underlying cycle $C_{3m}$, and max directed walk length $2$.
  - Lemma 2 exact WL-to-`FO(E)` translation covers all quantifier clauses (including clause 3 of $\exists t^\pi$) and alpha-renaming.
  - Lemma 3 $q$-round EF game ($R_i = 4^{q-i}$, $r = q \cdot 4^q + 1$) verified across all inequalities, ball isomorphism uniqueness, all three Case 1 subcases, Case 2 pigeonhole bound, and final partial directed-graph isomorphism at $R_q = 1$.

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass 2 Re-run, Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/barcelo-1507.07911-wl-bip-even/verify.py` (exit `0`, `0.54s`):
```text
SUITE 1 PASS: WL AST syntax/sort/no-shadow/closedness verified (phi_B, phi_C2, Empty)
SUITE 2 PASS: graphs=38 (2+6+21+9), S2_tests=968 (max_noncore_run=5), S1_tests=123 (max_noncore_run=5)
SUITE 3 PASS: K2_loops_walks=1022, P3_loop_len9_walks=305, K_{1,4}_no_Ham_confirmed
SUITE 4 PASS: exhaustive_n1to4=1098 graphs + 20 witnesses + direct WL-AST body checks + empty-graph check
SUITE 5 PASS: H_m(m=2..11) max_walk_len=2, ball_isos(r=2..5), WL->FO(E) 5 formulas verified, EF ineqs q=0..6, 200 simulated q=2 EF games on (H_66, H_67)
ALL SUITES PASS
```

### Independent AST Audit of `verify.py` (Pass 2)
- Audited all `1666` lines of `verify.py` via Python `ast.walk` for `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`HITS: []`** (`IMPORTS: ['collections', 'itertools']`).

### Independent Zero-Shared-Code Verification (`/tmp/audit4_barcelo_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_barcelo_independent.py` (pure `int`/`tuple`/`set`/`dict` logic, zero floats/division, `0.39s`, exit `0`):
```text
INDEP_ADVERSARIAL_LEMMA1_SHARP5=PASS (K4,C4,barbell,K1_5,double_star)
INDEP_COR1_MSO1_3COL=PASS
INDEP_THM2_EF_Q3_ADVERSARIAL=PASS (q=3, r=193, H_386 vs H_387, games=300)
ALL_INDEPENDENT_BARCELO_CHECKS_PASSED
```
Specifically verified:
1. Adversarial sharp-collision Lemma 1 tests hitting non-core run `5` on `K_4`, `C_4`, barbell (`Mark_2`, all subsets) and double-star (`Mark_1`, all subsets), plus adversarial `w_j = v_{j+1}` and `w_j = w_{j+1}` on `K_{1,5}` (`Mark_1`, all subsets).
2. Independent Corollary 1 `MSO_1` 3-coloring encoding (2 monadic sets via 4 walks) on `C_5` and `K_3 + leaf`.
3. Independent Theorem 2 verification: max directed walk length `2` on $H_2 \dots H_7$, plus 300 adversarial 3-round EF games ($q = 3, r = 193$, $H_{386}$ vs $H_{387}$, 1,158 vs 1,161 nodes) straddling exact boundary offsets $R_{i+1}, R_{i+1}+1, 2R_{i+1}, R_i, R_i+1$.

---

## 5. Final Verdict

**`PASS`** — All mathematical proofs, compiled *LMCS* **11**(4:1):1–39 VoR primary-source citations, OA provenance, hygiene checks, `verify.py` execution, AST audit, and independent zero-shared-code checks pass cleanly. Ready for Gate 3 independent novelty audit.
