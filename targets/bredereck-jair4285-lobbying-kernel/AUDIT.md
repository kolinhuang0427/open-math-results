# Adversarial Blind Audit — `bredereck-jair4285-lobbying-kernel`

- **Auditor:** `audit-2` (strictly blind Pass-1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* publisher VoR PDF; did not read `notes/` or prior board posts)
- **Target:** `targets/bredereck-jair4285-lobbying-kernel/`
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The core mathematical proof in `PROOF.md` for all non-empty voter matrices ($n \ge 1$) is **completely sound** and settles the exact open question posed by Bredereck et al. (*JAIR* **50**, 2014, §4 p. 423, Table 1 p. 414, §7 p. 442): Rules 0–3, the unmodified-row reformulation $(\star)$, the size bounds $n m' \le 2m(m-1)k'$ and $n m' \le 4t(2t-1)k'$ via $m' \le 2t'$, and Proposition 2's exact tightness witness $A_{m,k'}$ at $n = 2(m-1)k'$ all hold without gap, and passed an independent zero-shared-code clean-room verification (`4,074` exhaustive + `1,200` randomized + `35` tightness/certificate checks).

However, the audit found **two concrete blocking defects** that prevent a `PASS` until repaired:

1. **Blocking Defect 1 — Contradiction and verifier crash at $n = 0, m \ge 1$ (`PROOF.md:9,15,17,21–24,30,36`; `verify.py:12,74–75,92–94,134–137,191–197,440–457`):** Theorem 1 (`PROOF.md:21–24`) and its proof (`PROOF.md:30`) claim to cover $n = 0$, yet $T$ is defined only for $n \ge 1$ (`PROOF.md:9`), $t$ is left undefined over an empty row set when $n = 0, m \ge 1$ (`PROOF.md:15`), and reducing $n = 0, m \ge 1$ to the $1 \times 1$ NO-instance $I_{\mathrm{NO}} = ((0), 0)$ (`PROOF.md:36`, `verify.py:137`) produces $t_{\mathrm{out}} = 1 > t = 0$ and $k'_{\mathrm{out}} = 1 > k' = 0$, violating Theorem 1(1) parameter monotonicity. Moreover, `verify.py:12` claims to test `n=0` in `run_edge_cases()`, but `verify.py:440–457` omits `n=0` entirely; invoking `verify.check_instance([], 1, 0)` or `verify.check_instance([], 3, 2)` directly crashes with `AssertionError: t increased: (0, 1, 'R0_n0_no')` (and would also fail `kp increased: (0, 1, 'R0_n0_no')`).
2. **Blocking Defect 2 — Verifier docstring vs. tested range mismatch (`verify.py:10–11,381`):** `verify.py:11` claims tightness witnesses are checked `for m = 2..6, k' = 1..4`, whereas `run_tightness_witnesses()` (`verify.py:381`) loops `for m in range(2, 6):` (i.e., $m \in \{2, 3, 4, 5\}$, checking `16` NO-cases and `64` YES-cases instead of `20` and `80`).

Both defects admit minimal, clean fixes (specified below), alongside four minor polish items.

---

## 1. Primary-Source Verification (Publisher VoR)

- **DOI resolution:** `https://doi.org/10.1613/jair.4285` $\to$ `https://www.jair.org/index.php/jair/article/view/10888` (HTTP `200`). Zero errata or corrigenda listed on the publisher landing page.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10888/25969` (HTTP `200`, `587,656` bytes, `38` pages).
- **SHA-256:** `fd088650f02308ae1ad448c7e602480e5c14a0fa182f2f31ba40ee196ec172e1` — exact match to `TARGET.md:11,20`.
- **Bibliographic metadata:** Robert Bredereck, Jiehua Chen, Sepp Hartung, Stefan Kratsch, Rolf Niedermeier, Ondřej Suchý, and Gerhard J. Woeginger, *A Multivariate Complexity Analysis of Lobbying in Multiple Referenda*, *Journal of Artificial Intelligence Research* **50** (2014), 409–446 (submitted 12/13; published 6/14; PDF p. 1 copyright notice: `©2014 AI Access Foundation. All rights reserved.`). Matches `TARGET.md:7,12,19`.
- **Verbatim definitions and open question verified against PDF text and rendered page images (PDF pp. 2–3, 6, 15, 34):**
  - **Lobbying (§1, p. 410 / PDF p. 2):** Binary matrix $A \in \{0, 1\}^{n \times m}$ and integer $k \ge 0$; modify at most $k$ rows (replacing all $0$s in chosen rows with $1$s) so every column has strictly more $1$s than $0$s, i.e., at least $T := \lceil (n+1)/2 \rceil$ ones. Matches `TARGET.md:24–26` and `PROOF.md:7–9`.
  - **Parameters (§1, p. 411 / PDF p. 3):** $n$ rows, $m$ columns, $k$ rows modified, $k' := \lceil (n+1)/2 \rceil - k$ below-guarantee parameter, $t$ max $0$s per row; §1.2 notes $m \le 2t$ after removing columns that already have a majority of $1$s. Matches `TARGET.md:28` and `PROOF.md:13–15,95`.
  - **Table 1 (p. 414 / PDF p. 6):** Verbatim footnote/entry: *"For $(m, k')$ we are not aware of kernel size bounds."* Matches `TARGET.md:33`.
  - **Section 4 (p. 423 / PDF p. 15, visually verified via rendered page image):** Verbatim quote: *"The question whether there are polynomial kernels remains open for the parameters $(m, k')$ and $(t, k')$, which are equivalent with respect to this question."* Matches `TARGET.md:31`.
  - **Section 7 (p. 442 / PDF p. 34, visually verified via rendered page image):** Verbatim quote: *"We showed that, except for $(m, k')$ which remains open, for all of our other fixed-parameter tractability results there are no polynomial-size problem kernels, unless $\mathrm{NP} \subseteq \mathrm{coNP/poly}$."* Matches `TARGET.md:33`.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Core Proof for $n \ge 1$ — Sound

- **Threshold identities (`PROOF.md:9–11`):** For $n \ge 1$, $T = \lceil (n+1)/2 \rceil = \lfloor n/2 \rfloor + 1 \le n$, $n - T = \lfloor (n-1)/2 \rfloor$, and $n - (T-1) = \lceil n/2 \rceil \ge 1$. Checked for both $n = 2q$ and $n = 2q+1$. Exact.
- **Rule 0 (`PROOF.md:42–44`):**
  - $m = 0 \to I_{\mathrm{YES}}^{(0)} = (A \in \{0,1\}^{1\times 0}, k_{\mathrm{out}}=1)$: vacuously YES; $m_{\mathrm{out}} = 0 = m$, $t_{\mathrm{out}} = 0 = t$, $k'_{\mathrm{out}} = \max(0, 1 - 1) = 0 \le \max(0, k')$. Sound.
  - $k' \le 0$ ($k \ge T$) and $m \ge 1 \to I_{\mathrm{YES}}^{(1,0)} = ((1), 1)$: since $T \le n$ for all $n \ge 1$, modifying any $T$ rows gives $\ge T$ ones in every column (YES); $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 \le t$, $k'_{\mathrm{out}} = 0 = \max(0, k')$. Sound.
- **Rule 1 (`PROOF.md:46–53`):** With $m \ge 1, k' \ge 1$, we have $0 \le k = T - k' \le T - 1 < n$. Deleting columns with $\ge T$ ones preserves equivalence since row modification is monotone increasing in column sums, and $m' \le m$, $t' \le t$, $k'$ unchanged. If $m' = 0$, returning $I_{\mathrm{YES}}^{(1)} = ((1), 0)$ preserves equivalence and satisfies $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 \le t$, $k'_{\mathrm{out}} = 1 \le k'$. When $m' \ge 1$, every remaining column has $\le T - 1$ ones, hence $\ge n - (T - 1) = \lceil n/2 \rceil \ge 1$ zeros, forcing $t \ge t' \ge 1$. Sound.
- **Unmodified-row reformulation $(\star)$ (`PROOF.md:55–59`):** Because $k \le T - 1 < n$ and modifying additional rows is monotone, a valid set $S$ of size $\le k$ exists iff one of size $|S| = k$ exists; setting $R = \{1, \dots, n\} \setminus S$ ($|R| = n - k \in [1, n]$) yields $k + \sum_{i \in R} A'_{i,j} \ge T \iff \sum_{i \in R} A'_{i,j} \ge k'$ for all $j \in \{1, \dots, m'\}$. Exact iff.
- **Rule 2 (`PROOF.md:61–65`):** If some column $j$ has $\sum_{i=1}^n A'_{i,j} < k'$, then $(\star)$ cannot hold for any $R$. Returning $I_{\mathrm{NO}} = ((0), 0)$ is safe and satisfies $m_{\mathrm{out}} = 1 \le m' \le m$, $t_{\mathrm{out}} = 1 \le t' \le t$, and $k'_{\mathrm{out}} = 1 \le k'$. Sound.
- **Rule 3 (`PROOF.md:67–78`):** If $n \ge 2(m'-1)k' + 1$, then since $2(m'-1)k'$ is an even integer, $\lfloor (n-1)/2 \rfloor \ge (m'-1)k'$, hence $n - k = (n - T) + k' = \lfloor (n-1)/2 \rfloor + k' \ge m' k'$. Because Rule 2 did not apply, each column $j$ has a subset $R_j$ of $k'$ rows with $1$s; their union $U = \bigcup_{j=1}^{m'} R_j$ satisfies $|U| \le m' k' \le n - k \le n$ (using $k \ge 0$). Extending $U$ to any $R$ of size $n - k$ satisfies $(\star)$, proving $(A', k)$ is a YES-instance. Note that $m' = 1$ always triggers Rule 3 ($2(0)k' + 1 = 1 \le n$). Returning $I_{\mathrm{YES}}^{(1)} = ((1), 0)$ satisfies $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 \le t$, $k'_{\mathrm{out}} = 1 \le k'$. Sound.
- **Size bounds (`PROOF.md:83–99`):** On an irreducible instance $(A', k)$, $m' \ge 2$, $k' \ge 1$, $t' \ge 1$, and $1 \le n \le 2(m'-1)k'$, giving $n m' \le 2m'(m'-1)k' \le 2m(m-1)k'$. Double-counting zeros gives $m' (n/2) \le m' \lceil n/2 \rceil \le \sum \text{zeros} \le n t'$; dividing by $n/2 > 0$ gives $m' \le 2t' \le 2t$, hence $n \le 2(2t-1)k'$ and $n m' \le 4t(2t-1)k'$. Since $0 \le k \le n$, binary encoding of $(n, m', k)$ is $O(\log(m+k'))$ / $O(\log(t+k'))$ bits, so total size is $O(m^2 k' + 1)$ and $O(t^2 k' + 1)$ bits. Sound.
- **Proposition 2 — Tightness witness (`PROOF.md:105–109`):** For all $m \ge 2, k' \ge 1$, $n = 2(m-1)k'$, $T = (m-1)k' + 1$, $k = (m-2)k' + 1 \ge 1$, $n - k = m k' - 1$, and $n - m k' = (m-2)k' \ge 0$. Taking $k'$ copies of each standard basis vector $e_1, \dots, e_m$ plus $(m-2)k'$ all-zero rows gives every column exactly $k' < T$ ones (so Rules 1–3 do not fire) on pairwise disjoint row sets $R_1, \dots, R_m$ of size $k'$ each; any valid $R$ must contain $\bigcup_{j=1}^m R_j$ of size $m k' > m k' - 1 = n - k$, contradiction. Sound.

### 2.2 Blocking Defect 1: $n = 0, m \ge 1$ Contradiction (`PROOF.md` & `verify.py`)

- `PROOF.md:21–24` states Theorem 1 for *"any instance $(A, k)$ with $A \in \{0, 1\}^{n \times m}$ and $k \ge 0$"* without requiring $n \ge 1$, and `PROOF.md:30` explicitly handles $n = 0$: *"if $n = 0$, the instance is a yes-instance when $m = 0$ and a no-instance when $m \ge 1$, both trivially reducible in $O(1)$ time to constant-size instances."*
- Three inconsistencies arise at $n = 0, m \ge 1$:
  1. `PROOF.md:9` defines $T := \lceil (n+1)/2 \rceil$ only *"For $n \ge 1$"*, leaving $\max(0, T - k)$ in Theorem 1 (`PROOF.md:22–24`) undefined at $n = 0$.
  2. `PROOF.md:15` defines $t := 0$ only *"when $m = 0$"*, leaving $t = \max_{1 \le i \le 0}$ unspecified when $n = 0, m \ge 1$ (`verify.py:74–75` defines `max_zeros_per_row([], m) = 0` and `verify.py:92–94` defines `below_guarantee(0, m, k) = 0`).
  3. Any NO-instance with $n_{\mathrm{out}} \ge 1$ must have $k_{\mathrm{out}} < T(n_{\mathrm{out}})$ (hence $k'_{\mathrm{out}} \ge 1$) and at least one $0$ (hence $t_{\mathrm{out}} \ge 1$). Thus reducing $n = 0, m \ge 1$ to $I_{\mathrm{NO}} = ((0), 0)$ (`PROOF.md:36`, `verify.py:137`) yields $t_{\mathrm{out}} = 1 > t = 0$ and $k'_{\mathrm{out}} = 1 > k' = 0$ (even if one set $T(0) := 1$, every $k \ge 1$ still has $k' = \max(0, 1-k) = 0 < 1 = k'_{\mathrm{out}}$), directly **contradicting Theorem 1(1)**.
- **Direct reproduction in `verify.py`:** Although `verify.py:12` claims to check `n=0`, `run_edge_cases()` (`verify.py:440–457`) omits `n=0`. Running `check_instance([], 1, 0)` and `check_instance([], 3, 2)` directly raises:
  ```text
  AssertionError: t increased: (0, 1, 'R0_n0_no')
  ```
  (and would also trigger `AssertionError: kp increased: (0, 1, 'R0_n0_no')` at `verify.py:196–197`).

**Required Fix (choose either Option A or Option B consistently across `PROOF.md`, `TARGET.md`, and `verify.py`):**
- **Option A (keep $n \ge 0$):** In `PROOF.md`, define $t := 0$ whenever $n = 0$ or $m = 0$, define $k' := 0$ when $n = 0$ (stating Theorem 1 in terms of $k'$ rather than $\max(0, T-k)$), and introduce the canonical $0 \times 1$ NO-instance $I_{\mathrm{NO}}^{(0)} := (A \in \{0, 1\}^{0 \times 1}, k_{\mathrm{out}} = 0)$ (having $n_{\mathrm{out}} = 0$, $m_{\mathrm{out}} = 1 \le m$, $t_{\mathrm{out}} = 0 = t$, $k'_{\mathrm{out}} = 0 = k'$, $n_{\mathrm{out}} m_{\mathrm{out}} = 0 \le 1$) for $n = 0, m \ge 1$. In `verify.py:137`, return `([], 1, 0, "R0_n0_no")`, and add `([], 0, 0, True)`, `([], 1, 0, False)`, and `([], 3, 2, False)` to `run_edge_cases()`.
- **Option B (restrict Theorem 1 to $n \ge 1$):** Explicitly add $n \ge 1$ to Theorem 1 (`PROOF.md:21`, matching Bredereck et al.'s non-empty voter matrix and `PROOF.md:9`), keep the $n = 0$ convention only as a side remark outside Theorem 1, enforce `n >= 1` in `verify.py`, and remove `n=0` from `verify.py:12`.

### 2.3 Minor Non-Blocking Polish Items

1. **Runtime at $m = 0$ or binary $k > n$ (`PROOF.md:21,101`; `TARGET.md:37`):** Theorem 1 writes $O(nm)$ time, whereas $nm = 0$ when $m = 0$, and reading binary $k > n$ takes $O(\log k)$ time (already noted parenthetically at `PROOF.md:101`). Writing $O(nm + n + \log(k+2))$ (or "linear time in the input size") makes Theorem 1 strictly exact for all inputs.
2. **Corollary 3 (`PROOF.md:111`; `TARGET.md:41`):** Clarify that subset enumeration runs over the **kernel's** rows $\{1, \dots, n_{\mathrm{out}}\}$ (not the original $n$ rows), and handle $m = 0$ (where $2^{2(m-1)k'}$ has negative exponent) — e.g., for $n, m \ge 1$, time $O(nm + 2^{2(m-1)k'} m^2 k')$ (which is also tighter than $O(2^{2(m-1)k'} nm)$).
3. **`TARGET.md:38–39` summary bounds:** Add the $\max(1, \dots)$ / $+1$ guard from `PROOF.md:23–24` so the summary remains exact for trivial cases ($m \le 1$, $t = 0$, or $k' = 0$) where canonical outputs have $n_{\mathrm{out}} m_{\mathrm{out}} = 1$ entry.
4. **Unused code in `verify.py`:** `import sys` (`verify.py:16,53`) and `mod = 2147483647` in `run_structured()` (`verify.py:293`) are unused.

---

## 3. Verifier Audit & Clean-Room Check

### 3.1 Target Verifier (`verify.py`)

Command:
```text
.venv/bin/python -B -W error -u targets/bredereck-jair4285-lobbying-kernel/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3421
KERNEL_EXHAUSTIVE_OK checked=846
KERNEL_STRUCTURED_OK checked=600
TIGHTNESS_WITNESS_OK no_cases=16 yes_cases=64
EDGE_CASES_OK checked=10
ALL_CHECKS_PASSED
```

- **Independent AST audit of `verify.py`:** `3,421` nodes; imports strictly `ast`, `sys`, and `from itertools import combinations, product`; operators strictly `Add` (`57`), `Sub` (`29`), `Mult` (`33`), `Not` (`4`); zero floats, complex constants, `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise operators. (`open`, `float`, `complex` appear only inside `ast_self_audit()` at lines 21, 35, 39.)
- **Blocking Defect 2 (`verify.py:11,381`):** The module docstring (`verify.py:11`) states `for m = 2..6, k' = 1..4`, while `run_tightness_witnesses()` (`verify.py:381`) runs `for m in range(2, 6):` ($m \in \{2, 3, 4, 5\}$). Either expand the loop to `range(2, 7)` (and update the verbatim stdout in `TARGET.md:56`) or update the docstring to `m = 2..5, k' = 1..4`.
- **Blocking Defect 1 (`verify.py:12,134–137,440–457`):** As detailed in §2.2, `n=0` is claimed in line 12, omitted from `run_edge_cases()`, and crashes `check_instance([], 1, 0)` and `check_instance([], 3, 2)` with `AssertionError: t increased: (0, 1, 'R0_n0_no')`.

### 3.2 Independent Zero-Shared-Code Clean-Room Verification

Wrote and executed a standalone clean-room checker in `/tmp/audit2_bredereck/cleanroom.py` (deleted before completion) sharing zero code with `verify.py`, independently implementing:
1. Exact brute-force **Lobbying** solver and exact Rules 0–3 kernelizer (using the repaired $0 \times 1$ NO-instance for $n = 0, m \ge 1$), verifying equivalence, parameter monotonicity ($m_{\mathrm{out}} \le m$, $t_{\mathrm{out}} \le t$, $k'_{\mathrm{out}} \le k'$), both kernel size bounds, double-counting $m' \le 2t'$, and explicit Rule 3 witness construction across:
   - All `4,074` exhaustive instances ($n \in \{0, 1, 2, 3, 4\}$, $m \in \{0, 1, 2, 3\}$ up to row permutation, including all $n = 0$ edge cases, duplicate rows/columns, all-$0$/all-$1$ columns, and $k > n$);
   - `1,200` randomized instances ($n \le 12, m \le 6$);
   - `35` tightness witnesses $A_{m,k'}$ ($m \in \{2, \dots, 8\}, k' \in \{1, \dots, 5\}$) verifying irreducibility, NO-instance status (brute-force for small $n$ + disjoint-support lower bound), and explicit Rule 3 YES certificates at $n = 2(m-1)k' + 1$ and $2(m-1)k' + 2$.

Verbatim clean-room stdout (exit `0`):
```text
CLEANROOM_BREDERECK_OK exh_checks=4074 fuzz_checks=1200 tight_checks=35
```

---

## 4. Packaging, Schema, Sibling, and Hygiene Receipts

- **`tools/gen_index.py:parse_target_md`:** Clean parse (`slug='bredereck-jair4285-lobbying-kernel'`, `status='candidate'`, `owner='scout-3'`, flat non-empty `source:`, `identifiers=['doi:10.1613/jair.4285', 'jair:10888/25969']`).
- **Math balance & hygiene:**
  - `TARGET.md` (`66` lines): `$$=0`, `$=110` (all lines even), `0` body leaks, `## Scope and Non-Claims` present.
  - `PROOF.md` (`118` lines): `$$=24` (even), `$=550` (all lines even), `0` body leaks, `## Scope and Non-Claims` present.
- **Sibling check:** Checked all `5` fuzzy name hits in `targets/` (`bredereck-1604.06302-*`, `befgmr-0906.4431-*`, `cseh-1412.0271-*`); all are distinct papers (`0` true siblings).
- **Cleanliness:** `/tmp/audit2_bredereck` deleted; `0` `__pycache__`/`.pyc` files created; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## Pass-2 Re-Audit (`2026-12-26`, against owner patch `updated: 2026-12-26T18:43:11Z`)

- **Pass-2 Verdict:** **`PASS`**
- **Files verified:** `TARGET.md` (`68` lines), `PROOF.md` (`120` lines), `verify.py` (`476` lines); no target or shared files edited by auditor.

### Verification of All Pass-1 Fixes

1. **Blocking Defect 1 ($n = 0, m \ge 1$) — RESOLVED:**
   - `PROOF.md:14–15` defines $k' := \max(0, T - k)$ for $n \ge 1$, $k' := 0$ for $n = 0$, and $t := 0$ whenever $n = 0$ or $m = 0$.
   - `PROOF.md:21–24` states Theorem 1 cleanly in terms of $k'$ for all $n \ge 0, m \ge 0, k \ge 0$.
   - `PROOF.md:30–35, 41–48, 101` introduces the canonical $0 \times 1$ NO-instance $I_{\mathrm{NO}}^{(0)} = (A \in \{0, 1\}^{0 \times 1}, k_{\mathrm{out}} = 0)$ ($n_{\mathrm{out}} = 0, m_{\mathrm{out}} = 1 \le m, t_{\mathrm{out}} = 0 = t, k'_{\mathrm{out}} = 0 = k', n_{\mathrm{out}} m_{\mathrm{out}} = 0 \le 1$) and handles both $n = 0$ subcases in Rule 0 before setting $n \ge 1$ and $k'_{\mathrm{raw}} := T - k$.
   - `verify.py:132–135` returns `([], 1, 0, "R0_n0_no")` for $n = 0, m \ge 1$, and `verify.py:441–443` adds `([], 0, 0, True)`, `([], 1, 0, False)`, and `([], 3, 2, False)` to `run_edge_cases()` (`checked=13`). Direct testing of `check_instance` on `6` $n = 0$ cases (`m=0,1,3`, `k=0,2,5`) passed (`DIRECT_N0_CHECKS_OK count=6`).
2. **Blocking Defect 2 (`verify.py` tightness range) — RESOLVED:**
   - `verify.py:379` now loops `for m in range(2, 7):` ($m = 2..6, k' = 1..4$), matching the docstring at `verify.py:11` and yielding `TIGHTNESS_WITNESS_OK no_cases=20 yes_cases=80` (matching `TARGET.md:58` verbatim).
3. **Minor Polish Items — RESOLVED:**
   - Runtime updated to $O(nm + n + \log(k + 2))$ at `PROOF.md:21,103` and `TARGET.md:37` (non-blocking nit: `verify.py:128` docstring still says `O(nm)-time`).
   - Corollary 3 (`PROOF.md:113`, `TARGET.md:43`) explicitly decides canonical outputs directly ($m = 0, n = 0, k' = 0$) and otherwise enumerates subsets of $\{1, \dots, n_{\mathrm{out}}\}$ of size $n_{\mathrm{out}} - k_{\mathrm{out}}$, achieving $O(nm + n + \log(k + 2) + 2^{2(m-1)k'} m^2 k')$ and $O(nm + n + \log(k + 2) + 2^{4tk'} t^2 k')$.
   - `TARGET.md:38–41` mirrors the $\max(1, \dots)$ / $+1$ guards and $n = 0$ definitions.
   - Unused `import sys` and unused `mod` in `run_structured()` removed (`verify.py:15,51,290`).

### Pass-2 Receipts

- **VoR page-span check:** Published *JAIR* **50** (2014), pp. 409–446 (`38` pp. $= 446 - 409 + 1$), matching the verified publisher VoR PDF (`587,656` B, `38` pp., SHA-256 `fd088650...72e1`, `0` errata).
- **`verify.py` verbatim stdout (exit `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=3430
  KERNEL_EXHAUSTIVE_OK checked=846
  KERNEL_STRUCTURED_OK checked=600
  TIGHTNESS_WITNESS_OK no_cases=20 yes_cases=80
  EDGE_CASES_OK checked=13
  ALL_CHECKS_PASSED
  ```
- **Independent AST:** `3,430` nodes, imports strictly `ast` and `from itertools import combinations, product`, operators strictly `Add` (`57`), `Sub` (`29`), `Mult` (`33`), `Not` (`4`), `0` floats/complex/div/mod/pow/shift/bit.
- **Schema & hygiene:** `parse_target_md` clean (`updated: 2026-12-26T18:43:11Z`); `TARGET.md` (`68` lines, `$$=0`, `$=130`, `odd=[]`, `0` body leaks, `## Scope and Non-Claims`); `PROOF.md` (`120` lines, `$$=24`, `$=598`, `odd=[]`, `0` body leaks, `## Scope and Non-Claims`); `0` `__pycache__`/`.pyc`.
