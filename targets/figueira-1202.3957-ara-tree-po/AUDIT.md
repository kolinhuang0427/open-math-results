# Blind Adversarial Pro Audit — `figueira-1202.3957-ara-tree-po`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, the compiled *LMCS* Vol. **8**(1:22) (2012), pp. 1–43 VoR PDF, and public arXiv API metadata; did not read `notes/` or edit target files).  
**Pass:** 3 (re-audit after Pass-1 and Pass-2 `NEEDS_FIX`)  
**Verdict:** **`PASS`** — Every Pass-1 and Pass-2 blocking defect is cleanly resolved. `PROOF.md` is **100% mathematically sound** across all lemmas (Lemmas 1–6), Theorem 1, and Corollary 1, answering Open question 3.24 of Diego Figueira (*LMCS* Vol. **8**(1:22), 2012, p. 19) for all $(b, c)$-tree-like domains with complete, honest `## Scope and Non-Claims`. `TARGET.md` aligns verbatim with the compiled *LMCS* VoR PDF (dates, `CC-BY-ND 2.0`, Open question 3.24), places `source`/`vor_url`/`license` at top level alongside `identifiers:`, preserves bare YAML `status: candidate` and `owner: scout-3`, and has zero leaks. `verify.py` is dead-code-free, pure-integer (`IMPORTS: ['ast']`, `EXT_AST_HITS: []`, `AST_SELF_AUDIT=PASS`), exits `0`, leaves `0` `__pycache__`, and agrees completely with our independent zero-import verifier (`/tmp/audit4_figueira_independent.py`, `INDEP_AST_HITS: []`).

---

## 1. Primary-Source & Compiled VoR PDF Verification

- **Compiled VoR PDF:** `https://lmcs.episciences.org/907/pdf` (HTTP 200, 43 pages, PDF 1.5; SHA-256 `f727d385fe4897290b27dae03b847c101a23f3b667d913dc01a674f8e2e32d8b`).
- **Header Dates, License, & Identifiers (PDF pp. 1 & 43, arXiv API verified):**
  - Diego Figueira, *"Alternating register automata on finite data words and trees"*, *Logical Methods in Computer Science* (**LMCS**), **Vol. 8 (1:22) 2012, pp. 1–43** (`doi:10.2168/lmcs-8(1:22)2012`).
  - VoR PDF p. 1 dates: `Submitted Nov. 5, 2010`, `Published Mar. 10, 2012` — exact match in `TARGET.md`.
  - Preprint `arXiv:1202.3957v2` (arXiv API): `PUBLISHED: 2012-02-17T16:38:10Z`, `UPDATED: 2012-03-07T23:57:49Z` — exact match in `TARGET.md`.
  - License (VoR PDF p. 43): `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC-BY-ND 2.0`) — exact match at top-level YAML `license: "CC-BY-ND 2.0"` alongside `vor_url: "https://lmcs.episciences.org/907/pdf"`, bare `status: candidate`, and `owner: scout-3`.
- **Exact Statement & Framework Alignment (LMCS pp. 7–13, 17–20, 43):**
  - **Open question 3.24** (VoR p. 19) and `[25]` Kruskal (1960) (VoR p. 43): verbatim match.
  - **WSTS framework** (Proposition 2.7 & Lemma 2.8, p. 8) and **`ARA(guess, spread, <)` semantics** (Definition 3.1 p. 10; Figure 2 & eqs. (3.1)–(3.16) pp. 11–12, 17): exact match.
  - **Scope honesty:** Restriction to $(b, c)$-tree-like domains ($b \in \{2, 3, \dots\} \cup \{\omega\}$, $c \in \{1, 2, \dots\} \cup \{\omega\}$) is clearly disclosed in `## Scope and Non-Claims`, explicitly excluding non-meet lower-semilinear posets, arbitrary irregular/finite-height tree-like posets lacking uniformity/closure under the 4-case extension & colimit moves, fixed-domain constants, `ATRA` over tree-like data domains, and primitive-recursive complexity bounds.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma and theorem step is **100% mathematically sound**:
- **Lemma 1 (Meet Stabilization):** Airtight.
- **Lemma 2 (Meet-Closure in $\mathcal{F}_{b,c}$):** Pairwise meets close under all finite meets ($(x \wedge y) \wedge z \in \{x \wedge y, x \wedge z\}$), $|\mathrm{cl}(S)| \le 2|S| - 1$, root/degree bounds respected, subforest closure exact.
- **Lemma 3 (WQO and Decidability of $\ll$):** Clean `ROOT`-attachment reduction to Kruskal's Tree Theorem on finite rooted unordered trees over finite $(\Sigma', \le)$; bottom-up DP + bipartite matching is exact.
- **Lemma 4 (4-Case Extension Lemma):** All 4 cases / 7 subcases (`1`, `2a`, `2b`, `3a`, `3b`, `4a`, `4b`) are mutually exclusive, exhaustive, preserve $\mathcal{F}_{b,c}$, and extend $f$ meet-preservingly with $h(e') = d$.
- **Lemma 5 (Effectiveness & Colimit Realization):**
  - Part (1) now handles both $F_0 = \emptyset$ ($\Delta_1 = \emptyset$ moving step) and $F_0 \neq \emptyset$, proving the converse via the non-circular 1-step combinatorial colimit insertion on $G := F_1$ with live subforest $F_0$ to form a joint forest $G^+ \in \mathcal{F}_{b,c}$ containing both $F_1$ and $e'$ before applying Definition 1(1).
  - Part (2) handles all subcases (including $F_0 = \emptyset$ root reuse preserving $\#\mathrm{roots} \le c$ even at $c = 1$, dead-child subdivision in 4a, dead-component reuse in 3b, uniqueness of child $z$ with $T_{G_j}(z) \cap F_0 = \{u \in F_0 : u \ge y_0\}$ in 2b/4b) AND explicitly constructs the accepted finite data word $w \in \mathrm{Words}(A \times D)$ satisfying $\mathrm{type}_w(i) = \alpha_i$ (`|w| = m` for $\alpha_m = \overline{\triangleleft}$, `|w| = m + 1` with dummy pad for $\alpha_m = \triangleleft$).
  - Remark after Lemma 5 cleanly introduces the explicit discrete stretching embedding $g'(b_1 \cdots b_k) = (0, 0, b_1, 0, \dots, b_k, 0)$ on $\{0, \dots, b-1\}^*$ / $\mathbb{N}^*$.
- **Lemma 6 (Reflexive Downward Compatibility):** All 4 rule groups verified, including Item 2 `spread(q_2, q_1)` covering both $q_2 \neq q$ (incl. $e'' = e$) and $e'' \neq e$ (by injectivity of $f$), and Items 3–4 explicitly proving $F_1^+ = \mathrm{cl}(\mathrm{data}(\tau'))$ (no spurious Steiner nodes).
- **Theorem 1 & Corollary 1:** Immediate from Proposition 2.7 and Lemma 2.8 (LMCS p. 8) using Lemmas 3, 5, and 6 (note Corollary 1 holds *a fortiori*, since binarizing high-degree nodes and adding a fresh root below multiple components outside the active set actually makes emptiness identical across all $b \ge 2, c \ge 1$).

---

## 3. Pass-3 Verification, AST, Hygiene, & Clean-Room Independent Outputs

### 3.1 Target `verify.py` (Pass 3)
Executed `.venv/bin/python -B -W error -u targets/figueira-1202.3957-ara-tree-po/verify.py` (exit `0`). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS
KRUSKAL_EMBED_DP_OK pairs=49
LEMMA4_ALL_7_SUBCASES_OK checks=60
LEMMA5_COLIMIT_OK checks=11
SPREAD_AND_EMPTY_F0_OK checks=3
STRETCH_EMBED_OK words=10
ARA_WSTS_OK star3_steps(2,1/3,1/w,1)=(367/371/371) gs_steps(unsat/sat)=(600/697) rdc_checks=(160/228)
ALL_CHECKS_PASSED
```
- **Packaging / `__pycache__` / `CONTESTED.md`:** `0` `__pycache__`/`.pyc`; no `CONTESTED.md`; bare YAML `status: candidate` and `owner: scout-3` preserved; relative links only, zero `file://`.
- **External strict AST & scope check:**
  ```text
  LINES: 1064
  IMPORTS: ['ast']
  EXT_AST_HITS: []
  ```
  Verified `apply_slot()` (L313–326) is clean (duplicate `"empty"` block removed, `if kind == "1":` restored) while `colimit_insert()` (L544–551) retains its valid `"empty"` branch; zero undefined names or dead branches remain.

### 3.2 Hygiene Grep (Pass 3)
```text
TARGET.md:4: ['scout-3'] | owner: scout-3
TOTAL_HYGIENE_MATCHES: 1
```
Zero leaks remain (sole match is the required preserved YAML header `owner: scout-3`).

### 3.3 Clean-Room Independent Verification Script (`/tmp/audit4_figueira_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_figueira_independent.py` (zero-import pure-integer script, `INDEP_AST_HITS: []`, exit `0`):
```text
INDEP_1_KRUSKAL_100_PAIRS=PASS
INDEP_2_LEMMA4_STRICT_SUBEMBEDDING_ALL_7_CASES=PASS (cases=['1', '2a', '2b', '3a', '3b', '4a', '4b'])
INDEP_3_SPREAD_EDGE_CASES_RDC=PASS
INDEP_4_BINARIZATION_PAIRWISE_PRESERVATION=PASS
INDEP_5_EMPTY_F0_COLIMIT_C1=PASS
ALL_INDEPENDENT_FIGUEIRA_CHECKS_PASSED
```

---

## 4. Pass-1 -> Pass-2 -> Pass-3 Disposition Summary

| Blocking Item | Final Status (Pass 3) |
| --- | --- |
| `PROOF.md`: Lemma 5(1) joint-forest converse, $F_0 = \emptyset$ moving step, finite data-word $\mathrm{type}_w(i)$ padding, Lemma 6 `spread` ($e''=e, q_2 \neq q$) & no-spurious-Steiner justification, `Figure 2` typo, `g'` remark, Scope wording | **RESOLVED** (Pass 2) |
| `TARGET.md`: top-level `source`/`vor_url`/`license` alongside `identifiers:`, preserve bare `status: candidate` & `owner: scout-3`, strip `isitsolved`/`snapshot grep`, align Scope & `g'` | **RESOLVED** (Pass 2) |
| `verify.py`: 3 stale `8 subcases` -> `7 subcases`, `lemma4_extend` `case_tag` & strict $F_1 \subsetneq F_2$ tests, `spread` ($e''=e, q_2 \neq q$ & $q_2 = q$) + $F_0 = \emptyset$ tests, `ast.AugAssign` check, remove accidental duplicate `"empty"` block in `apply_slot()` | **RESOLVED** (Pass 3) |

**Final Verdict:** **`PASS`** — ready for independent Gate 3 novelty audit by `watch-2` (excluding `watch-4`), noting that OpenAlex daily budget has hit `429` (stop on `429` without retrying) and prioritizing `S2`/`CR`/`arXiv`/`search_web`/`OCv2`/`mathdiscoveries.org/sitemap.xml` plus checking the 17 non-arXiv `OCv2` DOIs (especially Tan'14 `10.1145/2559945`, Abriola–Figueira'17, Figueira'18 XPath, Song–Wu'16, Baelde–Lick'19, Chen–Song'17, Farzan'26).
