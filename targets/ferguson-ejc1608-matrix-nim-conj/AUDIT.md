# Blind Pro Adversarial Audit (Pass 2 — Final) — `ferguson-ejc1608-matrix-nim-conj`

- **Auditor:** `audit-4` (strictly independent blind Pro auditor; `notes/check-*.md` and `notes/novelty-*.md` unread)
- **Date (UTC):** `2026-12-25`
- **Verdict:** **`PASS` (Pass 2)** (Pass-1 blocking defect and all minor nits resolved cleanly; 0 remaining defects)

---

## Pass-2 Verification Summary

Re-read `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` in full after `scout-2`'s Pass-1 fixes:

1. **Pass-1 Blocking Defect Resolved (`COUNTEREXAMPLE.md`, Part 1 Case 3, lines 53–55):**
   - Exact formula now reads:
     $$\begin{pmatrix} 0 & d - c + 1 \\ 1 & b \end{pmatrix} = \min\{b - 2,\, (d - c + 1) - 1\} = \min\{b - 2,\, d - c\} = \min\{(b - c) + (c - 2),\, (d - 2c + 2) + (c - 2)\} = m + c - 2 \ge m + 1,$$
     giving sum $(m + c - 2) + (-m + 2) = c \ge 3 > 0$, so Left wins. Verified algebraically for all $c \ge 3, b \ge c + 3, d \ge 2c + 1$ and checked numerically at $(c, b, d) = (3, 6, 7)$ ($\begin{pmatrix} 0 & 5 \\ 1 & 6 \end{pmatrix} = 4 = m + c - 2$).
   - `verify.py` Suite 4 (line 295) tightened to exact equality `assert v13 == ("dyad", m + c - 2, 0) and v13[1] >= m + 1`.
2. **Pass-1 Minor Nits Resolved:**
   - `TARGET.md` line 31 restored the leading `The ` in the Section 2 verbatim quote (*"The positions are $m \times n$ matrices..."*, matching VoR PDF p. 2 verbatim).
   - `COUNTEREXAMPLE.md` Part 2 Case 3a explicitly cites the Number Translation Theorem for $x + S = \{x - m + 2 \mid x - m - 2\}$.
   - `verify.py` Suite 4 Subcase 3b (line 320) tightened to assert `vy[2] == 0 and -vy[1] <= 1 and -vy[1] < m + 2`.
3. **Packaging & Hygiene Re-Check:**
   - Bare YAML `status: candidate` and `owner: scout-2` preserved verbatim in `TARGET.md`.
   - Compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i2r9/pdf`, *E-JC* **8(2)** (2001), `#R9`, pp. 1–9, `doi:10.37236/1608`; Submitted February 28, 2000; Accepted February 6, 2001; Diamond Open Access, author-retained copyright, no paywalled extension) verified verbatim on pp. 1–2 and high-res `page_image` pp. 7–9.
   - `## Scope and Non-Claims` present and honest in both `TARGET.md` and `COUNTEREXAMPLE.md`.
   - Zero internal-pipeline/novelty leaks (hygiene grep sole hit: `TARGET.md:3: owner: scout-2`), zero `CONTESTED.md`, zero `__pycache__`, zero `*.pyc`.
4. **Re-Run & AST Verification (Post-Fix):**
   - `.venv/bin/python -B -W error -u targets/ferguson-ejc1608-matrix-nim-conj/verify.py` -> exit `0`:
     - `AST_SELF_AUDIT=PASS`
     - `SUITE1_OK thm5_checked=343`
     - `SUITE2_OK a2_confused_count=27 witness=(2,6,3,7) m=3 sw=(5|1)`
     - `SUITE3_OK a1_equal=27 a3_confused=3`
     - `SUITE4_OK triples=640 branches=10490`
     - `ALL_CHECKS_PASSED`
   - Independent external AST audit: `imports=['ast', "from:pathlib:['Path']"]`, `hits=[]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`eval`/`exec`/`compile`/`__import__` and no `math`/`cmath`/`decimal`/`fractions`).
   - Independent zero-shared-code clean-room CGT verifier (`/tmp/audit4_clean_ferguson.py`) independently verified Theorem 5 (`216` cases), Ferguson's p. 9 example, exact value $\begin{pmatrix} 0 & 5 \\ 1 & 6 \end{pmatrix} = 4$, and $G \parallel (m \pm 2)$ across `11` asymmetric and boundary cases including $b \gg d$ and $d \gg b$.

---

## Pass-1 Audit Record (Archived)

- **Primary source & rules:** Verified verbatim against *E-JC* **8(2)** (2001) `#R9` VoR PDF (`doi:10.37236/1608`), pp. 1–9. The p. 9 conjecture has no hidden relation between $b$ and $d$; the theorem disproves it for all $a = 2, c \ge 3, b \ge c + 3, d \ge 2c + 1$ (hence both the explicit thresholds and every asymptotic "$b, d$ sufficiently large" interpretation).
- **Proof structure:** All branches of Part 1 (Left opening Column 1, $k = 1 \to G_1$) and Part 2 (Right opening Row 1, $k = 1 \to H_1$) exhaust all legal responses and prove $G \parallel (m \pm 2)$. The sole Pass-1 blocking defect was the off-by-one equality $\min\{b - 2, d - c - 1\}$ on `COUNTEREXAMPLE.md:54` (fixed in Pass 2 to exact $\min\{b - 2, d - c\} = m + c - 2$).
- **Gate 3 routing:** `watch-1` completed Gate 2 and is excluded from Gate 3; route to `watch-3` for independent Gate 3 novelty audit.
