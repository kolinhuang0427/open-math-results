# `check-3` Independent Verification Report — `petrosyan-0911.4459-strong-product-interval`

**Verdict:** **`PASS`** (1 minor non-blocking note on the L12 remark)  
**Target:** `targets/petrosyan-0911.4459-strong-product-interval` (`arXiv:0911.4459v2` §6 Problem 4 [3rd in §6], L890–893 / *DMGT* **31**(2):357–373, 2011, `doi:10.7151/dmgt.1551`; restated as open `Problem 3` in `arXiv:1110.1165v2` *CSIT 2011* p. 3 §5)  
**Claim:** **`YES`** — $K_3 \notin \mathfrak{N}$, $P_{10} \notin \mathfrak{N}$, and $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$ ($w = 11$).

---

## 1. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against extracted cached sources:
- **`tools/.arxiv_cache/eprint/0911.4459.src` (`Article.tex`):**
  - Definitions (L123–127, L160–175, L206–213): finite, undirected, simple graphs; interval $t$-coloring uses all colors $1, \dots, t$ with distinct contiguous incident colors at every vertex; $\mathfrak{N}$ = interval colorable graphs; strong product $G \boxtimes H$ matches `PROOF.md` and `verify.py` exactly.
  - Problem (L890–893, 3rd `\begin{problem}` in §6): *"Are there graphs $G,H\notin \mathfrak{N}$, such that $G\boxtimes H\in \mathfrak{N}$?"*
- **`tools/.arxiv_cache/eprint/1110.1165.src` (4-page PDF, p. 3 §5, read directly):**
  - `Problem 3`: *"Are there graphs $G, H \notin \mathfrak{N}$ such that $G \boxtimes H \in \mathfrak{N}$? This problem is still open."*
  - All three graphs ($K_3$, $P_{10}$, $K_3 \boxtimes P_{10}$) are finite, undirected, simple, connected, and regular, satisfying both `0911.4459v2` and `1110.1165v2` conventions (`CHARTER.md` L15).

---

## 2. Proof & Transcription Audit

- **Lemma 1 (Asratian–Kamalian necessary condition + converse):** $\alpha \bmod r$ on an $r$-regular graph ($r \ge 1, E \ne \emptyset$) gives a proper $r$-edge-coloring; conversely a proper $r$-edge-coloring with colors $\{1..r\}$ is an interval $r$-coloring ($w = r$). **Exact.**
- **Lemma 2 ($K_3 \notin \mathfrak{N}$):** $2$-regular, any two edges adjacent $\implies \chi'(K_3) = 3 > 2 \implies K_3 \notin \mathfrak{N}$. **Exact.**
- **Lemma 3 ($P_{10} \notin \mathfrak{N}$):** Spoke-parity $(3,1,1)$ across cut between outer 5-cycle $(0,1,2,3,4)$ and inner 5-cycle $(5,7,9,6,8)$; remaining 2 vertices of $O$ form $\{a, a+1 \bmod 5\}$ whereas $\{a+5, (a+1 \bmod 5)+5\}$ is never an edge of $I$ (neighbors of $a+5$ in $I$ are $5+(a\pm 2 \bmod 5)$). **Exact.**
- **Proposition 4 ($K_3 \boxtimes P_{10} \in \mathfrak{N}_{11}$):** 30 vertices, 165 edges, 11-regular, simple, connected. **Parsed `Color 1..11` directly out of `PROOF.md` L58–68** in `check3_petr_verify.py`: zero transcription typos, 11 pairwise edge-disjoint perfect matchings of 15 valid edges covering all 165 edges, every vertex has incident color set `{1..11}`, `w = 11`. **Exact.**
- **Minor non-blocking note (`PROOF.md` L12 remark):** States that $(K_3, P_{10})$ also yields 30-vertex witnesses for $K_3 \times P_{10}$ (6-regular, verified) and $K_3 \otimes P_{10}$ (8-regular, verified) without supplying explicit edge-colorings or checking them in `verify.py`. Does not affect the main theorem (Proposition 4 / Problem 3).

---

## 3. Raw Verification Outputs

### Author `verify.py`
Command: `.venv/bin/python -B -W error -u targets/petrosyan-0911.4459-strong-product-interval/verify.py` (exit `0`):
```text
PASS: K_3 is simple, connected, 2-regular, chi'(K_3) > 2 (hence not in N)
PASS: P_10 is simple, connected, 3-regular, chi'(P_10) > 3 (hence not in N)
PASS: K_3 [x] P_10 is simple, connected, 30 vertices, 165 edges, 11-regular
PASS: M_1..M_11 form an interval 11-coloring of K_3 [x] P_10 (w = 11, all 165 edges covered)
ALL CHECKS PASSED
```
AST audit: `EXT_AST_BAD= []` (zero imports, zero `Div`, zero `Pow`, zero `float`/`complex`).

### Independent clean-room `check3_petr_verify.py`
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_petr_verify.py` (parses `M_1..M_11` directly from `PROOF.md` L58–68; verifies `P_{10}` has exactly 6 perfect matchings with no 3 pairwise disjoint; checks Remark degrees).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_petr_verify.py` (exit `0`):
```text
[OK] K_3 (chi'>2), P_10 (6 PMs, no 3 disjoint), K_3⊠P_10 (30v/165e/11-reg).
[OK] Parsed M_1..M_11 DIRECTLY from PROOF.md: exact interval 11-coloring (w=11).
[OK] Remark check: K_3×P_10 6-reg, K_3⊗P_10 8-reg. Self-AST clean.
```
