# Independent Blind Second Audit (#2) — `chang-dmtcs470-sierpinski-ncss-vs-nsf`

- **Auditor:** `audit-6` (`auto` / Gemini Pro Next), strictly blind independent second Pass-1 audit.
- **Timestamp (UTC):** `2026-12-27T08:17:07Z`
- **Target:** `targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/`
- **Files inspected (strict blindness enforced):** `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded canonical DMTCS landing page (`https://dmtcs.episciences.org/470`) and canonical VoR PDF (`https://dmtcs.episciences.org/470/pdf`). Neither `AUDIT.md` nor any existing file in `notes/` nor any disallowed board post was read or listed.
- **Verdict:** **`PASS`** (zero blocking mathematical, provenance, or verification defects; 1 tiny non-blocking provenance observation noted below).

---

## 1. VoR Provenance, Visual PDF Inspection, and Conjecture Audit

1. **Canonical VoR download & integrity:**
   - Landing page: `https://dmtcs.episciences.org/470` (resolved via `https://doi.org/10.46298/dmtcs.470`).
   - VoR PDF: `https://dmtcs.episciences.org/470/pdf`.
   - Verified size: `207,857` bytes, `24` pages (`pp. 55–78`, matching `78 - 55 + 1 = 24`; p. 78 contains only the running header).
   - Verified SHA-256: `c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1` (exact 64-hex match to `TARGET.md`).
2. **Masthead, dates, and copyright/license (PDF vs. landing page):**
   - PDF p. 1 (p. 55) masthead: *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 11:1, 2009, 55–78`, *"Number of connected spanning subgraphs on the Sierpinski gasket"*, Shu-Chiuan Chang and Lung-Chi Chen, `received June 4, 2008, revised January 13, 2009, accepted January 14, 2009`.
   - PDF p. 1 footer copyright line: `1365–8050 © 2009 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
   - Landing page license: `https://about.hal.science/hal-authorisation-v1`, `0` errata/corrigenda/retractions visible.
   - *(Non-blocking provenance observation: `TARGET.md` records the landing-page HAL license accurately, and could optionally also note the PDF p. 1 footer `© 2009 DMTCS, Nancy, France`.)*
3. **Visual check of definitions, tables, and verbatim conjecture:**
   - PDF pp. 2–3 (pp. 56–57, Figs. 1–2): confirms $N_{CSSG}(G) = T(G, 1, 2)$, $z_G = \lim_{n\to\infty} \frac{\ln N_{CSSG}(G(n))}{v(G(n))}$ (eq. 2), $v(SG_d(n)) = \frac{d+1}{2}[(d+1)^n + 1]$ (eq. 4), $SG_{d,b}(n)$ defined for integers $d \ge 2$ and side length $b \ge 2$ with Hausdorff dimension $\ln\binom{b+d-1}{d}/\ln b$.
   - PDF pp. 13, 15, 18 (pp. 67, 69, 72): Tables 3, 5, 7 and eqs. (45), (55) match every single digit cited in `TARGET.md`, `PROOF.md`, and `verify.py`.
   - PDF p. 20 (p. 74, Section 6 *Discussion* & Table 9): visually verified word-for-word match of the conjecture quote (including the typographic note on $N_{CSSG}$ without underscore and eq. (61) for $\tilde{z}_G$).

---

## 2. Step-by-Step Adversarial Mathematical Audit

| Component | Status | Verification Summary |
|---|---|---|
| Section 1 ($SG_{d,b}(n)$ construction & $V_n$) | **PASS** | Pairwise edge-disjointness of cliques $K(a)$ ($e_j - e_k = \pm(e_{j'} - e_{k'}) \implies a = a'$), vertex coverage, connectedness via $L^1$ induction on $A_{d,b}$, recursive corner gluing (distinct copies share $\le 1$ vertex, so simple & edge-disjoint at every $n$), and $V_{n+1} = M V_n - c$ ($c = \frac{d(b-1)}{b} M > 0$, $\alpha = \frac{\binom{b+d}{d} - (d+1)}{M-1} > 0$) are all 100% airtight. Degenerate $d = 1$ and $b = 1$ accurately excluded. |
| Lemma 1 (Block Decomposition) | **PASS** | $N_{CSS_G}(G) \ge \prod_i N_{CSS_G}(B_i)$ holds regardless of shared boundary vertices (path-concatenation argument + injectivity from edge-disjointness); $N_{SF}(G) \le \prod_i N_{SF}(B_i)$ holds by acyclic restriction + injectivity from edge partition. |
| Lemma 2 (Unconditional Existence & Gap Propagation) | **PASS** | $w_n = M^{-n}\ln N_{CSS_G}(SG_{d,b}(n))$ is non-decreasing and bounded above by $\binom{d+1}{2}\ln 2$; $u_n = M^{-n}\ln N_{SF}(SG_{d,b}(n))$ is non-increasing and bounded below by $0$. Monotone convergence gives unconditional existence and finiteness of $z_{SG_{d,b}} = W/\alpha$ and $\tilde{z}_{SG_{d,b}} = U/\alpha$ for all $d, b \ge 2$, plus strict separation from any witness stage $k$ with $N_{CSS_G}(SG_{d,b}(k)) > N_{SF}(SG_{d,b}(k))$. |
| Case 1 ($d \ge 4, b \ge 2$, $k_0 = 0$) | **PASS** | $K_5$–$K_9$ independently re-verified via Riddell + Cayley recurrences (zero shared DP code). For $m \ge 9$, star + arbitrary subset gives $N_{CSS_G}(K_m) \ge 2^{\binom{m-1}{2}}$, apex-vertex injection into spanning trees of $K_{m+1}$ gives $N_{SF}(K_m) \le (m+1)^{m-1}$, and $2^{m-2} > (m+1)^2$ holds by induction from $128 > 100$. |
| Case 2 ($d = 3, b \ge 2$, $k_0 = 1$) | **PASS** | $K_4$ has $38 = 38$, $N_{ST}(K_4) = 16$. The $4$ cliques $a^{(i)} = (b-2)e_0 + e_i \in A_{3,b}$ ($b \ge 2$) share $6$ distinct midpoints $m_{ik}$. Four spanning trees produce $4$ edge-disjoint simple paths $P_i$ between $m_{i-1,i}$ and $m_{i,i+1}$; their union $H$ has $|E(H)| \ge 4$ and even degree at every vertex (even if non-adjacent paths share an internal midpoint such as $m_{02}$), hence contains a cycle. Thus $N_{SF}(SG_{3,b}(1)) \le 38^M - 16^4 \cdot 38^{M-4} < 38^M \le N_{CSS_G}(SG_{3,b}(1))$. |
| Case 3 ($d = 2, b \ge 4$, $k_0 = 1$) | **PASS** | Reindexing $(b-s, s-c, c) \leftrightarrow (s, c)$ and $b = 4q + r$ ($q \ge 1, r \in \{0,1,2,3\}$) partitions $\mathcal{T}_b$ into pairwise disjoint contiguous row/column tiles from $\{T_4, T_5, T_6, T_7, R_{4\times 4}, R_{4\times 5}, R_{4\times 6}, R_{4\times 7}\}$, covering all edges disjointly and all vertices. All $8$ tile counts ($N_{CSS_G} > N_{SF}$) independently recomputed via a zero-shared-code vertex-insertion frontier DP (column-major on rectangles), matching every single digit. |
| Case 4 ($d = 2, b = 3$, $k_0 = 2$) | **PASS** | Sharp threshold $n = 0$ ($4 < 7$), $n = 1$ ($56{,}192 < 61{,}905$), $n = 2$ (`1,292,237,078,102,059,106,775,347,494,912 > 53,145,523,900,850,102,434,114,604,001`) independently verified via clean-room stage gluing and matched verbatim to VoR Table 3. |
| Case 5 ($d = 2, b = 2$, $k_0 = 3$) | **PASS** | Sharp threshold $n = 0$ ($4 < 7$), $n = 1$ ($160 < 279$), $n = 2$ ($13{,}312{,}000 < 20{,}592{,}775$), $n = 3$ (`10,293,452,839,321,600,000,000 > 8,696,126,758,781,951,722,199`) independently verified via clean-room stage gluing. |

- **Blocking issues:** None (`0`).
- **Non-blocking minor nits:** `1` minor provenance note (`TARGET.md` records the HAL landing-page license without quoting the PDF p. 1 footer `© 2009 DMTCS, Nancy, France`).

---

## 3. Verifier Execution, Independent AST Audit, and Clean-Room Verification

### 3.1 `verify.py` Execution

Command:
```sh
.venv/bin/python -B -W error -u targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/verify.py
```

Exit code: `0`. Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` byte-for-byte):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7393
CLEAN_CHG470_SG_NCSS_NSF_OK brute=5 cliques=5..9 cliq_m9=268435456>100000000 sg32_1=8554560>701866 sg22_3=10293452839321600000000>8696126758781951722199 sg23_2=1292237078102059106775347494912>53145523900850102434114604001 tiles=8 tiling_b=4..27
ALL_CHECKS_PASSED
```

### 3.2 Independent Clean-Room Verification Script

An independent zero-shared-code script was executed in `/tmp/aud6_chg/` (deleted afterward) checking: (1) landing page license/errata strings, (2) independent AST & string-literal audit of `verify.py`, (3) markdown/delimiter/leak hygiene of `TARGET.md` and `PROOF.md`, (4) exact $K_3$–$K_9$ counts via Riddell's connected-graph recurrence and Cayley's forest recurrence, (5) completely independent vertex-insertion frontier DP (column-major on rectangles) recomputing all $8$ tiles ($T_4$–$T_7$, $R_{4\times 4}$–$R_{4\times 7}$) and $SG_{3,2}(1)$ from scratch, (6) independent triangle-layer Bell-partition gluing for $SG_{2,2}(1\text{–}3)$ and $SG_{2,3}(1\text{–}2)$, (7) exact edge-disjoint and vertex-covering tiling check for all $b = 4 \dots 60$ (all $4$ residues), and (8) Case 2 ($d = 3, b = 2 \dots 6$) 4-clique 6-midpoint geometry.

Exact verbatim stdout (exit code `0`, UTC `2026-12-27T08:17:07Z`):
```text
2026-12-27T08:17:07Z
=== 1. LANDING PAGE METADATA CHECK ===
LANDING_LICENSES=['https://about.hal.science/hal-authorisation-v1', 'https://about.hal.science/hal-authorisation-v1\\'] ERRATA_MENTIONS=0

=== 2. INDEPENDENT AST & SUBSTRING AUDIT OF verify.py ===
AST_CLEANROOM imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7393 bad_calls=[]
STRING_LITS_COUNT=35 unique_non_doc=['ALL_CHECKS_PASSED', 'Add', 'ImportFrom forbidden', 'K_3', 'K_4', 'K_5', 'Mult', 'Not', 'R_2x2', 'R_4x4', 'R_4x5', 'R_4x6', 'R_4x7', 'R_4x{}', 'Sub', 'T_2', 'T_4', 'T_5', 'T_6', 'T_7', 'T_{}', '__main__', 'ast', 'open', 'r', 'sys', 'utf-8']

=== 3. MARKDOWN & HYGIENE CHECKS ===
TARGET.md: raw($$=0,$=148) stripped($$=0,$=148) fences=2 inline_bt=190 leaks=[] notes_or_seq=[]
PROOF.md: raw($$=38,$=1072) stripped($$=38,$=1072) fences=2 inline_bt=166 leaks=[] notes_or_seq=[]

=== 4. ZERO-SHARED-CODE K_m EXACT RECURRENCES (m=3..9) ===
  K_3..K_9 exact counts VERIFIED via Riddell + Cayley recurrences (0 shared code with verify.py)!

=== 5. ZERO-SHARED-CODE VERTEX-DP CHECK OF ALL 8 TILES & SG_{3,2}(1) ===
  T_4: V=15 E=30 NCSS=164119040 > NSF=75908209 EXACT!
  T_5: V=21 E=45 NCSS=3889289435136 > NSF=512834863927 EXACT!
  T_6: V=28 E=63 NCSS=738419974844317696 > NSF=19060545673879527 EXACT!
  T_7: V=36 E=84 NCSS=1115265351676366049902592 > NSF=3893993111047020825569 EXACT!
  R_4x4: V=24 E=48 NCSS=6770271453184 > NSF=4503651099969 EXACT!
  R_4x5: V=29 E=60 NCSS=17586399261753344 > NSF=5438248045817825 EXACT!
  R_4x6: V=34 E=72 NCSS=45615236667383218176 > NSF=6565553157610476673 EXACT!
  R_4x7: V=39 E=84 NCSS=118285914475521485307904 > NSF=7926295950141720767777 EXACT!
  SG_3,2(1): V=10 E=24 NCSS=8554560 > NSF=701866 EXACT!

=== 6. INDEPENDENT STAGE GLUING FOR SG_{2,2}(3) & SG_{2,3}(2) ===
  SG_2,2(1): NCSS=160 NSF=279 NCSS>NSF=False
  SG_2,2(2): NCSS=13312000 NSF=20592775 NCSS>NSF=False
  SG_2,2(3): NCSS=10293452839321600000000 NSF=8696126758781951722199 NCSS>NSF=True
  SG_2,3(1): NCSS=56192 NSF=61905 NCSS>NSF=False
  SG_2,3(2): NCSS=1292237078102059106775347494912 NSF=53145523900850102434114604001 NCSS>NSF=True

=== 7. TILING EDGE & VERTEX PARTITION CHECK (b=4..60) ===
  Exact edge-disjoint & vertex-covering tiling verified for ALL b=4..60 (q=1..15, r=0..3)!

=== 8. CASE 2 (d=3) GEOMETRY CHECK (b=2..6) ===
  Case 2 (d=3, b=2..6) 4-clique 6-midpoint geometry verified!
CLEANROOM_CHG470_ALL_OK
```

---

## 4. Markdown, Delimiter, and Hygiene Verification

- `TARGET.md`: `$$ = 0`, single `$ = 148` (raw & stripped, even), code fences `= 2` (even), inline backticks `= 190` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers.
- `PROOF.md`: `$$ = 38` (even), single `$ = 1072` (raw & stripped, even), code fences `= 2` (even), inline backticks `= 166` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers.
- `verify.py`: clean AST (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `fconsts=0`, `open_calls=1`, `nodes=7393`, `bad_calls=[]`), zero `random`/`float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`%`/`**`/shifts/bitwise ops, all 35 string literals verified benign.
- No root target files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`) were modified; `/tmp/aud6_chg/` deleted; `0` `__pycache__`/`.pyc`; `0` commits/pushes.
