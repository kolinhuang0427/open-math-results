# Blind Adversarial Audit: `werner-math0512131-logconcavity-d7`

- **Auditor:** `audit-1` (Pro blind adversarial auditor)
- **Date (UTC):** `2026-12-20T18:23:31Z` (initial audit FAIL); **Re-audit PASS:** `2026-12-20T18:25:10Z`
- **Verdict:** **PASS** (after author revisions verified on re-audit; `TARGET.md` set to `status: audited`, handed off for Gate 3 final novelty check)
- **Blindness compliance:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/math_0512131v1/unimodality.tex` + live arXiv metadata + Werner's 2009 TU Berlin PhD thesis `doi:10.14279/depositonce-2183` downloaded directly from TU Berlin DepositOnce), `TARGET.md`, `PROOF.md`, and `verify.py`, plus an independent adversarial literature sweep (`werner-lit`, killed after completion). Did **not** read `targets/werner-math0512131-logconcavity-d7/notes/` or any author notes.

---

## Executive Summary

The **core mathematical disproof** of Werner's Conjecture (`arXiv:math/0512131v1`, `unimodality.tex` L346–348; also re-stated verbatim as Conjecture 6.2.8 in Werner's 2009 TU Berlin PhD thesis, p. 125) in both $d = 6$ and $d = 7$ is **mathematically sound**, **independently verified from the moment curve**, and **novel** across our synonym-shift literature audit.

On initial audit (`18:23:31Z`), two blocking issues were flagged and returned to `scout-2`:
1. **Resolved — False mathematical claim in `PROOF.md` (formerly L31 & L215):** The unproved/false remark claiming $C_d(m^2) \# C_d(m)^\Delta$ fails `(L)` at $k = 1$ for every $d \ge 6$ and large $m$ (which is false for all $d \ge 14$, where $f_1^2 - f_0 f_2 > 0$ asymptotically) has been **completely removed**. Additionally, Lemma 1 (`PROOF.md` L70) now clarifies `setting $G_i' := G_i$ for $i > d$`.
2. **Resolved — Metadata in `TARGET.md`:** `status: claimed` was fixed to `candidate` (now updated to `status: audited` upon PASS), and `doi:10.14279/depositonce-2183` (Werner's 2009 PhD thesis) was added to `identifiers:`.

Re-verified `PROOF.md` (211 lines), `TARGET.md` (75 lines), and re-ran `.venv/bin/python targets/werner-math0512131-logconcavity-d7/verify.py` (`ALL 4 SUITES PASSED`, exit 0) at `2026-12-20T18:25:10Z`. **Final audit verdict: PASS.**

---

## Initial Audit Findings (Now Resolved)

1. **False mathematical claim in `PROOF.md` (formerly L215 & L31) — RESOLVED:**
   - `PROOF.md` L215 asserts:
     > *(Remark: The same proof shows $C_d(m^2) \# C_d(m)^\Delta$ fails $\mathrm{(L)}$ at $k = 1$ for every $d \ge 6$ and sufficiently large $m$.)*
   - **This claim is FALSE for every $d \ge 14$.** For $d \ge 14$, $r := \lfloor d/2 \rfloor \ge 7$, so $f_0(C_d(m)^\Delta) = f_{d-1}(C_d(m)) = \Theta(m^r)$ dominates $f_2(C_d(m^2)) = \binom{m^2}{3} = \Theta(m^6) = o(m^r)$. Consequently, for all sufficiently large $m$, $f_0, f_1, f_2$ of $C_d(m^2) \# C_d(m)^\Delta$ are asymptotically controlled by $C_d(m)^\Delta$ alone:
     - For even $d = 2r \ge 14$: $f_0 \sim h_r$, $f_1 \sim r h_r$, $f_2 \sim \binom{r}{2} h_r \implies f_1^2 - f_0 f_2 \sim \frac{r(r+1)}{2} h_r^2 > 0$.
     - For odd $d = 2r+1 \ge 15$: $f_0 \sim 2 h_r$, $f_1 \sim (2r+1) h_r$, $f_2 \sim r^2 h_r \implies f_1^2 - f_0 f_2 \sim (2r^2 + 4r + 1) h_r^2 > 0$.
   - Direct exact integer verification confirms $f_1^2 - f_0 f_2 > 0$ at $d = 14, 15, 16$ for $m \in \{100, 1000, 10000, 100000\}$.
   - Likewise, `PROOF.md` L31 (*"The exact same construction works for every dimension $d \ge 6$ by taking $C_d(n) \# C_d(m)^\Delta$ with $n = m^2$ and sufficiently large $m$"*) is unproved for $d \ge 8$ and misleading given L215 (to make $C_d(n) \# C_d(m)^\Delta$ fail `(L)` at $k = 1$ for general $d \ge 6$, one needs $n \ll f_0(C_d(m)^\Delta) \ll n^2$, e.g. $n = m^{\lfloor d/2 \rfloor - 1}$, not $n = m^2$; with $n = m^2$, failure for $d \ge 14$ shifts to an intermediate index $k \approx \lfloor d/4 \rfloor$, which is neither proved nor stated).
   - **Required fix:** Remove the false $d \ge 6$ / $n = m^2$ remark in `PROOF.md` L31 and L215 (or, if kept, state and prove the valid scaling explicitly — better simply to delete L31 and L215 since $d \ge 8$ is already known to fail `(U)` and hence `(L)` by Eckhoff/Ziegler and is not part of Werner's $d \le 7$ conjecture).

2. **Blocking (metadata) — Invalid `status` in `TARGET.md` L3:**
   - `TARGET.md` L3 currently has `status: claimed`, which is not a valid `CHARTER.md` L121 status (`screening`, `screened`, `attacking`, `parked`, `candidate`, `audited`, `reported`, `resolved-elsewhere`, `rejected`).
   - **Required fix:** Set `status: candidate` when resubmitting for re-audit (and add `doi:10.14279/depositonce-2183` to `identifiers:` so watchers also track citations to Werner's 2009 PhD thesis where the conjecture is republished as Conjecture 6.2.8).

---

## Detailed Adversarial Verification

### 1. Primary-Source Statement & `CHARTER.md` L15 Compliance — **PASS**

- Live arXiv metadata (`tools/arxiv_fetch.py query --id-list math/0512131`) confirms `arXiv:math/0512131v1` (2005-12-06, 9 pages, no `journal_ref`, no `doi`) is the sole arXiv version.
- Verbatim check against `tools/.arxiv_cache/eprint/math_0512131v1/unimodality.tex`:
  - L65–72 definitions of `(C)`, `(L)`, `(U)`, `(B)` match `TARGET.md` L29–39 verbatim. Despite Werner's non-standard label *"logarithmic convexity"*, L69 unambiguously states $f_k^2 \ge f_{k-1} f_{k+1}$ for all $k \in \{1, \dots, d-2\}$, consistent with L73 `(C) => (L) => (U) => (B)`.
  - L346–348 unnumbered `Conjecture` (`\logconvexity\ holds for $d$-polytopes of dimension $d \leq 7$.`) matches `TARGET.md` L41–46 verbatim.
- **L15 compliance:** The conjecture is a single universal claim ($\forall d \le 7$, every convex $d$-polytope satisfies `(L)`). A single valid convex $d$-polytope with $d \le 7$ violating `(L)` completely disproves the exact conjecture. Settling both $d = 6$ and $d = 7$ as `FALSE` is a complete refutation (not a partial parametrized case). Leaving $d = 5$ open is transparently disclosed.

### 2. Proof Audit (`PROOF.md`) — **PASS on Core Theorem & Sections 1–4 ($d = 6, 7$); FAIL on Remark L31 & L215**

- **Lemma 1 (Connected sum $P \# Q$, L39–98):** Checked line by line.
  - Step 1 (vertex truncation of simple $Q$): separating hyperplane $H$ yields $(d-1)$-simplex facet $F_Q$ and $f_i(Q') = f_i(Q) + \binom{d}{i+1} - \delta_{i,0}$ for $0 \le i \le d-1$. Valid.
  - Step 2 (affine alignment + projective map $\psi(x', x_d) = (x'/(1+x_d/t), x_d/(1+x_d/t))$ + scaling $S_\varepsilon$):
    - Verified $c_j > 0$ (since $0 \in \operatorname{relint}(F_Q)$ lies on no facet $K_j \ne F_P$), admissibility $1 + x_d/t \ge 1 > 0$ on $\{x_d \ge 0\} \supseteq P$, and halfspace transformation $a_j^T x' + (b_j + c_j/t) x_d \le c_j$.
    - Independently checked a potential trap in the ($\supseteq$) inclusion (L82): no point $x$ with $x_d \ge t$ can satisfy $a_j^T x' + (b_j + c_j/t) x_d \le c_j$ for all $j$, because that would force $a_j^T x' + b_j x_d \le c_j(1 - x_d/t) \le 0$ for all $j$, making $\{\lambda x : \lambda \ge 0\} \subseteq P$ and contradicting boundedness of $P$. Thus $\{x_d \ge 0\} \cap \bigcap_j \{a_j^T x' + (\tilde{b}_j/\varepsilon) x_d \le c_j\} = P_\varepsilon$ holds exactly.
    - Verified facet classification (L84) and proper-face classification (L86–98): in L89, although $J$ may include facets $K_j^\varepsilon$ meeting $F_Q$ in a proper face smaller than a ridge, $J$ contains all ridge-incident facets $J_{\text{ridge}}$, so $E \subseteq \bigcap_{j \in J} (K_j^\varepsilon \cap F_Q) \subseteq \bigcap_{j \in J_{\text{ridge}}} (K_j^\varepsilon \cap F_Q) = E$ still holds identically.
    - Minor non-blocking notation polish: Step 1 names the untouched facets $G_{d+1}, \dots, G_s$ (L50) while Step 2 writes $G_i'$ for all $i = 1, \dots, s$ (L72); noting "$G_i' := G_i$ for $i > d$" would clean this up.
- **Lemma 2 ($3$-neighborliness of $C_d(n)$ for $d \ge 6$, L106–118):** Completely rigorous via $h(t) = \prod_{a \in A}(t - t_a)^2$ ($\deg h = 2k \le 6 \le d$, monic so $\ell \not\equiv 0$).
- **Lemma 3 (Facet & ridge counts of $C_6(m)$ and $C_7(m)$, L119–145):** Checked all 5 boundary-block cases for $d = 6$ (including edge case $m = 7$, where $1$-block and $m$-block are guaranteed disjoint because $m > 6$) and the parity/reversal bijection for $d = 7$ (including edge case $m = 8$). Pascal identities and facet–ridge double-counting verified.
  - Non-blocking note: for $C_6(10)$, $f_3(C_6(10)) = 185$ follows directly from Euler–Poincaré ($10 - 45 + 120 + 150 - 50 = 185$) without even appealing to `verify.py`. For $C_7(11)$, $f_4(C_7(11)) = 371$ relies on Gale enumeration in `verify.py` (which is exact and independently confirmed below, and also agrees with Werner's appendix formula `unimodality.tex` L417). Section 4's infinite families do not need $f_3(C_6(m))$ or $f_4(C_7(m))$ at all, using only positivity $f_2(Q) > 0$.
- **Section 3 (Counterexamples $P_6$ and $P_7$, L148–181):** Independently verified **directly from the moment curve polynomial signs** $\prod_{s \in S}(t - s)$ (without assuming Gale's evenness shortcut or Dehn–Sommerville formulas):
  - $f(C_6(10)) = (10, 45, 120, 185, 150, 50)$
  - $f(C_6(33)) = (33, 528, 5456, 13893, 13398, 4466)$
  - $f(P_6) = (82, 678, 5641, 14013, 13443, 4475)$, $f_1^2 - f_0 f_2 = 459{,}684 - 462{,}562 = -2{,}878 < 0$ (Euler sum $= 0$).
  - $f(C_7(11)) = (11, 55, 165, 315, 371, 245, 70)$
  - $f(C_7(34)) = (34, 561, 5984, 22625, 37470, 28420, 8120)$
  - $f(P_7) = (103, 806, 6355, 22940, 37635, 28475, 8130)$, $f_1^2 - f_0 f_2 = 649{,}636 - 654{,}565 = -4{,}929 < 0$ (Euler sum $= 2$).
- **Section 4 (Infinite families for $d = 6$ [$m \ge 19$] and $d = 7$ [$m \ge 25$], L184–213):** Every algebraic step verified (`3400*20 > 180*361`, `15*14*18*359 - 9*19^3*20 = 122400 > 0`, `7*19^3 = 48013 > 46875`, `(41/75)^2 = 1681/5625 < 1/2 < 25/49`, and exact thresholds $m = 10 \to +1{,}889{,}135$, $m = 11 \to -671{,}154$ for $d = 6$; $m = 11 \to +1{,}538{,}335$, $m = 12 \to -10{,}186{,}256$ for $d = 7$).
- **Remark (formerly L31 & L215) — RESOLVED (removed on revision).**

### 3. `verify.py` Audit — **PASS**

- Pure Python, zero imports, zero floating-point arithmetic, zero `/` or `**` operators (`//` only with explicit `% == 0` guard in `comb_int`).
- Executed `.venv/bin/python targets/werner-math0512131-logconcavity-d7/verify.py`: exit code `0`, printed `ALL 4 SUITES PASSED`.
- No tautological checks; minor benign unused local `s = set(subset)` at L27.

### 4. Adversarial Literature & Synonym-Shift Audit — **CLEAR (NO PRIOR DISPROOF FOUND)**

- Directly downloaded and extracted all 189 pages of **Axel Werner's 2009 TU Berlin PhD thesis** (*Linear constraints on face numbers of polytopes*, `doi:10.14279/depositonce-2183`, TU Berlin DepositOnce `handle/11303/2480`, advised by G. M. Ziegler):
  - Section 6.2 (pp. 119–125) incorporates `math/0512131`, cites **Jürgen Eckhoff (2006)** (*Normat* 54(4), pp. 146–159, `[22]`) throughout, and **explicitly restates the exact conjecture as Conjecture 6.2.8 (p. 125)**: *"Conjecture 6.2.8. `(L)` holds for all $d$-polytopes of dimension $d \le 7$."* This eliminates both Werner (2009) and Eckhoff (2006) as prior disproofs.
- Checked all 6 Semantic Scholar citers of Werner's 2009 PhD thesis (`arXiv:1711.01864`, `arXiv:1709.02021`, `arXiv:1610.01028`, `arXiv:1506.08148` fetched and `.tex`-scanned; Major *DAM* 2013; Brinkmann 2016) — none disproves Conjecture 6.2.8.
- Spawned Flash helper `werner-lit` (killed on completion) to run 18 synonym-shift arXiv queries (`log-concav*`, `logarithmic convexity`, `f-vector`, `connected sum`, `6-polytope`, `7-polytope`, etc.), inspect `.tex` sources of `math/0411400`, `1106.4597`, `1112.1713`, `1310.3881`, `1501.00430`, `1410.6601`, `2204.02568`, `2401.15361`, `1702.06281`, and search web / MathOverflow / MSE / Wikipedia: **0 prior disproofs and 0 contradicting proofs** found.
- **Disclosed residual coverage limits (non-arXiv full texts not directly readable):** M. W. Schmitt (2009 Diplomarbeit, TU Berlin), Schmitt–Ziegler (2013 *Ten Problems in Geometry*), Pineda-Villavicencio (2024 *Polytopes and Graphs*), Billera–Björner (*Handbook of DCG*). None showed any indication of a $d = 6, 7$ log-concavity disproof in indexed snippets or citing arXiv papers.

---

## Re-Audit Sign-Off (`2026-12-20T18:25:10Z`)

All blocking items from the initial audit have been resolved and re-verified (`PROOF.md`, `TARGET.md`, and `verify.py` exit `0` / `ALL 4 SUITES PASSED`). `TARGET.md` status set to `audited`. Result label: **counterexample, verified by exact computation** (plus self-contained written proof, internally audited). Handed off to a fresh watcher (distinct from `scout-2` and Gate 2 watcher `watch-2`) for Gate 3 final novelty check.
