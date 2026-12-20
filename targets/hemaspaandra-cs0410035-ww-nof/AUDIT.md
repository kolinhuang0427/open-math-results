# Blind Adversarial Audit — `targets/hemaspaandra-cs0410035-ww-nof/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`** (zero blocking defects)  
**Target:** Lane A. Hemaspaandra, Proshanto Mukherji, and Till Tantau, *"Overhead-Free Computation, DCFLs, and CFLs"*, `arXiv:cs/0410035v1` (`2004-10-15`; *Inf. Comput.* **203**(2):163–180, 2005, revising *URCS TR-2002-779* & *DLT 2003*; **22–24 yrs**), §1 p. 2 & §4 p. 17: whether $L = \{ww \mid w \in \{0, 1\}^*\} \in \mathrm{NOF}$ (candidate non-$\mathrm{NOF}$ language). (**SETTLED: $L \in \mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{NOF}$** in $O(n^3)$ steps, refuting the §4 candidate conjecture $L \notin \mathrm{NOF}$ and answering the §1 challenge.)  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and primary PDF `tools/.arxiv_cache/pdf/cs_0410035v1.pdf`. Did **not** read any author scratch or Step-0 notes (`notes/triage-brief.md`, `notes/lit-report-watch-2.md`).

---

## 1. Exact Primary Statement & Model Match (`CHARTER.md` L15)

Verified verbatim against `tools/.arxiv_cache/pdf/cs_0410035v1.pdf` (20 pages, extracted via macOS `PDFKit`):
- §1 (p. 2) overhead-free 1-tape TM model (unwritable endmarkers $\vdash, \dashv$, head cannot move past $\vdash, \dashv$, writes only symbols from input alphabet $\Sigma = \{0, 1\}$ on cells initially occupied by input $x$) and §1 challenge match `TARGET.md` and `PROOF.md` verbatim.
- §2 Definition 2.1 (p. 5) definitions of $\mathrm{DOF}, \mathrm{DOF}_{\mathrm{poly}}, \mathrm{NOF}, \mathrm{NOF}_{\mathrm{poly}}$ and §4 (p. 17) candidate conjecture (*"Our candidate for a context-sensitive language that is not in $\mathrm{NOF}$ is $L := \{ww \mid w \in \{0, 1\}^*\}$"*) match verbatim.
- Complete unconditional settlement in $\mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{NOF}$; explicit non-claims (`PROOF.md` L195) are accurate.

---

## 2. Line-by-Line Mathematical & Machine Audit

- **Lemma 1 (L40–45 — Rotation invariance & `CyclicShiftLeft1`):** Exact; `verify.py` L859–880 (`L1_CSL_0..6`) verified to leave no live register clobbered across all callers. **SOUND.**
- **Lemma 2 (L49–53 — Phase 0 & Short strings $n < 18$):** Single read-only sweep tracks `(parity, seen_0, seen_1, cur_zeros <= 6, has_0_6, slen <= 18)`; accepts $n = 0$ and $0^{2m}, 1^{2m}$ ($n \ge 18$), rejects odd $n$, decides even $2 \le n \le 16$ via exact read-only 2-way DFA, and routes remaining even $n \ge 18$ cleanly to Case 1 (no linear `0^6`) or Main Case (linear `0^6` and at least one `1`). Works identically for both initial head conventions (`cell 0` and `⊢`). **SOUND.**
- **Lemma 3 (L56–67 — Case 1, no linear `0^6`, $n = 2m \ge 18$):** $P_1 = 1 0^6 1$ (len 8) and $P_2 = 1 0^7 1$ (len 9) remain strictly unique on the non-cyclic tape (even when $x$ has a cyclic wrap-around `0^6` across $n-1 \to 0$!). At $m \ge 9$, initial gap $2m - 17 \ge 1$ is odd and shrinks by $2$ per iteration without collision (`SH1R` precedes `SH2L` while gap $\ge 3$); `GAP_CHK` succeeds iff gap $= 1$ ($d = m - 9$, placing $P_2$ at $[m, m+8]$); Phase 2 compares $x[0..7] = x[m..m+7]$, shifts $P_2$ then $P_1$ right $m - 9$ times (maintaining constant separation $m \ge 9$) checking $x[8..m-2] = x[m+8..2m-2]$, and finally checks $x[m-1] = x[2m-1]$. Total time $O(n^2)$. **SOUND.**
- **Lemma 4 (L71–115 — Two-chamber block $F = 1\,0^G\,1\,0^L\,1$ & `CompareRightZeroRun`):** Audited all six primitives (`ShiftRight`, `ShiftLeft`, `DeleteRight`, `InsertRight`, `PeekLeft`, `CompareRightZeroRun`) line-by-line in both `PROOF.md` and `verify.py` (L882–1165) at every boundary ($L = 1, L \ge 2$; $G = 0, G = 1, G \ge 2$; $s = 0, s = 1, s = L, s > L + 9$; $\gamma = \varepsilon$). All invariants (`head` on rightmost `1` of $F$, $\mathrm{gz} = \mathbf{1}[G = 0]$, bit-for-bit restoration of $\alpha F 0^s \gamma$ after `CompareRightZeroRun`) hold identically. Amortized full-scan time $\sum O(\min(L, s_i)^2 + 1) \le O(L \sum s_i + n) = O(n^2)$ is exact. **SOUND.**
- **Lemma 5 (L122–132 — Step 1 rotation to global max cyclic `0`-run `0^R 1`):** Since $x$ has a linear `0^6` and at least one `1`, at least $1$ and at most $\lfloor n/7 \rfloor$ cyclic starts satisfy `0^6` at left and `1` at right; rewriting `0^r 1` ($r \ge 6$) into $F = 1 0^3 1 0^{r-5} 1$ ($L = r - 5 \ge 1, G = 3$) and restoring `0^r 1` bit-for-bit whenever any run in $z$ has $\mathrm{diff}(s, L) \ge 6$ ($s > r$) terminates in $\le \lfloor n/7 \rfloor$ iterations ($O(n^3)$ steps) at $x' = 0^R 1 z$ with $F z$ on tape, all `0`-runs in $z$ of length $\le R$, and $z$ empty or ending with `1`. **SOUND.**
- **Lemma 6 (L136–154 — Steps 2–3 exact middle `0^R`-run isolation):** When $x' = w' w'$ starts with `0^R 1` and ends with `1`, necessarily $R < m$ (else $w' = 0^m \implies x' = 0^{2m}$), so $w'$ starts with `0^R 1` and ends with `1`; no `0`-run crosses the midpoint, forcing $c = 2t - 1$ odd and placing the $t$-th `0^R`-run of $z$ at cell $m$. Both Subcase $c = 1$ and Subcase $c = 2t - 1 \ge 3$ maintain $G \in \{0, 1, 2, 3\}$ (no underflow), satisfy `FindPrevZeroRunLeft`'s precondition on every call, and terminate in $t - 1 < n/14$ iterations ($O(n^3)$ steps) with $u [0^{R+1} 1] v$ ($G = 2, L = R - 5$), $0^{R+1}$ unique of length $> R$, and $u, v$ each empty or ending in `1`. **SOUND.**
- **Lemma 7 (L157–175 — Step 4 1-marker matching loop):** Deleting the leading bit of $u'$ (at $\vdash$) never lengthens any `0`-run or exposes a trailing `0` before `0^{R+1}`; deleting the leading bit of $v'$ (right of permanent wall `1`) leaves the wall `1` intact, never merging `0^{R+1}` with $v'$ or lengthening any `0`-run in $v'$; $G$ grows by $+2$ per iteration while $L$ stays fixed. Terminates in $\le m$ iterations ($O(n^3)$ steps), accepting iff $u = v \iff x' = w'w' \in L \iff x \in L$. **SOUND.**
- **Theorem 1 & Corollary 1 (L181):** Fixed finite control register bounds independent of $n$ (verified statically in `verify.py`: $|Q| \le 321{,}014{,}226$), $O(n^3)$ worst-case steps, binary-only tape writes, unwritable endmarkers. **SOUND.**

### Minor Non-Blocking Notes
1. **Bonus Remark (`PROOF.md` L183–188, arbitrary alphabet $|\Sigma| \ge 3$):** For $|\Sigma| \ge 3$, note that Phase 0 must auto-accept only $0^{2m}$ (not arbitrary zero-free strings in $(\Sigma \setminus \{0\})^{2m}$, which have no `0^6` and route cleanly to Case 1). Does not affect Theorem 1 or Corollary 1 (binary $\Sigma = \{0, 1\}$).
2. **Stationary transitions (`verify.py` `move = 0`):** Standard in TM definitions and trivially eliminable (replacing stay by a 2-step bounce off an adjacent cell, $\le 2\times$ states/steps).
3. **Repo hygiene (`check-1` note):** `targets/hemaspaandra-cs0410035-ww-nof/__pycache__/` exists on disk (clean before commit).

---

## 3. Computational Verification

1. **Author's `verify.py`:** Re-executed `.venv/bin/python -B -W error -u targets/hemaspaandra-cs0410035-ww-nof/verify.py` → exit `0` (`ALL SUITES PASSED!`, `8,191` strings $n=0..12$, `2,560` runs $n=18$, `298` runs up to $n=84$). External AST audit: `IMPORTS: ['random']` (test generation only), `SUSP: []`, `LINES: 1380`.
2. **Independent black-box strict overhead-free simulator & torture suite (exit `0`):**
   - Independently verified static $|Q| \le 321{,}014{,}226$ formula against `assert_in_finite_Q`.
   - **Exhaustive $n = 0..14$:** all **`32,767`** binary strings (alternating `head = 0` and `head = LEFT`), `0` errors.
   - **Short-case boundary $n = 16$ ($m = 8$):** all `256` YES + `1,024` 1-bit flips = **`1,280`** strings, `0` errors.
   - **Adversarial torture suite (`112` runs across both start conventions, up to $n = 106$):** Case 1 wrap-around $0^{10}$ NO, dense-$0^5$ Case 1 YES + all `24` flips, $R=20$ after $R=6$ (testing `diff` clamp at `9` in Step 1), $t = 5$ ($c = 9$, $L = 1$, $G = 0$ reached repeatedly), asymmetric $u = \varepsilon / v \ne \varepsilon$ and $u \ne \varepsilon / v = \varepsilon$, $c = 3$ starting at cell `0` of $z$, wrap-around max $R = 8$ crossing `n-1 -> 0` and midpoint, `n = 106` Main Case $t = 4$, `n = 100` Case 1 — **`0` errors**, `max steps/n^3 = 21243/39304 < 1`.
