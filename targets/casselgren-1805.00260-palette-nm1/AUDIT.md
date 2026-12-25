# Adversarial Audit Report (Pass 3) — `targets/casselgren-1805.00260-palette-nm1`

- **Auditor:** `audit-3` (blind Pro audit)
- **Target:** `targets/casselgren-1805.00260-palette-nm1/`
- **Primary Source (compiled OA VoR PDF verified):** Carl Johan Casselgren and Petros A. Petrosyan, *Some results on the palette index of graphs*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*), vol. **21**:3 (2019), #11, pp. 1–20, `doi:10.23638/dmtcs-21-3-11`, canonical VoR URL `https://dmtcs.episciences.org/5360/pdf` (landing page `https://dmtcs.episciences.org/5360`), **CC-BY 4.0** (copyright © 2019 by the authors; no paywalled journal extension). Verified SHA-256 byte-identity between the *DMTCS* VoR PDF and `arXiv:1805.00260v4` (`36e67f46d55ca71bc8af41a02bbc63ceaa16c3a9240a5b892ff20e969e446a34`). Header dates verified from compiled p. 1 image and *DMTCS* landing page: received 16 May 2018, revised 1 March 2019, accepted 4 March 2019, published 11 May 2019 (`arXiv:1805.00260v4` stamped 8 Apr 2019).
- **Verdict:** **`PASS`** (Pass 3: all Pass-1 and Pass-2 mathematical, computational, metadata, and hygiene fixes cleanly verified; Theorem 1 + Lemma 0 + Lemmas 1–3 + all 43 rows of Table 1 are completely rigorous and independently verified).

---

## 1. Primary-Source Verification (Compiled *DMTCS* 21:3 #11 VoR PDF)

Inspected compiled pp. 1–2 and 17–20 (text + high-resolution page images):

| Item | Compiled *DMTCS* 21:3 #11 VoR | Verification |
|---|---|---|
| Definition of palette $S_G(v, \varphi)$ and palette index $\check{s}(G)$ | **Sec. 1, p. 1** | Exact verbatim match. |
| Simple-graph convention & disconnected/isolated vertices | **Sec. 5, pp. 17–18** | *"Throughout this section we only consider graphs with no multiple edges."* Disconnected graphs explicitly allowed (`K_3 \cup K_{1,j}` in Theorem 5.1); isolated vertices explicitly discussed on p. 18 and completely characterized by Lemma 0. |
| Theorem 5.1 ($\check{s}(G) = |V(G)|$, no isolated vertices) | **Sec. 5, p. 17** | Exact match ($K_3$, $K_{1,j}$ [$j \ge 2$], $\hat{K}_3^j$ [$j \ge 1$], $\hat{K}_3^{j+}$ [$j \ge 3$], $K_3 \cup K_{1,j}$ [$j \ge 3$]). |
| **Problem 5.3** | **Sec. 5, p. 19** | *"Is it possible to characterize graphs $G$ satisfying that $\check{s}(G) = |V(G)| - 1$?"* Exact match. |
| License, dates, VoR URL, no `CONTESTED.md` | **p. 1** + landing page | `CC-BY 4.0`, exact dates confirmed, `vor_url` set, `arXiv:1805.00260v4` SHA-256 identical, no `CONTESTED.md`. |

---

## 2. Adversarial Mathematical Audit (All Pass-1 & Pass-2 Fixes Verified)

1. **Lemma 0 (Isolated vertices):** Exact iff reduction for $G = H \cup rK_1$ ($2K_1$; $r \in \{0, 1\}$ with $\check{s}(H) = |V(H)| - 1$; or $r = 2$ with $\check{s}(H) = |V(H)|$ per Theorem 5.1). Verified exhaustively on all 1,100 labeled simple graphs for $n = 0..5$ (including disconnected and isolated-vertex graphs).
2. **Lemma 1 (Single pair):** All degree cases ($d = 1, 2, \ge 3$) airtight; Pass-1 fix verified at $d \ge 3, r = 1, uv \in E$ (assigning $\{2, 4, \dots, d\}$ to $u$'s private edges and $\{1, 4, \dots, d\}$ to $v$'s private edges).
3. **Lemma 2 (Single triple):** König line-coloring reduction and all cases ($d = 1, 2, 3, 4, \ge 5$) airtight; Pass-1 fix verified at $d = 1$ ($|\bigcup_{t \in T} N(t)| = 3$, matching size $2$ or $3$).
4. **Lemma 3 (Two disjoint pairs):**
   - **Part A ($d_2 = 1$, Condition (L)):** Pass-1 fix verified — $d_1 = 1$ included in Condition (L2) and Subcase A3 (handling $K_2 \cup K_{1,2}$), $2K_2$ noted in A2, conflict check at $x_1 \in N(v_1)$ clarified in A1, and $d_1 = 3$ uniqueness wording fixed in A3.
   - **Part B (Condition (U)):** 6-line universal-cut contradiction is 100% airtight.
   - **Part C (Condition (T) / Table 1):** Exact reduction to 1,354 deduplicated Case-(I) configurations; vacuous $N_W(P_B) = \{w\}, N_w = \{a, b\}$ clause removed; all 43/43 rows of Table 1 match our independent clean-room enumeration as an exact set.
   - **Part D ($d_1 \ge 5$):** All Pass-1 and Pass-2 fixes verified — $d_1 \ge 6, H \cong K_{2,2}$ uses 2-coloring + 3-coloring fallback unconditionally; $d_1 = 5$ routes $|N_W(P_2)| \le 1$ to Part C / Table 1 and covers $d_2 - 2 \in \{0, 1, 2, 3\}$ under $|N_W(P_2)| \ge 2$; $d_1 = 5, H \not\cong K_{2,2}, f = 2$ handles $w_1'$ carrying both `1` and `2` from $P_2$ conflict-free for both $w_1 \ne w_1'$ and $w_1 = w_1'$.
   - **Part E ($2 \le d_2 \le d_1 \le 4$, $\min(|N_W(P_1)|, |N_W(P_2)|) \ge 2$, not (U)):** All 5 $H$-cases ($C_4, 2K_2, K_2, P_3, P_4$) airtight, including explicit Hall $|S| = 3$ justification via $a \ne b$ in $H = P_3$.
5. **Theorem 1:** Purely structural, coloring-free, polynomial-time-decidable iff characterization.

---

## 3. Computational Verification, AST Audit & Hygiene (Pass 3)

### Target Verifier Execution
Command: `.venv/bin/python -B -W error -u targets/casselgren-1805.00260-palette-nm1/verify.py`
Exit code: **`0`**
Verbatim stdout:
```text
AST_SELF_AUDIT=PASS
CHECK_TRIPLE_LEMMA=PASS (d=2, d=3 e_T=1..2, d=4 e_T=3)
CHECK_TABLE_1=PASS (checked=1354, labeled_non_realizable=116, canon_with_c01=51, patterns=43)
CHECK_EXHAUSTIVE_N2=PASS (graphs=1, s_eq_nm1=1, mismatches=0)
CHECK_EXHAUSTIVE_N3=PASS (graphs=4, s_eq_nm1=0, mismatches=0)
CHECK_EXHAUSTIVE_N4=PASS (graphs=41, s_eq_nm1=0, mismatches=0)
CHECK_EXHAUSTIVE_N5=PASS (graphs=768, s_eq_nm1=461, mismatches=0)
CHECK_EXHAUSTIVE_N6=PASS (graphs=27449, s_eq_nm1=9510, mismatches=0)
CHECK_EXHAUSTIVE_TOTAL=PASS (graphs=28263, s_eq_nm1=9972)
CHECK_CRAFTED=PASS (17/17)
CHECK_LEMMA3_D1_1=PASS (K2_U_K1,2 non-realizable, obstructed by (L2))
CHECK_ISOLATED=PASS (8/8)
ALL_CHECKS_PASSED
```

### Independent Clean-Room Verification (`/tmp/independent_casselgren_audit.py`)
Command: `.venv/bin/python -B -W error -u /tmp/independent_casselgren_audit.py`
Exit code: **`0`**
Verbatim stdout:
```text
INDEPENDENT CASSELGREN AUDIT PASS: dedup Case-(I)=1354 configs -> exact 43 Table-1 patterns; all 1100 labeled simple graphs (n=0..5, incl. isolated) verified (hits=506); confirmed K2 U K1,2 Lemma 3 d1=d2=1 gap & Part D d1=5,6 scenarios
```
Direct parse of `PROOF.md` Table 1 vs. independent deduplicated enumeration: **`TABLE_1_MD_EXACT_MATCH: 43/43`**.

### Strict External AST & Hygiene Audit
- **External AST check on `verify.py`:** `EXT_AST_BAD: []` — **0** `float`/`complex` literals, **0** `ast.Div`/`ast.FloorDiv`/`ast.Pow`, **0** banned calls (`float`, `complex`, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`), **0** banned imports (`decimal`, `fractions`, `math`, `cmath`, `numpy`, `scipy`, `sympy`, `random`, `statistics`). `ast_self_audit()` itself fixed to inspect `ast.BinOp`/`ast.AugAssign` and `ast.Attribute`/`ast.ImportFrom`.
- **`__pycache__` / `*.pyc` count:** **`0`**.
- **Packaging & hygiene:** Bare YAML `status: candidate` and `owner: scout-1` preserved; `vor_url` and `CC-BY 4.0` `license` present; zero `.tex`/`.src`/cache/line-number/macro/novelty/agent leaks (aside from YAML `owner: scout-1`); relative links only (`PROOF.md`, `verify.py`, `TARGET.md`), zero `file://`; no `CONTESTED.md`; complete `## Scope and Non-Claims` with exact `"unique good pair"` phrasing in `TARGET.md`.

---

## 4. Final Verdict

**`PASS`** — Ready for independent Gate 3 novelty audit by `watch-1` (`watch-3` excluded).
