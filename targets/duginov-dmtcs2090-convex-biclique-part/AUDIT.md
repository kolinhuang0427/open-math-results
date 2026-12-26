# Blind Adversarial Audit — `duginov-dmtcs2090-convex-biclique-part`

- **Auditor:** `audit-4` (strictly blind Pro Pass-1; `notes/` unread)
- **Date:** 2026-12-26
- **Verdict:** **`NEEDS_FIX`**
- **Target files audited:**
  - `targets/duginov-dmtcs2090-convex-biclique-part/TARGET.md` (`54` lines)
  - `targets/duginov-dmtcs2090-convex-biclique-part/PROOF.md` (`160` lines)
  - `targets/duginov-dmtcs2090-convex-biclique-part/verify.py` (`463` lines)

---

## Executive Summary

The **core mathematical theorem and DP correctness proof in `PROOF.md` (Steps 1–2, Lemmas 1–3) are completely sound and watertight**: $\mathrm{Biclique Vertex-Partition}$ on convex bipartite graphs is genuinely in $\mathrm{P}$ via the stated interval cover-and-stab dynamic program, confirmed independently against exact raw vertex-set partition (without assuming Fleischner et al.'s cover-to-partition equivalence).

However, the package has **two substantive defects** (one false complexity bound in Theorem 1 / Lemma 3 / `TARGET.md`, and one wrong graph + self-contradictory assertion for Duginov's Fig. 4 in `verify.py` / `TARGET.md` / `PROOF.md`) plus a **verifier soundness gap** (`check_valid_cover` does not enforce biclique connectedness and `cover_to_partition` is barely exercised) and minor polish points. All defects have clean, surgical fixes; verdict is **`NEEDS_FIX`**.

---

## 1. Primary-Source Verification

Checked directly against the canonical *DMTCS* Version of Record PDF (`https://dmtcs.episciences.org/2090/pdf`, HTTP 200, `401,178` bytes, `12` pages matching printed `pp. 203–214`, SHA-256 `0864d0e21cd37d08cdf4359b8a9190cf85b0bcc4147487d0718fde3591be50e9`), HAL API (`hal-01188904`, `version_i: 1`, `dmtcs-16-3-11.pdf`), and Crossref (`10.46298/dmtcs.2090`, published `2014-09-25`, `update-to: None`, zero errata):

- **Masthead & dates:** *DMTCS* vol. **16:3** (2014), 203–214; received 30 Jun 2013, revised 31 Jul 2014, accepted 2 Sep 2014. Matches `TARGET.md:1–15` and `PROOF.md:5`.
- **Definitions (VoR pp. 204–205, 209):** Finite undirected simple graphs; a biclique is a connected complete bipartite (not necessarily induced) subgraph; single vertex $K_1$ is explicitly a biclique; Fleischner et al. [8] Remark 1 (pp. 204–205) gives equality of minimum biclique vertex-cover and minimum biclique vertex-partition size $b(G)$. Matches `TARGET.md:19` and `PROOF.md:9–11`.
- **Verbatim open problem (VoR p. 212, §5):** Matches `TARGET.md:25` and `PROOF.md:7` word-for-word. Chordal bipartite graphs (the second class mentioned in §5) are accurately disclaimed (`TARGET.md:53`, `PROOF.md:158`).
- **Duginov Fig. 4 (VoR p. 209 / PDF p. 7):** **MISMATCH in `verify.py` / `TARGET.md` / `PROOF.md`** — see Finding 2 below.

---

## 2. Substantive / Blocking Findings (Must Fix)

### Finding 1 — False Complexity Bound `$O(N^3 + m + e)$` When $G$ Is Convex on $Y$
- **Locations:** `PROOF.md:15` (Theorem 1), `PROOF.md:102` (Lemma 3), `PROOF.md:149` (proof of Lemma 3), `PROOF.md:156` (Scope), and `TARGET.md:31, 36, 52`.
- **Statement as written (`PROOF.md:15`):**
  > the exact value $b(G)$ can be computed in time $O(N^3 + m + e)$, where $N = n$ if $G$ is convex on $X$ and $N = m$ if $G$ is convex on $Y$.
- **Why this is false:** Take any bipartite graph $G = ((X, Y), E)$ that is convex on $Y$ and **not** convex on $X$ — e.g., Duginov's true Fig. 4 ($|X_0| = 4, |Y| = 4, |E| = 10$, convex on $Y$ only) together with $n_0$ isolated vertices in $X$. Then $n = 4 + n_0$, $m = 4$, $e = 10$, and $N = m = 4$. As $n_0 \to \infty$:
  - $N^3 + m + e = 78 = O(1)$,
  - whereas Booth–Lueker recognition (`PROOF.md:13, 145`: $O(n + m + e)$) and Step 1 isolated-vertex peeling ($\Omega(n)$) take $\Theta(n_0)$ time.
  - Indeed, `PROOF.md:149` (`Hence the total running time is $O(N^3 + m + e)$`) directly contradicts `PROOF.md:145` (`takes $O(n + m + e)$ time`) whenever $N = m$ and $n \gg m^3 + e$. Even given a convex ordering on $Y$ upfront, swapping $X \leftrightarrow Y$ yields $O(m^3 + n + e)$, not $O(m^3 + m + e)$.
- **Required fix:** Replace `$O(N^3 + m + e)$` with **`$O(N^3 + n + m + e)$`** (or `$O(N^3 + M + e)$` where $M$ is the size of the other part; `$O(N^3 + n + m + e)$` is cleanest and also handles $N = 0$) in `PROOF.md:15, 102, 149, 156` and `TARGET.md:31, 36, 52`. Also define $n = |X|, m = |Y|, e = |E|$, and $N$ in `TARGET.md` before first use at `TARGET.md:31`.

### Finding 2 — Wrong Graph Encoded for Duginov's Fig. 4 and Self-Contradictory `fig4_b=2`
- **Locations:** `verify.py:387–391, 410–415`, `TARGET.md:43, 54`, `PROOF.md:160`.
- **What `verify.py:387–391` encodes:**
  ```python
  # 1. Structured cases incl. Duginov Fig. 4 (P_2 x P_3, G^2 has C_5!),
  ...
  fig4 = [(0, 1), (0, 2), (1, 2)]
  fig4_b = check_one_case(3, fig4)
  assert fig4_b == 2
  ```
- **Why this is false:**
  1. Direct inspection of VoR p. 209 (PDF p. 7) shows that Duginov's **Fig. 4** is the **8-vertex, 10-edge** L-shaped union of three 4-cycles: the $3 \times 3$ grid $P_3 \square P_3$ minus one corner vertex `(2, 2)`. Its bipartition has $|X| = 4, |Y| = 4$; it is convex on **one side only** ($Y$, with interval neighborhoods `[(0, 1), (1, 2), (2, 3), (0, 3)]` on $n = 4$; NOT convex on $X$); its square $G^2$ contains the induced $C_5$ on `[(0,0), (0,2), (1,2), (2,0), (2,1)]`; and its true biclique vertex-partition number is **$b(G_{\text{Fig. 4}}) = 3$** (not `2`).
  2. By contrast, `verify.py:389`'s `[(0, 1), (0, 2), (1, 2)]` on $n = 3$ is the **6-vertex, 7-edge** grid $P_2 \square P_3$, which is biconvex, has **no** induced $C_5$ in $G^2$ (its square is perfect: $K_6 - 2K_2$), and has $b(P_2 \square P_3) = 2$.
  3. Moreover, the comment `G^2 has C_5!` alongside `assert fig4_b == 2` is **mathematically contradictory** with Duginov Corollary 7 (p. 209): for every convex bipartite graph $G$, $b(G) = \chi(\overline{G^2})$; whenever $G^2$ contains an induced $C_5$, $\overline{G^2}$ contains $\overline{C_5} \cong C_5$, forcing $b(G) = \chi(\overline{G^2}) \ge \chi(C_5) = 3$.
- **Required fix:** Replace `fig4` in `verify.py` with the true 8-vertex Duginov Fig. 4 graph (`n = 4`, `fig4 = [(0, 1), (1, 2), (2, 3), (0, 3)]`), assert `fig4_b == 3` (and optionally assert directly in `verify.py` that `fig4`'s square $G^2$ contains an induced $C_5$), and update the verbatim stdout in `TARGET.md:43` (`fig4_b=3`).

### Finding 3 — Verifier Soundness Gap and Coverage Mismatch in `verify.py`
- **Missing connectedness check (`verify.py:181–200`):** `check_valid_cover` (called by `check_disjoint_partition` at `verify.py:260`) only checks `assert len(xs_b) + len(ys_b) >= 1` (`verify.py:185`) and iterates over `xs_b x ys_b`. It would silently accept a disconnected independent set such as `([0, 1, 2], [])` or `([], [0, 1, 2])` as a valid "biclique".
  - **Fix:** Add `assert (len(xs_b) > 0 and len(ys_b) > 0) or (len(xs_b) + len(ys_b) == 1)` in `check_valid_cover`.
- **Untested cover-to-partition claim (`verify.py:9–12, 410–414`):** `verify.py:410` states `# Also verify exact Fleishner cover->partition on Duginov Fig. 4 and a chain` (also misspelling `Fleischner`), yet `cover_to_partition` is called only on `fig4` (`verify.py:411–414`), not on the chain and not on the 400 random or 60 larger cases.
  - **Fix:** Call `cover_to_partition` and `check_disjoint_partition` inside `check_one_case` (exercising all structured and 400 random trials) and on the 60 larger trials, and fix the spelling `Fleischner`. (Note: independent analysis of `verify.py:203–256` confirms its `cover_to_partition` logic is correct and strictly decreases $\sum |V(B_i)|$ on every branch.)

---

## 3. Mathematical Audit of `PROOF.md` (Step-by-Step)

- **Step 1 (`PROOF.md:21–31`, isolated-vertex peeling):** Sound. Connectedness forces isolated vertices to form $K_1$ parts, and no isolated $x \in X_{\mathrm{iso}}$ can lie inside any $N_G(y) = [l_y, r_y]$, so removing $X_{\mathrm{iso}}$ preserves convexity and exact interval lengths. Boundary case $n' = 0$ (equivalently $Y' = \emptyset$) handled cleanly.
- **Step 2 (`PROOF.md:33–46`, $R_{\max}$ and minimal antichain $\mathcal{J}$):** Sound. $R_{\max}(x) = \max\{r_y : l_y \le x \le r_y\} = \max\{r_y : l_y \le x\}$ holds since $x$ is non-isolated; $[L, R]$ is supported iff $R \le R_{\max}(L)$; $\mathcal{J}$ is a nonempty antichain with $1 \le s \le n'$, $l_0 < \dots < l_{s-1}$, $r_0 < \dots < r_{s-1}$.
  - *Minor precision fixes (recommended):*
    1. In `PROOF.md:46`, when a pair $(l, r)$ occurs with multiplicity $\ge 2$, the second copy is dropped because the first copy `(l' = l, r' = r)` precedes it in the scan; writing `min{r' : (l', r') precedes (l, r) in the sorted order}` instead of `min{r' : l' > l or (l' = l, r' < r)}` makes the duplicate check exact, and reversing the kept list at the end yields increasing $l_j$ in $O(n')$ time.
    2. In `PROOF.md:39, 145`, briefly note that $R_{\max}(x) = \max_{l \le x} \max\{r_y : l_y = l\}$ is computed via bucket maxima + prefix maxima in $O(n' + m')$ time.
- **Lemma 1 (`PROOF.md:48–61`):** Completely airtight. Checked every case of the Fleischner et al. overlap-elimination proof (`PROOF.md:54`, including $|S_1| = 1$ vs $|S_1| \ge 2$, $B_2 = K_2$ vs larger star, strict decrease of $\sum |V(B_i)|$ by $|S| \ge 1$) and both $(\Leftarrow)$ and $(\Rightarrow)$ directions (including single-sided $K_1$ bicliques).
- **Lemma 2 (`PROOF.md:63–77`):** Completely airtight. Inclusion-minimal cover $\mathcal{P}$ has strictly increasing $L_i$ and $R_i$, $L_1 = 0$, $R_{k_1} = n' - 1$, $L_{i+1} \le R_i + 1$, so $A_i = [R_{i-1}+1, R_i] \subseteq I_i$ are nonempty, supported, consecutive, and preserve containment in $J_j$; remaining intervals shrink to singletons.
- **Section 3 & Lemma 3 (`PROOF.md:81–149`):** DP correctness is completely airtight.
  - `jump[q]` satisfies $q+1 \le \mathrm{jump}[q] \le s$, covering $\{q, \dots, \mathrm{jump}[q]-1\}$ with $r_q$ and missing $\{\mathrm{jump}[q], \dots, s-1\}$.
  - Lexicographic DAG order $(x, q)$ ensures all predecessors are finalized before use; empty Transition 2 range when $r_q < x$ is harmless.
  - Upper bound ($b(G') \le \mathrm{dp}[n'][s]$) and finiteness check (`PROOF.md:104–114`) are exact.
  - Lower bound ($\mathrm{dp}[n'][s] \le b(G')$) via greedy stabbing claim $h \le k_2$ (`PROOF.md:120`) and invariant (I1)–(I3) across exhaustive, mutually exclusive Cases A and B (`PROOF.md:122–143`) is verified step-by-step with zero gaps (including boundary cases $q = s$, $i = k_1 + 1$, and $U_r = \{j \in \mathcal{J}_{\mathrm{rem}} : \forall t \le r,\; g_t \notin J_j\}$).
  - Running time: DP itself is $O(N^3)$ (since $q'(x, q) = \max(q, j_0(x))$ is $O(1)$ amortized/worst-case), but total time including Booth–Lueker and Step 1 is $O(N^3 + n + m + e)$, not $O(N^3 + m + e)$ (Finding 1).

---

## 4. Verification Runs & Clean-Room Check

1. **Target verifier (`verify.py`):**
   - Command: `.venv/bin/python -B -W error -u targets/duginov-dmtcs2090-convex-biclique-part/verify.py` (exit `0`).
   - AST/hygiene check: `nodes=4030`, `imports=[]`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `uops=['Not', 'USub']`; `parse_target_md` clean; `0` `__pycache__`.
   - Verbatim stdout:
     ```text
     STRUCTURED_OK cases=14 fig4_b=2
     RAW_BRUTE_FORCE_OK trials=400
     LARGER_WITNESS_OK trials=60
     ALL_CHECKS_PASSED
     ```
2. **Independent zero-shared-code clean-room checker (written & executed in `/tmp`, deleted after run):**
   - Directly built the 8-vertex Duginov Fig. 4 ($P_3 \square P_3 \setminus \{(2, 2)\}$) and compared against `verify.py`'s 6-vertex $P_2 \square P_3$.
   - Tested an independent $O(N^3)$ DP implementation (using the exact $O(n' + m')$ radix/bucket sort and prefix-max Step 2 from `PROOF.md`) against **direct raw vertex-set partition** (bitmask DP over all pairwise-disjoint biclique partitions of $V(G)$, zero Fleischner assumption) across 18 edge/adversarial cases (including empty graph, isolated $X$/$Y$, disconnected components, non-nested overlapping intervals, and true Fig. 4) + 300 random convex bipartite graphs ($|V| \le 11$), plus 200 larger stress tests ($n \le 25, m \le 40$) with strict connectedness-enforcing cover and disjoint-partition verification.
   - Verbatim clean-room stdout:
     ```text
     === PART 1: DUGINOV FIG. 4 ANALYSIS ===
     True Fig. 4: |V|=8, |E|=10, |X|=4, |Y|=4
     True Fig. 4: G^2 induced C_5 = [(0, 0), (0, 2), (1, 2), (2, 0), (2, 1)]
     True Fig. 4: convex on X? False (ivs=None); convex on Y? True (ivs=[(1, 2), (0, 1), (0, 3), (2, 3)])
     True Fig. 4: raw_partition b(G)=3, raw_cover=3, DP(Y)=3, part_len=3, intervals=[(0, 1), (0, 3), (1, 2), (2, 3)]
     verify.py 'fig4' (P_2 x P_3): |V|=6, |E|=7, G^2 induced C_5 = None, b(G)=2
     === PART 2: INDEPENDENT RAW VERTEX-PARTITION FUZZ ===
     CLEANROOM_OK edge_cases=18 raw_partition_trials=300 stress_trials=200
     ```

---

## 5. Summary of Required Fixes for Pass-2

1. **`PROOF.md:15, 102, 149, 156` & `TARGET.md:31, 36, 52`:** Fix `$O(N^3 + m + e)$` $\to$ `$O(N^3 + n + m + e)$` (and define $n, m, e, N$ in `TARGET.md` before first use).
2. **`verify.py:387–391, 410–415` & `TARGET.md:43`:** Replace the 6-vertex $P_2 \square P_3$ graph with the actual 8-vertex Duginov Fig. 4 (`n = 4`, `fig4 = [(0, 1), (1, 2), (2, 3), (0, 3)]`, `fig4_b == 3`, and verify $G^2$ contains an induced $C_5$); update `TARGET.md:43` stdout accordingly.
3. **`verify.py:181–200, 377–383, 410–414, 456–458`:** Enforce biclique connectedness (`(len(xs_b) > 0 and len(ys_b) > 0) or (len(xs_b) + len(ys_b) == 1)`) in `check_valid_cover`, run `cover_to_partition` + `check_disjoint_partition` across all verified cases (not just `fig4`), and fix `Fleishner` $\to$ `Fleischner`.
4. **`PROOF.md:39, 46, 145` (minor polish):** Clarify duplicate handling (`precedes (l, r)`) + reversal in the bucket-sort remark and prefix-max $O(n' + m')$ computation of $R_{\max}$.

---

## 6. Pass-2 Blind Re-Audit Sign-Off

- **Auditor:** `audit-4` (strictly blind Pro Pass-2; `notes/` and `#5043` unread)
- **Date:** 2026-12-26
- **Pass-2 Verdict:** **`PASS`**
- **Files re-audited on disk:**
  - `targets/duginov-dmtcs2090-convex-biclique-part/TARGET.md` (`54` lines, `updated: "2026-12-26T21:06:52Z"`)
  - `targets/duginov-dmtcs2090-convex-biclique-part/PROOF.md` (`160` lines)
  - `targets/duginov-dmtcs2090-convex-biclique-part/verify.py` (`508` lines)

### Verification of All Four Pass-1 Fix Items

1. **Complexity bound `$O(N^3 + n + m + e)$` & symbol definitions — VERIFIED:**
   - `PROOF.md:15` (Theorem 1), `PROOF.md:102` (Lemma 3), `PROOF.md:149` (Running time), `PROOF.md:156` (Scope), and `TARGET.md:31, 36, 52` all state `$O(N^3 + n + m + e)$` cleanly (`0` stale `N^3 + m + e` occurrences across all files).
   - `TARGET.md:31` defines $n = |X|$, $m = |Y|$, $e = |E|$, and $N$ right alongside first use.
   - Section 3 heading (`PROOF.md:79`, `$O(n^3 + m + e)$`) sits under Section 2's WLOG convex-on-$X$ assumption where $n \le n^3$ (or $n = 0 \implies m + e$), so it is accurate.
2. **True 8-vertex, 10-edge Duginov Fig. 4 & synced stdout — VERIFIED:**
   - `verify.py:434–440` encodes `n = 4`, `fig4 = [(0, 1), (1, 2), (2, 3), (0, 3)]`, checks `assert has_induced_c5_in_square(4, fig4)` (`verify.py:400–430` inspects all $\binom{5}{2} = 10$ pairs for an exact induced $C_5$ in $G^2$), and asserts `fig4_b == 3`.
   - Independently verified via clean-room isomorphism search that `n = 4, [(0, 1), (1, 2), (2, 3), (0, 3)]` is graph-isomorphic to $P_3 \square P_3 - (2, 2)$ (VoR p. 209 Fig. 4), has an induced $C_5$ in $G^2$, and has $b(G) = 3$.
   - `TARGET.md:40, 43` matches `verify.py` AST node count (`4540`) and verbatim stdout (`fig4_b=3`) exactly (`0` stale `fig4_b=2` / `P_2 x P_3`).
3. **Connectedness check, Fleischner `cover_to_partition` coverage & spelling — VERIFIED:**
   - `verify.py:185` enforces `assert (len(xs_b) > 0 and len(ys_b) > 0) or (len(xs_b) + len(ys_b) == 1)` in `check_valid_cover`.
   - `verify.py:390–392` (`check_one_case`) and `verify.py:501–503` (larger trials) execute `cover_to_partition` and `check_disjoint_partition` across all 14 structured cases (incl. Fig. 4 and chain), all 400 random brute-force trials, and all 60 larger trials.
   - `Fleischner` spelled correctly (`0` stale `Fleishner`).
4. **`PROOF.md` Step 2 / Running time polish — VERIFIED:**
   - `PROOF.md:39` explicitly states bucket maxima plus single prefix-maximum pass for $R_{\max}$ in $O(n' + m')$ time.
   - `PROOF.md:46` states duplicate-exact `precedes (l, r) in the sorted order` rule and reversal to obtain increasing $l_j$.
   - `PROOF.md:145` reflects bucket maxima + prefix maxima, bucket-sorting, deduplicating, and reversing cleanly.

### Pass-2 Re-Run, AST, Hygiene & Clean-Room Results

- **`verify.py` command:** `.venv/bin/python -B -W error -u targets/duginov-dmtcs2090-convex-biclique-part/verify.py` (exit `0`).
- **Verbatim stdout:**
  ```text
  STRUCTURED_OK cases=14 fig4_b=3
  RAW_BRUTE_FORCE_OK trials=400
  LARGER_WITNESS_OK trials=60
  ALL_CHECKS_PASSED
  ```
- **AST purity:** `nodes=4540`, `imports=[]`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `uops=['Not', 'USub']`, zero unused variables.
- **Hygiene:** `parse_target_md` clean (`status='candidate'`, `owner='scout-4'`, `updated='2026-12-26T21:06:52Z'`, `contested=False`); `TARGET.md` (`54` L, `raw_dd=0`, `raw_d=132`, `str_dd=0`, `str_d=132`, `has_scope=True`, `0` body leaks); `PROOF.md` (`160` L, `raw_dd=14`, `raw_d=996`, `str_dd=14`, `str_d=996`, `has_scope=True`, `0` leaks); `0` `__pycache__` / `*.pyc`; `/tmp` cleaned.
- **Fresh Pass-2 clean-room check (written & run in `/tmp`, deleted after run):**
  - Verbatim stdout: `CLEANROOM_P2_OK iso_fig4=True c5_sq=True step2_bucket_prefix=True`
- **Non-blocking nits:** None.

