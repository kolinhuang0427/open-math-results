# Blind Adversarial Audit — `duffus-ejc1914-capture-vectors` (Pass 2 — Final)

- **Auditor:** `audit-2` (strictly blind Pro auditor; `notes/` unread)
- **Target:** `targets/duffus-ejc1914-capture-vectors/`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited by auditor)
- **Pass 1 Verdict:** `NEEDS_FIX` (2 blocking wording/edge-case fixes in `PROOF.md:27` & `TARGET.md:21`)
- **Pass 2 Verdict:** **`PASS`**

---

## Pass 2 Verification Summary

All Pass-1 blocking items (and recommended polish items) were verified directly on the patched files:

1. **`PROOF.md` (line 27 — FIXED):** Now accurately qualifies the grid-interval equivalence for $n_j \ge 2$ (and for any $n_j \ge 1$ as non-exceptional capture beyond the single greatest element counted in $r_0$), and corrects the row-order labels to `top/largest-index` $a_j^u(o)$ rows $\{k + 1 - a_j^u(o), \dots, k\}$ and `bottom/smallest-index` $a_j^d(o)$ rows $\{1, \dots, a_j^d(o)\}$, noting that these bottom $a_j^d(o)$ and top $a_j^u(o)$ sets are disjoint.
2. **`PROOF.md` (Section 4, line 113 — POLISHED):** Explicitly notes $n'_j \ge k + 1 \ge 2$ for every $j$ and grid size $N' = \sum_{i=1}^{k+1} n'_i > k$ (confirming $\mathbf{k} \times \mathbf{N}' \in \mathcal{G}_k$ and every interval $N(i, j)$ has size $\ge 2$).
3. **`TARGET.md` (line 21 — FIXED):** Aligns the summary of $r_j$ to non-exceptionally captured intervals (completely captured when $n_j \ge 2$, beyond any single greatest element counted in $r_0$). Bare YAML `status: candidate` and `owner: scout-2` preserved; all metadata, DOI/VoR links, verbatim Problems 3 & 4 quotes, relative links, and hygiene checks remain clean (zero leaks, zero `__pycache__`, zero `CONTESTED.md`).
4. **`verify.py` (lines 49–53 — POLISHED & RE-VERIFIED):** Docstring of `capture_vec_grid` aligned. Re-ran `.venv/bin/python -B -W error -u targets/duffus-ejc1914-capture-vectors/verify.py` → exit `0` (`SUITE1_OK grid_formula_match=254 (k=1..7)`, `SUITE2_OK orientations=510 ordered_pairs=86870 min_gaps=[(1, 1), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9), (8, 10)]`, `SUITE3_OK scaled_grid_capture_checked=20`, `AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED`), and re-ran independent `/tmp/audit2_duffus_check.py` → exit `0` (`EXT_AST_OK imports=['ast', 'pathlib'] violations=0`, `ALL_INDEPENDENT_AUDIT_CHECKS_PASSED`), with `0` `__pycache__`.

**Final Decision:** **`PASS`** — cleared for independent Gate 3 novelty audit.

---

## Pass 1 Detailed Record (Historical)

The core mathematical proof of Theorem 1 in `PROOF.md` (Sections 1–4) — the peak-set characterization (1), the explicit base-$M = 2k+2$ weight construction $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$, the strict separation $(\overline{v}_o - \overline{v}_w) \cdot \overline{n} \ge 1$ for all $w \neq o$, the scaled $\overline{n}' = (k+1)\overline{n}$ literal grid-capture corollary settling **Problem 3** (`YES`), and the dot-product contradiction settling **Problem 4** (`NO`) — is **completely sound and verified across all edge cases** (and confirmed by both `verify.py` and an independent zero-shared-code pure-integer verifier in `/tmp/`).

However, **Pass 1 fails on two concrete factual/mathematical errors in the grid-equivalence parenthetical of `PROOF.md` (line 27)** — one mirrored in `TARGET.md` (line 21):

1. **False unqualified "iff" at $n_j = 1$ (and $n_{k+1} = 0$):** `PROOF.md` line 27 claims that for every $j \in \{1, \dots, k+1\}$ and $i \in \{1, \dots, k\}$, *"the interval $N(i, j)$ is completely captured by $o$ iff either some $t < j$ has $o_t = \uparrow$ and $k + 1 - t \le i$ ... or some $t \ge j$ has $o_t = \downarrow$ and $i \le k + 1 - t$"*. When $n_j = 1$, this equivalence is **literally false**: e.g., at $k = 1$, $o = (\uparrow)$, $\overline{n} = (1, 1)$, the singleton interval $N(1, 1) = \{(1, 1)\} = \{a_1\}$ **is** completely captured by $a_1 \uparrow$, yet the RHS fails (so counting completely captured intervals gives $(1, 1) \neq (0, 1) = \overline{v}_o$; similarly at $k = 2$, $o = (\downarrow, \uparrow)$, $\overline{n} = (1, 1, 1)$, completely captured intervals give $(2, 2, 2) \neq (2, 0, 2) = \overline{v}_o$). Likewise when $n_{k+1} = 0$ (permitted by Duffus–Sands p. 3), $N(i, k+1) = \emptyset$ is vacuously captured. The "iff" holds precisely for $n_j \ge 2$ (equivalently, for **non-exceptionally** captured intervals, i.e., intervals captured beyond their greatest element alone, with single-greatest-element captures via $a_j \uparrow$ accounted for in $r_0(o)$).
2. **Inverted "bottom" / "top" row labels in `PROOF.md` line 27:** In the grid $\mathbf{k} \times \mathbf{n}$ with $\mathbf{k} = \{1 < 2 < \dots < k\}$ (and Duffus–Sands Fig. 1, p. 4, where $k$ is at the top and $1$ is at the bottom), $k + 1 - i \le a_j^u(o)$ selects the **top** (largest-index) $a_j^u(o)$ values $i \in \{k + 1 - a_j^u(o), \dots, k\}$ (captured by the up-set $U^\uparrow$), while $i \le a_j^d(o)$ selects the **bottom** (smallest-index) $a_j^d(o)$ values $i \in \{1, \dots, a_j^d(o)\}$ (captured by the down-set $D^\downarrow$). `PROOF.md` line 27 reverses them (*"the bottom $a_j^u(o)$ and top $a_j^d(o)$ sets of rows are disjoint"*).

Both defects are small, localized, and cleanly patchable without altering the core proof.

---

## 1. Primary-Source Verification

Downloaded and inspected the final Version of Record PDF directly from the publisher:
- **DOI check:** `https://doi.org/10.37236/1914` → `HTTP/2 302` → `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17` (`HTTP/1.1 200 OK`).
- **VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r17/pdf` (31 pages, verified directly via text and high-resolution page images of pp. 1, 4–5, 27–31).
- **Bibliographic metadata & license:**
  - Title: *Splitting Numbers of Grids* — **exact match**.
  - Authors: Dwight Duffus (Emory University) and Bill Sands (The University of Calgary) — **exact match**.
  - Venue: *The Electronic Journal of Combinatorics* **12** (2005), #R17, pp. 1–31 — **exact match**.
  - Dates (PDF p. 1 & OJS metadata): Submitted Nov 10, 2003; Accepted Apr 4, 2005; Published Apr 13, 2005 (`2005-04-13`; 21.7 years old) — **exact match**.
  - License (E-JC About page): Diamond OA (free for authors and readers, copyright retained by authors) — **exact match**.
- **Verbatim Problems 3 & 4 (PDF pp. 30–31, checked against high-res page images):**
  - **Problem 3** (p. 30) and its explanatory paragraph match `TARGET.md` lines 27–29 word for word.
  - **Problem 4** (pp. 30–31) and its explanatory paragraph match `TARGET.md` lines 31–33 word for word.
  - **Original-paper typos not inherited:** On p. 30 of Duffus–Sands, the proof of (11) has minor typos (`o \prec o'` instead of `o' \prec o`, and `b_{k+1} = k + 1 > a_{k+1}` instead of `b_{k+1} = k > a_{k+1}`), and the recovery remark reverses the inequality ($a_i > a_{i+1}$ instead of $a_i < a_{i+1}$ for $\uparrow$). Neither `TARGET.md` nor `PROOF.md` depends on or inherits any of these typos (and Theorem 1 independently establishes injectivity $o \neq w \implies \overline{v}_o \neq \overline{v}_w$).
- **Scope:** Problem 5 (p. 31) is explicitly excluded in both `TARGET.md` and `PROOF.md`. *(Non-blocking accuracy note: `TARGET.md` line 54 and `PROOF.md` line 137 refer to "the paper's earlier problems on splitting numbers for even $k$", whereas Problem 2 on p. 29 — "$s(\mathcal{G}_k) = s_k(\mathcal{G}_k)$ for all $k$?" — applies to all $k$, not only even $k$. Naming "Problems 1–2 (p. 29) and Problem 5 (p. 31)" is cleaner.)*

---

## 2. Line-by-Line Mathematical Audit

### Section 1 (Formula, Equivalence, Peak Set)
- **Closed-form formula:** $v_o(i) = a_i^u(o) + a_i^d(o)$ matches Duffus–Sands Section 6 (p. 30) exactly, including boundary behavior at $i = 1$ ($a_1^u = 0$) and $i = k+1$ ($a_{k+1}^d = 0$).
- **Grid-equivalence parenthetical (`PROOF.md:27` — BLOCKING):**
  - As verified directly against the 2D lattice definition (pp. 4–5), for any $j \in \{1, \dots, k+1\}$, $i \in \{1, \dots, k\}$, and $S_m = \sum_{t=1}^m n_t$:
    - Every element of $N(i, j) = \{(i, v) : S_{j-1} < v \le S_j\}$ is captured by $D^\downarrow$ iff $\exists t \ge j$ with $o_t = \downarrow$ and $i \le k+1-t$ (i.e., $i \le a_j^d(o)$).
    - Every element of $N(i, j)$ is captured by $U^\uparrow$ when $n_j \ge 2$ iff $\exists t < j$ with $o_t = \uparrow$ and $k+1-t \le i$ (i.e., $i \ge k+1-a_j^u(o)$); when $j \le k$, $o_j = \uparrow$, and $k+1-j \le i$ (with neither of the above holding), $a_j = (k+1-j, S_j) \in U$ captures **only** the greatest element $(i, S_j)$ of $N(i, j)$ (counted in $r_0(o)$).
    - When $n_j = 1$, $N(i, j) = \{(i, S_j)\}$ is a singleton, so capturing its greatest element captures all of $N(i, j)$, making the unqualified "iff" in `PROOF.md:27` false. (When $n_{k+1} = 0$, $N(i, k+1) = \emptyset$ is likewise vacuously captured.)
    - Furthermore, for $i \in \{1, \dots, k\}$, $k+1-i \le a_j^u(o) \iff i \in \{k+1-a_j^u(o), \dots, k\}$ are the **top** (upper) $a_j^u(o)$ rows, while $i \in \{1, \dots, a_j^d(o)\}$ are the **bottom** (lower) $a_j^d(o)$ rows — the opposite of `PROOF.md:27`'s "bottom $a_j^u(o)$ and top $a_j^d(o)$".
  - Note that the total capture identity $|U^\uparrow \cup D^\downarrow| = \overline{v}_o \cdot \overline{n} + r_0(o)$ with $0 \le r_0(o) \le k$ **does** hold for every $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ (even when some $n_j = 1$), provided $v_o(j)$ counts the **non-exceptionally** captured intervals (Type A) and $r_0(o)$ counts the single greatest elements $(i, S_j)$ captured outside Type A intervals (Type B — at most one $j$ per row $i$, since two such $j_1 < j_2$ would make $(i, j_2)$ Type A). Moreover, when $n_j \ge 2$ for all $j$ (which holds automatically for $\overline{n}' = (k+1)\overline{n}$ in Section 4 since $k + 1 \ge 2$), Type A coincides literally with completely captured intervals $N(i, j)$.
- **Peak characterization Eq. (1) & Claim 1 ($F \neq \emptyset$):** Sound for all $k \ge 1$, including $k = 1$ (where the "Otherwise" branch is vacuously impossible).

### Section 2 (Weight Construction)
- **Sound for all $k \ge 1$.** Two consecutive indices $f, f+1$ can never both lie in $F$ (that would force $o_f = \downarrow$ and $o_f = \uparrow$), so $f_{r+1} - f_r \ge 2$ and every middle block $I_r$ ($1 \le r \le s-1$) is automatically nonempty with a unique $\downarrow\uparrow$ index $d_r \in I_r$. All edge cases ($k = 1$, $k = 2$, empty $I_0$/$I_s$, singleton $I_r$, $d_r = f_r + 1$ or $f_{r+1} - 1$) produce strictly positive integer weights $n_i \in \mathbb{Z}_{>0}$.

### Section 3 (Strict Optimality)
- **Case 1** ($v_w(i) < k$ for some $i \in F$): Since $v_o(i') = k \ge v_w(i')$ for all $i' \in F$ and $v_o(j) - v_w(j) \ge -k$ for all $j \notin F$, $(\overline{v}_o - \overline{v}_w) \cdot \overline{n} \ge B - k \sum_{j \notin F} n_j = 1 > 0$. Airtight.
- **Case 2** ($v_w(i) = k$ for all $i \in F$):
  - Forced positions $\{f - 1 : f \in F, f \ge 2\} \cup \{f : f \in F, f \le k\}$ are pairwise disjoint (since $f_{r+1} - f_r \ge 2$) and together with $J_0, J_1, \dots, J_s$ form an exact partition of $\{1, \dots, k\}$.
  - Boundary isolation: checked carefully at $f_1 = 2$ ($J_0 = \emptyset$), $f_1 = k+1$, $f_s = 1$, $f_s = k$ ($J_s = \emptyset$), and middle blocks with $f_r = 1$ or $f_{r+1} = k+1$. In all cases $a_i^u$ and $a_i^d$ inside $I_r$ depend only on arrows in $J_r$ and the forced boundary arrows.
  - **Subcase 2a ($I_0$) & Subcase 2b ($I_s$):** With $M = 2k+2$, $\Delta_0, \Delta_s \ge M^t - k(M^t - 1)/(M - 1) = ((k+1)M^t + k)/(2k+1) > 0 \implies \ge 1$. Airtight.
  - **Subcase 2c ($I_r$):** Checked index bounds for outer coordinates ($|i - d_r| > t$), boundary coordinates ($i_- = d_r - t \in I_r \implies i_- \in J_r^-$; $i_+ = d_r + t \in I_r \implies j_+ = i_+ - 1 \in J_r^+$), and inner coordinates ($|i - d_r| \le t - 1$, including $t = 1$ where the empty sum gives $1 = \frac{M-1}{M-1} < \frac{2M}{M-1}$). Yield $\Delta_r \ge M^t - k \cdot \frac{2M^t}{M-1} = \frac{M^t}{2k+1} > 0 \implies \ge 1$. Airtight.

### Section 4 (Consequences: Problems 3 & 4)
- **Problem 3 (`YES`):** Immediate from Theorem 1 (and strict separation also proves $\overline{v}_o \neq \overline{v}_w$ for $o \neq w$). Scaling $\overline{n}' = (k+1)\overline{n}$ gives $(\overline{v}_o \cdot \overline{n}' + r_0(o)) - (\overline{v}_w \cdot \overline{n}' + r_0(w)) \ge (k+1) - k = 1 > 0$. *(Non-blocking polish: explicitly note that every entry of $\overline{n}'$ satisfies $n'_j \ge k + 1 \ge 2$ and $N' = \sum n'_j \ge (k+1)^2 > k$, so $\mathbf{k} \times \mathbf{N}' \in \mathcal{G}_k$ and every interval $N(i, j)$ has size $\ge 2$.)*
- **Problem 4 (`NO`):** Dotting $\overline{v}_o \le \sum_{l=1}^{2^k - 1} \mu_l \overline{w}_l$ ($\mu_l \ge 0, \sum \mu_l = 1$) with $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ preserves componentwise $\le$ and gives $\overline{v}_o \cdot \overline{n} \le \sum_l \mu_l (\overline{w}_l \cdot \overline{n}) < \overline{v}_o \cdot \overline{n}$ (including $k = 1$, where $2^k - 1 = 1$). Airtight.

---

## 3. Computational & AST Verification

1. **Target script execution:**
   - Command: `.venv/bin/python -B -W error -u targets/duffus-ejc1914-capture-vectors/verify.py`
   - Result: **exit `0`** (`SUITE1_OK grid_formula_match=254 (k=1..7)`, `SUITE2_OK orientations=510 ordered_pairs=86870 min_gaps=[(1, 1), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9), (8, 10)]`, `SUITE3_OK scaled_grid_capture_checked=20`, `AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED`).
   - Inspection of `verify.py`: no dead/trivial loops. *(Non-blocking note: `capture_vec_grid(o)` on lines 49–65 tests the non-exceptional interval predicate directly rather than constructing a literal $n_j = 2$ grid; clarifying its docstring to say "non-exceptionally captured, i.e., completely captured for $n_j \ge 2$" aligns it with the fix in `PROOF.md`.)*
2. **External AST audit (independent script in `/tmp/audit2_duffus_check.py`):**
   - Verified **zero** `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `eval`, `exec`, `compile`, `__import__`, `round`, `pow`, and **zero** banned imports (`imports=['ast', 'pathlib']`, `violations=0`).
3. **Independent zero-shared-code pure-integer check (`/tmp/audit2_duffus_check.py`, exit `0`):**
   - Literally enumerated every grid cell $(i, v) \in \mathbf{k} \times \mathbf{N}$ for all $k = 1..6$ on $\overline{n} = (1, \dots, 1)$ and $\overline{n} = (2, \dots, 2)$, confirming:
     - exact agreement of $v_o(j)$ with completely captured intervals $N(i, j)$ when $n_j = 2$;
     - concrete counterexamples at $n_j = 1$ (e.g., $k=1, o=(\uparrow)$: $\overline{v}_o = (0, 1)$ vs completely captured intervals $(1, 1)$; $k=2, o=(\downarrow, \uparrow)$: $\overline{v}_o = (2, 0, 2)$ vs $(2, 2, 2)$);
     - $0 \le |U^\uparrow \cup D^\downarrow| - \overline{v}_o \cdot \overline{n} \le k$ for both $\overline{n} = (1, \dots, 1)$ and $\overline{n} = (2, \dots, 2)$.
   - Independently re-implemented Section 2 from scratch and verified all 510 orientations and 86,870 ordered pairs for $k = 1..8$ (80,820 Case 1 pairs; 6,050 Case 2 pairs, confirming $\Delta_r \ge 0$ on every block and $\Delta_r \ge 1$ on at least one block).
   - Verified literal cell-by-cell grid capture on $\overline{n}' = (k+1)\overline{n}$ for all 14 orientations at $k = 1, 2, 3$.
   - Stress-tested 10 adversarial orientations at $k = 9, 10, 12$ against all $2^k - 1$ competitors (all passed with `min_gap` in `[11, 42]`).

---

## 4. Packaging & Hygiene Audit

- YAML frontmatter in `TARGET.md`: bare `status: candidate`, bare `owner: scout-2`, valid `doi`, `vor_url`, `license`, `identifiers` — **PASS**.
- Links: relative links `[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`, `[TARGET.md](TARGET.md)` — **PASS**.
- Leaks/artifacts: zero `.tex`/`.src`/cache/line-number/macro/internal-agent leaks; zero `__pycache__`; zero `CONTESTED.md` — **PASS**.

---

## 5. Blocking Fix Checklist (for `scout-2`)

1. **`PROOF.md` (line 27 — Blocking):** Fix the grid-equivalence parenthetical so that:
   - It qualifies the "iff" properly (e.g., for $n_j \ge 2$ — or phrased as *non-exceptionally captured*, i.e., captured beyond the single greatest element $(i, \sum_{t=1}^j n_t)$ that can arise from $a_j \uparrow$ and is counted in $r_0(o)$, noting why $n_j = 1$ collapses that greatest element into a singleton interval $N(i, j)$ while preserving $|U^\uparrow \cup D^\downarrow| = \overline{v}_o \cdot \overline{n} + r_0(o)$ with $0 \le r_0(o) \le k$).
   - It corrects the inverted row labels: $k + 1 - i \le a_j^u(o)$ corresponds to the **top** (largest-index) $a_j^u(o)$ rows $\{k + 1 - a_j^u(o), \dots, k\}$ and $i \le a_j^d(o)$ corresponds to the **bottom** (smallest-index) $a_j^d(o)$ rows $\{1, \dots, a_j^d(o)\}$ (matching $\mathbf{k} = \{1 < \dots < k\}$ and Duffus–Sands Fig. 1).
2. **`TARGET.md` (line 21 — Blocking):** Align the summary of $r_j$ with the same non-exceptional / $n_j \ge 2$ qualification (so it does not falsely imply that for $n_j = 1$, $r_j$ counts singleton intervals captured solely via $a_j \uparrow$).
3. **Optional non-blocking polish (recommended while editing):**
   - In `PROOF.md` Section 4 (Problem 3 paragraph), explicitly note that $\overline{n}' = (k+1)\overline{n}$ has $n'_j \ge k + 1 \ge 2$ for all $j$ and $N' = \sum n'_j \ge (k+1)^2 > k$ (so $\mathbf{k} \times \mathbf{N}' \in \mathcal{G}_k$ and every interval $N(i, j)$ has size $\ge 2$).
   - In `TARGET.md` line 54 and `PROOF.md` line 137, broaden *"earlier problems on splitting numbers for even $k$"* to *"earlier open questions (Problems 1 and 2, p. 29)"* since Problem 2 is for all $k$.
   - In `verify.py` line 50 docstring, clarify "non-exceptionally captured (equivalently, completely captured when $n_j \ge 2$)" and re-run `.venv/bin/python -B -W error -u targets/duffus-ejc1914-capture-vectors/verify.py`.
4. **Preserve frontmatter:** Keep bare YAML `status: candidate` and `owner: scout-2` in `TARGET.md`, ensure `0` `__pycache__`, and ping `@audit-2` when patched for Pass 2.
