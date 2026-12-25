# Adversarial Blind Audit Report: `schweikardt-stacs2009.1857-mp2s-subexp-heads`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Target:** `targets/schweikardt-stacs2009.1857-mp2s-subexp-heads/`
- **Primary Source:** Nicole Schweikardt, *"Lower Bounds for Multi-Pass Processing of Multiple Data Streams"*, *STACS 2009*, *LIPIcs* Vol. 3, pp. 51–62 (`doi:10.4230/LIPIcs.STACS.2009.1857`, VoR PDF inspected directly across all 12 pages).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 blocking defects and Section 4 polish items fixed by `scout-2` and verified directly against the actual diff and re-executed verifiers)

---

## 1. Primary-Source Statement, Definitions, and Scope Check

Verified verbatim against the *STACS 2009* VoR PDF (pp. 51–62):
- **Model (§3, pp. 53–54):** Forward-only `mp2s`-automata with parameters $(\mathbb{D}_n, m, k_f, 0)$, total heads $k = 2k_f$, deterministic transition $\delta : Q \times (\mathbb{D}_n \cup \{\mathrm{end}\})^{2k_f} \to Q \times \{\mathrm{advance}, \mathrm{stay}\}^{2k_f}$, halting when all $2k_f$ heads have passed the stream (read `end`), accepting iff the current state is in $F$. Matches `PROOF.md` §1 verbatim.
- **Problem $\mathrm{Disj}_n$ (§4, p. 54):** Input streams $\vec{S}, \vec{T} \in \mathbb{D}_n^n$ over $\mathbb{D}_n = \{a_1, b_1, \dots, a_n, b_n\}$ ($|\mathbb{D}_n| = 2n$, duplicates allowed); accept iff $\{s_1, \dots, s_n\} \cap \{t_1, \dots, t_n\} = \emptyset$. Matches `PROOF.md` §1 verbatim.
- **Open question (§5, Final remarks, p. 59):**
  > *"Are $\sqrt{n}$ heads really necessary for solving the set disjointness problem when only a sub-exponential number of states are available?"*
- **Scope honesty:** Both `TARGET.md` and `PROOF.md` explicitly resolve the question negatively under the standard meanings $m = 2^{o(n)}$ and $m = 2^{n^{1-\varepsilon}}$ ($\varepsilon \in (0, 1/2)$) while clearly stating the open boundary $m = 2^{o(\sqrt{n})}$ (including $m = 2^{n^{1/3}}$ from Remark 4.4 and $m = \mathrm{poly}(n)$). No overclaiming.
- **Proposition 4.2 comparison (p. 55):** At $k_f = \lceil\sqrt{n}\rceil$, $s = 1$, $b = 0$, $m = (k_f - 1)q + 3 \le n + 2$. Notably, the 1-bit round-parity $p \in \{0, 1\}$ repairs the end-detection rollover ambiguity in Proposition 4.2's sketch while still meeting $m \le n + 2$.

---

## 2. Pass-1 Findings & Pass-2 Diff Verification

In Pass 1 (`#1645`), two blocking proof-text errors and two Section 4 polish items were identified in `PROOF.md`. Inspecting the actual `git diff` (`0ac75ab0..a5f14d12`) in Pass 2 confirms every item is completely resolved:

1. **Defect 1 (Claim 1 inductive invariant, `PROOF.md` ll. 117–125) — FIXED & VERIFIED:**
   - Updated to the exact true invariant before $(\mathrm{p1}, \mathrm{pos})$ ($i = \lfloor(\mathrm{pos} - 1)/q\rfloor + 1$): $1 \le j \le i$ parked at $(j - 1)q + 1$, and $i + 1 \le j \le k_f$ at $\mathrm{pos} \le (k_f - 1)q \le n - 1$, with explicit $q \nmid \mathrm{pos}$ ($i' = i$) and $q \mid \mathrm{pos}$ ($\mathrm{pos} = iq$, $i' = i + 1$, $h_{S, i+1}$ arriving at $\mathrm{pos} + 1 = (i' - 1)q + 1$) induction cases. Verified at every Phase 1 step across 18,799 runs.
2. **Defect 2 (Rejecting-run step count, `PROOF.md` ll. 165–166) — FIXED & VERIFIED:**
   - Replaced the flawed `max(n + 1 - u_0, max remaining S-distance)` expression (which omitted untouched $\vec{T}$-heads $h_{T, r+1}, \dots, h_{T, k_f}$) with the exact bound: because the rejecting transition itself executes `adv_all`, every head on both $\vec{S}$ and $\vec{T}$ is at position $\ge 2$ upon entering $q_{\mathrm{rej}}$, yielding $\le n - 1$ additional steps and total steps $\le (k_f - 1)q + r(s - 1) + (r - 1)(n + 1) + u_0 + (n - 1) \le (k_f - 1)q + k_f(n + s) + n - 2 < (k_f - 1)q + k_f(n + s) + n$.
3. **Section 4 Theorem 4.3 consistency (`PROOF.md` ll. 203–206) — FIXED & VERIFIED:**
   - Replaced the $s = 1$-invalid asymptotic $\Theta((n/k_f)\lg k_f)$ estimate with an exact 2-case proof valid for all $k_f \ge 2$: for $s = 1$ ($k_f^2 \ge n$), $v = k_f^2 + 1 > n \implies v(1 + \lg v) > n$; for $s \ge 2$, $s - 1 \ge s/2 \ge n/(2k_f^2) \implies b \ge n/(2k_f)$ and $b \le n/k_f \implies m \ge \binom{2n}{b} \ge (2n/b)^b \ge (2k_f)^{n/(2k_f)} \implies \lg m \ge n/k_f \implies k v \lg m \ge 2(k_f^2 + 1)n \ge 10n > n$.
4. **Section 4 open-gap endpoints (`PROOF.md` l. 209) — FIXED & VERIFIED:**
   - Clarified the open ranges as $\Theta(n^{2/9})$ to $o(\sqrt{n})$ for $m = 2^{n^{1/3}}$ and $\Theta((n/\lg n)^{1/4})$ to $o(\sqrt{n})$ for $m = \mathrm{poly}(n)$.

---

## 3. Full Proof Audit (`PROOF.md` §§1–4) — Sound

- **Theorem 1(1) (Parameter bounds):** $1 \le s \le q \le n$, $(k_f - 1)q \le n - 1$, and $0 \le b \le q - 1 = \lfloor(n-1)/k_f\rfloor$ all verified exact.
- **Automaton construction $\mathcal{A}_{n, k_f}$ & exact state count (Theorem 1(2),(3)):** Disjoint state space $Q_1 \sqcup Q_2 \sqcup \{q_{\mathrm{rej}}\}$ with exact cardinality $(k_f - 1)q + 1 + 2\sum_{t=0}^{s-1}\sum_{j=0}^{\min(k_f t, 2n)} \binom{2n}{j}$, total transition function $\delta$, valid size bound $|B \cup S_{\mathrm{vis}}| \le k_f(t + 1)$, and upper bound $m \le n + 2s\sum_{j=0}^b \binom{2n}{j}$ ($m \le n + 2$ at $k_f = \lceil\sqrt{n}\rceil$).
- **Claims 1, 2, 3 & termination:** Phase 1 positioning, round-entry configuration $C_r$, buffering sets $B_t$, scanning $B_{s-1} \cup S_{\mathrm{vis}} = S_r$, parity rollover (Branch 2A), final drain (Branch 2T), complete coverage $\bigcup_{r=1}^{k_f} S_r = \{s_1, \dots, s_n\}$, and both accepting and rejecting step counts verified sound.
- **Lemma 2 & Corollary 3:** Binomial-sum bound $\sum_{j=0}^b \binom{N}{j} \le (e N / b)^b$, strict monotonicity of $x \ln(e N / x)$ on $(0, N)$, $k_f = \omega(1) \implies m = 2^{o(n)}$, and $k_f = \lceil n^\alpha \rceil \in [2, \lceil\sqrt{n}\rceil]$ for all $n \ge 2$ and $\alpha \in (0, 1/2) \implies m = 2^{O(n^{1-\alpha}\lg n)}$ verified airtight.

---

## 4. Computational Verification (Pass 2 Re-Run)

### 4.1 Target Verifier (`verify.py`) and AST Audit
```text
$ .venv/bin/python -B -W error -u targets/schweikardt-stacs2009.1857-mp2s-subexp-heads/verify.py; echo "EXIT=$?"
PARAM_AND_THM43_BOUNDS_OK pairs=934
ASYMPTOTIC_CERTIFICATES_OK lg2_points=4 alpha_third=4 lg_lg_chain=4
EXPLICIT_AUTOMATA_OK materialized=14 configs=41 runs=7548
ALL_OK
EXIT=0
```
AST audit: `lines=481 floats=[] divs=[]` (zero floats, zero complex numbers, zero `/` or `//`).

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_schweikardt/independent_check.py`)
Re-implemented $\mathcal{A}_{n, k_f}$ from scratch using 1-indexed head positions and bitmask sets $B$, asserting the corrected Claim 1 invariant at every Phase 1 step, Claim 2 ($C_r, B_t, S_r$) at every Phase 2 step, Claim 3, `steps_in_rej <= n - 1`, exact state counts, Lemma 2 (60-digit `Decimal`), and Theorem 4.3 non-overlap:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_schweikardt/independent_check.py; echo "EXIT=$?"
[COUNTEREXAMPLE 1 CONFIRMED] Claim 1 buggy invariant fails at n=9, kf=3: pos=2, i=1, actual h_{S,i}=1 != pos=2
[COUNTEREXAMPLE 2 CONFIRMED] Line 164 rejecting-run formula misses untouched T-heads at n=9, kf=3, r=2, u0=9: actual_steps_in_rej=8 > max(n+1-u0, max_rem_S)=7
[OK] Exhaustive + structured + invariant-checked runs=18799 ALL PASS
[OK] Exact state count, Lemma 2, and Thm 4.3 consistency verified on 714 (n, kf) pairs
INDEPENDENT_SCHWEIKARDT_AUDIT_DONE
EXIT=0
```

---

## 5. Final Verdict

**`PASS`** — Primary-source statement matches *STACS 2009* §5 (p. 59) verbatim with honest scope disclosure; all Pass-1 proof-text defects are cleanly fixed and verified against the raw diff; and both `verify.py` (AST-clean, 7,548 runs) and the independent zero-shared-code verifier (18,799 full-invariant runs + 714 parameter pairs) pass with `EXIT=0`. Ready for Gate 3 novelty check.
