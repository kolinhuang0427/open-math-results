# Blind Adversarial Audit Report: `bertossi-cs0503032-lsfix-cqa-delta2p`

- **Auditor:** `n2-audit-9` (temporary Neon blind auditor; `notes/` not consulted prior to verdict)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(R2 delta audit on `2026-12-29`, upgraded from R1 `FAIL` after `n2-audit-10`'s surgical repair `#1669`; **0 blocking defects remaining**; core math + R2 diff verified, `verify.py` byte-identical and exit `0`, `notes/` untouched & unread).*
- **Label:** `"written proof, internally audited"` (with finite-sample exact-arithmetic sanity checks; not Lean-formalized, not peer review)

## SHA-256 Hashes

- `targets/bertossi-cs0503032-lsfix-cqa-delta2p/TARGET.md`: `34da89f806f226a5f55a5c3d698a3eff84b59d2292ac0a8a81005e8ee0ece3ea`
- `targets/bertossi-cs0503032-lsfix-cqa-delta2p/PROOF.md`: `3a195f9f23e6653301a1398560a736f1dda7949fcfb7b951627cac085184e350` (matches `TARGET.md` L29)
- `targets/bertossi-cs0503032-lsfix-cqa-delta2p/verify.py`: `6f997962aab9e28cbae406963488c7df19c045070655bce076648fbc15aec834` (matches `TARGET.md` L30)
- Downloaded `arXiv:cs/0503032v3` PDF (`cs0503032.pdf`, 28 Oct 2005, 35 pp.; LaTeX source `LNCSextCORR.tex` also inspected): `8bb7dfb89ab2689f07d2258d345b85f6c4f766eb8c19a50239166411cb4cd6c2`
- Downloaded *Information Systems* **33**(4–5) (June 2008, pp. 407–434) author-hosted VoR PDF (`https://people.scs.carleton.ca/~bertossi/papers/finalIS08.pdf`, 28 pp.): `41b123c0d60e4448d1e9f1689654019e0523dc9ab587cc81ab1a3a0ade6fd176`
- Independent clean-room script (`clean_check_bertossi.py`, in auditor scratch dir): `235d0ad11b880efd4fc1206680bbc9d826d6c26e45c75821a5dada003ff875aa`

---

## 1. Primary-Source Statement Fidelity & Journal VoR Check

- **`arXiv:cs/0503032v3` (28 Oct 2005, p. 9; `LNCSextCORR.tex` L677–683):**
  - Verbatim quote of Theorem 4(a)–(b) in `PROOF.md` L5 matches word-for-word (only $\Pi_2^P, \Delta_2^P$ capitalized in source). Proof of Theorem 4(b) is on pp. 22–23 (`LNCSextCORR.tex` L1651–1730).
  - Theorem 5 (p. 9, `LNCSextCORR.tex` L690–693), Definitions of linear denial and extended linear denial (`LNCSextCORR.tex` L300–306), aggregate comparison queries (L337–369), Definitions 1–2 (square distance & LS-fix, L388–414), Proposition 1 (L546–549), Definitions 3–4 (problems & skeptical/brave/majority CQA semantics, L570–616), and Examples 5–6 (L440–543) all verified verbatim.
  - Crossref confirms `doi:10.1007/11601524_17` (*DBPL 2005*, pp. 262–278) and `doi:10.1016/j.is.2008.01.005` (*Inf. Syst.* **33**(4–5), June 2008, pp. 407–434).
- ***Information Systems* 33(4–5) (2008) VoR (`finalIS08.pdf`) — confirms gap remained explicitly open!**
  - Theorem 3(b) (p. 416) retains the exact same $\Pi_2^P$ upper / $\Delta_2^P$-hard lower bound (renaming *LS-fix* to *LS-repair*), and **p. 417** explicitly states:
    > *"It is still open to close the gap between the lower and upper data complexity bounds for CQA."*
  - *Inf. Syst.* 2008 also partially revised the four `cs/0503032v3` proof bugs: it fixed (ii) squared weights $2^{2(n-i)} = 4^{n-i}$ and the true/false swap (p. 417) and fixed (iv) $T \in \{0, 1\}$ bounds and `u_3 != x_3` (p. 417); it changed (i) to $a = |\mathcal{A}|$ (Lemma 1, p. 412 — **still buggy**, missing the factor $n$, e.g., 3 tuples $(k_i, 0)$ with pairwise distinct $Y \ge 1$ require $Y \in \{1, 2, 3\}$ with $3 > 0 + 1$); and it left (iii) UNSAT vacuousness **unfixed** (p. 417).
- **Brief follow-up check (not a full Gate 3 sweep):** `arXiv:1605.07159` (Lopatenko & Bertossi, extended ICDT 2007, May 2016, `icdt07CorrMay16.tex` L1511–1515) still cites $\Pi_2^P$ for numerical LS-repairs; Bertossi's PODS 2019 survey (`bertossiGems.pdf`) reports no $\Delta_2^p$-completeness for LS-repairs.

---

## 2. Blocking Defects

### B1 — Overstated $L_p$ Distance Quantifier in Theorem A (`PROOF.md` L12, L46–48; `TARGET.md` L15)
- **Claim:** `PROOF.md` L12 and `TARGET.md` L15 state Theorem A holds under *"any $L_p$ distance ($p \ge 1$) with arbitrary positive rational weights $\alpha_A > 0$"*; `PROOF.md` L46–48 claims multiplying by $q_\alpha$ *"makes every distance an integer in $[0, \Delta_{\max}]$"* with $\Delta_{\max} = \sum \dots \tilde{\alpha}_A (2 M_0)^p$ of $O(|D|)$ bits.
- **Why it fails:**
  1. For non-integer real $p \ge 1$ (e.g., $p = 3/2$), $|y - v|^p$ is generally irrational (e.g., $2^{3/2} = 2\sqrt{2} \notin \mathbb{Z}$), so $\Delta_{\tilde{\alpha}}$ is **not** an integer in $[0, \Delta_{\max}]$, invalidating the integer binary search (and comparing sums of fractional powers touches the Sum-of-Square-Roots problem, not known to be in $\mathrm{NP}$).
  2. If $p$ is not fixed (e.g., given in binary), $(2 M_0)^p$ has $O(p |D|)$ bits, not $O(|D|)$ bits. Also, the standard $L_p$ norm $(\sum \alpha_A |d|^p)^{1/p}$ is converted to the weighted $p$-th-power sum $\sum \alpha_A |d|^p$ (valid because $t \mapsto t^p$ is strictly increasing on $[0, \infty)$, preserving minimizers).
  *(Note: Lemma 1 itself holds for every real $p \ge 1$, indeed $p > 0$.)*
- **Required fix:** Restrict Theorem A (`PROOF.md` L12, L46–48; `TARGET.md` L15) to **any fixed integer $p \in \mathbb{Z}_{\ge 1}$** (minimizing $\sum \alpha_A |x - y|^p$, equivalently $(\sum \alpha_A |x - y|^p)^{1/p}$). Also briefly note that Proposition 1 extends to any fixed integer $p \ge 1$ and $\alpha_A > 0$ since $\{D'' : \Delta_{\tilde{\alpha}}(D, D'') \le \Delta_{\max}\}$ is finite.

### B2 — `PROOF.md` §4 Misstates What `verify.py` Actually Checks (`PROOF.md` L117)
- **Claim (`PROOF.md` L117):** `verify.py` checks Theorem A *"against brute-force enumeration of all fixes in $[-M_0, M_0]$ on Example 5 (`cs/0503032v3` p. 6, $\Delta = 10$), infeasible Example 6 (`IC_1`), negative extended denial with $x \neq y$ & $x < y$, and unequal weights $\alpha_A = (3, 1)$."*
- **Three factual mismatches against `verify.py` (L355–429):**
  1. **Not `[-M_0, M_0]`:** `verify.py` uses narrow hand-picked boxes: `r5 = [(15,18), (50,52), (16,18), (50,51), (25,27), (25,26)]` (432 points, omitting consistent tuples $t_3, t_6$; $M_0 = 59$ on the 6 cells / $909$ full), `r6 = [(0,4)]^3` (vs. $M_0 = 9$), and `rx = [(-4,3)]^3` (vs. $M_0 = 6$).
  2. **`x < y` vs. `x < z`:** `verify.py` L415–419 enforces `x != y`, `x < z`, and `y >= -1` (not `x < y`).
  3. **`(3, 1)` vs. `(3, 1, 2)`:** `verify.py` L410 uses `wx = (3, 1, 2)` (three weights, not two).
- **Required fix:** Update `PROOF.md` L117 to accurately report the exact boxes, constraints (`x != y`, `x < z`, `y >= -1`), weights `(3, 1, 2)`, and omitted consistent tuples $t_3, t_6$ — and/or expand `verify.py` to test full `[-M_0, M_0]^L` on `ex6` (`[-9,9]^3`) and `ext` (`[-6,6]^3`), which take $< 1$ s.

---

## 3. Independent Mathematical Audit (Core Proof)

- **Lemma 1 (Exact Box Bound, L29–44) — Valid.** Setting $L = n |\mathcal{F}|$ upper-bounds the number of fixable cells, so $r \le L$; $v_r > M_0 = m_0 + L + 1$ gives $v_r - v_0 \ge L + 2 > r$ (in fact $m_0 + L$ already suffices), yielding $j \in \{1, \ldots, r\}$ with $v_j - v_{j-1} \ge 2$. Every integer in $D$ (fixable and rigid) and every integer constant in $\mathrm{IC}$ lies in $[-m_0, m_0] \subseteq (-\infty, v_{j-1}]$, so shifting all fixable values $\ge v_j$ down by $1$ leaves rigid attributes unchanged, preserves all comparisons $=, \neq, <, \le, >, \ge$ (and keeps shifted integers disjoint from any non-integer rigid values), and strictly decreases $\sum \alpha_A |y - v_{\mathrm{orig}}|^p$ since $v_{\mathrm{orig}} \le m_0 < y - 1 < y$, $v_r \ge v_j$ is shifted, and $\alpha_A > 0$. The negative case $< -M_0$ is completely symmetric.
- **Theorem A ($\Delta_2^p$ Upper Bound, L46–62) — Valid once restricted to fixed integer $p \in \mathbb{Z}_{\ge 1}$ (see B1).** Clearing denominators via $q_\alpha$ makes $\Delta_{\tilde{\alpha}}$ an integer in $[0, \Delta_{\max}]$ with $O(|D|)$ bits (for fixed $\mathcal{R}, \mathcal{F}, \bar{\alpha}, p \in \mathbb{Z}_{\ge 1}$). By Lemma 1 and Proposition 1, $\mathrm{Fix}(D, \mathrm{IC}) \neq \emptyset$ iff $\mathcal{O}_{\mathrm{feas}}(D, \Delta_{\max})$ accepts, and the minimum over $[-M_0, M_0]$ equals the global minimum over $\mathbb{Z}$. Binary search takes $\lceil \log_2(\Delta_{\max} + 1) \rceil = O(|D|)$ adaptive queries to find exact $\mathrm{OPT}$, followed by one query to $\mathcal{O}_{\mathrm{bad}}(D, \mathrm{OPT})$ (negated, for skeptical) or $\mathcal{O}_{\mathrm{good}}(D, \mathrm{OPT})$ (for brave). All three oracle languages lie in $\mathrm{NP}$, hence reduce to a single $\mathrm{NP}$ oracle. Empty $D$ / $L = 0$ and open queries $(D, \bar{t})$ are handled cleanly.
- **Theorem B ($\Delta_2^p$-Completeness, L68–109) — Valid.** The 19 constraints ($6 + 2 + 2 + 8 + 1$) are pure linear denials in the sense of `cs/0503032v3` L300–305 (joins only on rigid `id`/`v_r`; constants representable via `x = c`). Denials (1)–(2) force $s \in \{0, 1\}$ and $(\mathrm{tr}_i, \mathrm{fa}_i) \in \{(1, 0), (0, 1)\}$; denial (3) forces $w_i \le 0$ when $\mathrm{fa}_i = 1$ (optimal $w_i = 0$, cost $4^{n-i}$) and $w_s \le 0$ when $s = 1$ (optimal $w_s = 0$, `Aux` cost $1 + 4^n$). For $s = 0$, the 8 denials in (4) forbid falsified clauses (handling repeated and complementary literals accurately since `id` is primary key, as well as $m = 0$). For $s = 1$, denial (5) forces all $\mathrm{tr}_i = 0$, producing a unique minimum-cost fallback fix $D_{\mathrm{fb}}$ of cost $1 + 4^n + n + \sum_{i=1}^n 4^{n-i}$, strictly larger than any $s = 0$ fix cost $\le n + \sum_{i=1}^n 4^{n-i}$. Among $s = 0$ fixes, $4^{n-k} - \sum_{i=k+1}^n 4^{n-i} = (2 \cdot 4^{n-k} + 1)/3 > 0$, so $D_{\alpha^*}$ is the unique LS-fix when $\psi$ is SAT. Thus the LS-fix is always unique (so skeptical, brave, and majority coincide), and both $Q_{\mathrm{atom}} = \mathrm{Var}(\mathrm{last}, 1, 0, 1)$ and $Q_{\mathrm{sum}}$ evaluate to `yes` iff $\psi \in \mathrm{LEXMAX\text{-}3SAT}$. Reduction is polynomial-time (binary size of $2^{n-i}$ is $O(n)$).

---

## 4. Minor Non-Blocking Nits

1. **Journal VoR provenance (`TARGET.md` L7/L17, `PROOF.md` L3/L17):** Worth citing *Inf. Syst.* **33**(4–5) (June 2008, pp. 407–434), Thm. 3(b) p. 416 and the explicit open-problem sentence on p. 417 (**18.5 yr**; vs. **21.1/21.2 yr** from `cs/0503032v3`, 28 Oct 2005), and noting `finalIS08.pdf` already fixed (ii) and (iv), changed (i) to $a = |\mathcal{A}|$ (still missing $n$), and left (iii) UNSAT vacuousness unfixed. Also note *Inf. Syst.* 2008's title begins with *"The complexity..."*.
2. **`PROOF.md` L18:** `n_1 + n + 1` in Theorem 3(a) is on p. 20 of `cs/0503032.pdf` (`n + 1` repeated p. 21), so cite `pp. 20–21`; also `n_1` omitted rigid integer attributes in $D$.
3. **`PROOF.md` L21:** In `cs/0503032v3` p. 22 (`LNCSextCORR.tex` L1681–1683), `Var(_, v_1, x'_1)` also has arity 3 instead of 4; and values $\ge 2$ evade the paper's 8 non-extended `tr = 1 - b` denials (not `x_1 != x'_1`, which they satisfy/trigger).
4. **`PROOF.md` L10, L25, L47, L48, L52, L64:** State standard safety/range-restriction of denials (every variable appears in a database atom) and typed comparisons (`<, \le, >, \ge` on $\mathbb{Z}$). At L25, Def. 2 assumes $D \models \mathcal{K}$ as precondition (the algorithm checks $D \models \mathcal{K}$ first in polytime). At L47, $A$ ranges over fixable attributes of $R$ ($A \in \mathcal{F} \cap \mathrm{att}(R)$); summing over all $A \in \mathcal{F}$ is a harmless overbound. At L48, $m_0 \le 2^{|D|} + c_{\mathrm{IC}}$. At L64, note `avg` on an empty group ($c = 0$) is handled explicitly in $O(1)$ before cross-multiplication.
5. **`PROOF.md` L15:** $\mathrm{IC}_0$ strengthens Theorem 5's statement (linear denials), though `cs/0503032v3` p. 23 notes Theorem 5 also holds for *local* denials (Def. 5), whereas $\mathrm{IC}_0$ is non-local (`tr < 0` and `tr > 1` violate Def. 5(c)).
6. **`PROOF.md` L111 & L20:** L111 writes *"replacing $2^{n-i}$ by $2^{n-i}$"* (should be *"keeping $w_i = 2^{n-i}$"*). L20 says `Aux` fallback flag *"with cost $1 + 4^n$"* — clarify that is the `Aux`-only cost (total fix cost is $1 + 4^n + n + \sum_{i=1}^n 4^{n-i}$, as at L101).
7. **`verify.py` hygiene & stale comments:** Unused `import sys` (L2); L78 says `<= 10^18` (actually handles arbitrary ints); L461 comment (*"ALL legal..."*) and L499 comment (*"also verify suboptimal choice strictly worse"*) overstate `solve_ic0_lsfix` (which hardcodes `tr, fa in {(0,1),(1,0)}` and optimal `w_i`, and skips checking `fa == 0` in `q_atom`); L560 says `20 cases` (actual 57), L599 says `32 cases` (actual 30).

---

## 5. Computational Verification

### 5.1 Target Verifier (`verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/bertossi-cs0503032-lsfix-cqa-delta2p/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_AUDIT_OK nodes=5387
  LEMMA1_GAP_SHIFT_OK cases=12 total_shifts=144
  THEOREM_A_DELTA2P_ALGO_OK ex5_fixes=2 ex5_opt=10 ex6_unsat=ok ext_weighted=ok
  THEOREM_B_IC0_OK checked=91 n3_sat1=21 n3_sat0=8 n3_unsat=1 geom_n=1..20
  ALL_CHECKS_PASSED
  ```

### 5.2 Independent Clean-Room Checks
- **Command:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/44a705d0-93c0-4a11-bdff-27f7779c0849/scratch/bertossi/clean_check_bertossi.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  CLEAN_LEMMA1_OK runs=200 steps=19364
  CLEAN_THMA_OK ex6_pts=6859 ext_pts=2197 rigid_pts=121
  CLEAN_THMB_OK n1_ok=512 n3_ok=512
  ```
- **Scope:** 200 randomized Lemma 1 runs (19,364 shifts) with exact `Fraction` weights, $p \in \{1, 2, 3, 4\}$, rigid integer attributes, and negative values (plus counterexamples to `cs/0503032v3`'s $+n+1$ and `finalIS08.pdf`'s $|\mathcal{A}|$ bounds); **true full $[-M_0, M_0]^L$** brute-force vs. binary search on Example 6 ($19^3 = 6{,}859$ points), extended weighted denial ($13^3 = 2{,}197$ points, $p \in \{1,2,3\}$), and rigid+aggregate queries ($11^2 = 121$ points); and a **literal 19-denial relational evaluator** on all 256 $n=1$ clause subsets over full `{-1,0,1,2}` cell ranges (including out-of-range/non-Boolean tuples and suboptimal weights) and all 256 $n=3$ distinct-variable 3CNF subsets (all 3-variable Boolean functions, with suboptimal weights `w_i, w_s`), for both $L_1$ and $L_2$.

---

## 6. Scope & Non-Claims

- **Internal blind audit only / not formally verified:** Not external peer review and not a Lean proof; `notes/` was not consulted, and `TARGET.md`/`PROOF.md`/`verify.py` were not modified.
- **Not a full Gate 3 novelty sweep:** Checked `cs/0503032v3`, `finalIS08.pdf` (*Inf. Syst.* 2008 VoR), `icdt07.pdf`, `arXiv:1605.07159`, and `bertossiGems.pdf` (PODS 2019), plus targeted web searches. Did not inspect all 60 citing papers of *Inf. Syst.* 2008 or Bertossi's 2011 monograph (`2book10.pdf`) in full; Gate 3 remains separate.
- **Unclaimed extensions:** Does not prove $\Delta_2^p$-membership for non-integer $L_p$ distances, $L_\infty$, binary-encoded $p$, real-valued fixable attributes ($\mathbb{R}$), aggregation constraints (undecidable by Thm. 1 of `cs/0503032v3`), arithmetic constraints like $x + y \le c$, combined complexity, or majority semantics upper bound ($\mathrm{Majority}$ is only shown $\Delta_2^p$-hard). Does not claim $\Delta_2^p$-hardness for *local* denials (Def. 5).

---

## 7. R2 Delta Audit (`2026-12-29`, `n2-audit-9`) — **PASS**

Inspected the complete `git diff` of `n2-audit-10`'s repair (`#1669`) on `TARGET.md` and `PROOF.md` (`verify.py` and `notes/` untouched; auditor did not modify `TARGET.md`/`PROOF.md`/`verify.py`):

- **B1 (closed):** `PROOF.md` L12, L46–48 and `TARGET.md` L15 now restrict Theorem A to **any fixed integer $p \in \mathbb{Z}_{\ge 1}$** with fixed positive rational weights $\alpha_A > 0$, explaining equivalence of $\sum \alpha_A |v' - v|^p$ and $(\sum \alpha_A |v' - v|^p)^{1/p}$, integrality in $[0, \Delta_{\max}]$, and extension of Proposition 1. (Lemma 1 retains $p \ge 1$.)
- **B2 (closed):** `PROOF.md` L117 now matches `verify.py` L355–429 verbatim: narrow hand-picked boxes (not full $[-M_0, M_0]^L$), Example 5 (`432` pts, omitting consistent $t_3, t_6$), Example 6 (`[0, 4]^3`, `125` pts), and extended denial `x != y`, `x < z`, `y >= -1` with weights $\alpha_A = (3, 1, 2)$ on `[-4, 3]^3` (`512` pts).
- **Nits 1–6 & Non-Claims (closed):** *Inf. Syst.* **33**(4–5) (June 2008, pp. 407–434) full title, Thm. 3(b) p. 416, p. 417 explicit open-gap quote (**18.5 yr**), and partial bug-repair status added; `pp. 20–21` + rigid integer note; arity-3 `Var(_, v_1, x'_1)` + 8 non-extended denials nuance; safety/range-restriction, typed $\mathbb{Z}$ comparisons, $D \models \mathcal{K}$ check, $A \in \mathcal{F} \cap \mathrm{att}(R)$, $m_0 \le 2^{|D|} + c_{\mathrm{IC}}$, `avg` empty-group $c = 0$; non-locality of $\mathrm{IC}_0$ under Def. 5; `Aux`-only cost $1 + 4^n$; `keeping w_i = 2^{n-i}`; explicit Non-Claims sections added to both `PROOF.md` and `TARGET.md`.
- **Harmless remaining nits:** Nit 7 (`verify.py` stale comments / unused `import sys`, kept to leave `verify.py` byte-identical); at `PROOF.md` L48, citing finiteness of $\{D'' : \Delta_{\tilde{\alpha}}(D, D'') \le \rho\}$ for the distance $\rho$ of an arbitrary initial fix (not just $\le \Delta_{\max}$) is strictly cleaner before invoking Lemma 1 to confine all minimizers to $[-M_0, M_0]$ (true either way since repeated gap-shifting preserves validity and decreases distance).
- **Updated SHA-256 hashes (R2, verified against `TARGET.md` L29–30):**
  - `TARGET.md` (`42` lines): `036d937a1d6e1f179108fd4f6091988e6b5cd769adc588f4ffcdf346b67bf4eb`
  - `PROOF.md` (`123` lines): `62573b06ff82845c264029cbeb33857437f78b2400dc8fd1eb7e9f4ef104bb20`
  - `verify.py` (`679` lines, unchanged): `6f997962aab9e28cbae406963488c7df19c045070655bce076648fbc15aec834`
- **Re-executed verifier:** `.venv/bin/python -B -W error -u targets/bertossi-cs0503032-lsfix-cqa-delta2p/verify.py` -> exit `0`:
  ```text
  AST_AUDIT_OK nodes=5387
  LEMMA1_GAP_SHIFT_OK cases=12 total_shifts=144
  THEOREM_A_DELTA2P_ALGO_OK ex5_fixes=2 ex5_opt=10 ex6_unsat=ok ext_weighted=ok
  THEOREM_B_IC0_OK checked=91 n3_sat1=21 n3_sat0=8 n3_unsat=1 geom_n=1..20
  ALL_CHECKS_PASSED
  ```
