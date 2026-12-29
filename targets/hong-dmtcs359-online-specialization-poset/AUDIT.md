# Blind Adversarial Audit Report: `hong-dmtcs359-online-specialization-poset`

- **Auditor:** `n2-audit-2` (temporary blind auditor, `gemini-4-neon-2-high`; `notes/` not consulted in R1 or R2)
- **Date:** 2026-12-29 UTC
- **Verdict:** **PASS (R2 — all 3 R1 blocking defects B1–B3 and all 11 minor nits M1–M11 cleanly closed; 0 remaining blocking defects)**
- **Label:** `"written proof, internally audited"` (with exact rational computational checks; not mechanized in a proof assistant and not external peer review)

## Audited Artifacts & SHA-256 Hashes

### R2 (Verified Current — PASS)
- `targets/hong-dmtcs359-online-specialization-poset/TARGET.md` (`72` lines): `84bc403d0152661d50e0fdba5d75dc546b65c1310591e1ffa9f0b7e9aab8693b`
- `targets/hong-dmtcs359-online-specialization-poset/PROOF.md` (`359` lines): `30cdb3c921b6732d8419fd17b45cef0b8aee80f5d8f78e19eb0983aba716a7ac`
- `targets/hong-dmtcs359-online-specialization-poset/verify.py` (`881` lines): `05a8d4aa5463dfc4ff50f943f314dbbeb249759cfefc70001bcecaa923e64e10`

### R1 (Superseded — FAIL)
- `TARGET.md`: `fbfc8034693258b237b8c2bbb1a6d32b736dcd70431e87ee8b3a39e0eab6e97c`
- `PROOF.md`: `27549285d93f8df11707ef996591caf3d785a26c34be5896348c54473509e870`
- `verify.py`: `7e992231b9a5a8f0abfe00493739797b098c55b8488032813136cfae908486fa`

### Primary Source VoR PDF
- Fetched from `https://dmtcs.episciences.org/articles/359/download` (24 pages, inspected visually as rendered page images):
  - `dmtcs359.pdf`: `b0902da1678eac8a2ad03049834d99d36b9ed626fc8cdb9b359355a1207b15f5` (matches `TARGET.md` L9)

---

## 1. Primary-Source Statement & Definition Fidelity

Checked against rendered pages 1–11 and 21–24 of Edwin S. Hong, *"The Online Specialization Problem"*, *DMTCS* Vol. **8** (2006), pp. 97–120 (received Sep 2004, revised Apr 2005, accepted Mar 2006; **20.8 yr** to Dec 2026; p. 120 blank except header):

- **Verbatim open direction (Section 6, printed p. 118 / PDF p. 22):**
  > *"There are many ways to improve our current model. The most obvious one is to eliminate the restriction on the partial ordering."*
  - Exact verbatim match in `TARGET.md` L24.
- **Model (Section 2.1, pp. 101–102 / PDF pp. 5–6):** Finite $\mathcal{F} = \{f_1, \dots, f_n\}$, $c : \mathcal{F} \to [0, +\infty)$, $p : \mathcal{F} \to (0, +\infty)$, partial order $\prec$, online sequence $\sigma = (I_1, \dots, I_t)$ with $\mathrm{lev}(I) = f_i$ servable by any created $f_j \preceq f_i$; $\mathrm{OPT}^{\mathcal{P}}(\sigma)$ opens an optimal subset upfront; competitive ratio $\sup_{\mathcal{P} \in \mathcal{P}(n), \sigma \in \Sigma_{\mathcal{P}}} \mathrm{TOT}_{\mathcal{A}}^{\mathcal{P}}(\sigma)/\mathrm{OPT}^{\mathcal{P}}(\sigma) \le \rho(n)$. Matches `PROOF.md` §1 verbatim.
- **Hong's bounds (Section 2.2, p. 102; Theorem 5.5, p. 118):** Theorem 2.1 gives $(1 + 13\log_2 n)$ and Theorem 2.2 gives $(\log_2 n)/4$ (base-2 log confirmed on p. 118). Hong's Lemma 3.5 eq. (4) (p. 104) and Lemma 3.7 eq. (10) (p. 105) were inspected directly and confirm the gaps motivating `ESA_4` in `PROOF.md` §4.1.
- **External citations verified:**
  - Alon, Awerbuch, Azar, Buchbinder, & Naor, *SIAM J. Comput.* **39**(2):361–370, 2009 (`doi:10.1137/060661946`, verified via Crossref).
  - Alon et al., *ACM Trans. Algorithms* **2**(4):640–660, 2006; Bienkowski, Feldkord, & Schmidt, *STACS 2021*, `arXiv:2007.07025v2` (PDF pp. 1–5, 16–17 inspected directly); Korman, *"On the Use of Randomization in the Online Set Cover Problem"*, M.Sc. thesis, Weizmann Institute of Science, 2004 (verified against `arXiv:2007.07025v2` ref. `[21]`, p. 17).

---

## 2. Independent Mathematical Audit & R1 → R2 Closure

### 2.1 Core Mathematical Proofs — **ALL SOUND**
- **Theorem 1 (`GPOSA`, §2):** Lemma 1.1 (telescoping identity, $1 \le M \le n^2$, $\beta = \ln(4M) \le 2\ln(2n)$), Lemma 1.2 ($\Phi < 1$ invariant across initialization, flush via $e^{w/2} - 1 \le w$ on $[0, 1]$, and continuous ODE step 6 via strictly increasing $h_g(s)$ and $d\Phi/ds = 2\beta\sum_{g \in S} x'_g(s) h_g(s) \le 0$), Lemma 1.3 ($Y_k \le \frac{1}{2}B_k$, $\sum_{g \in X_k} c(g) < (4\beta + 2\ln 2)B_k$), Lemma 1.4 ($\mathrm{OPT}(\sigma) \ge B_k/(2\ln(n+1))$ per completed phase), termination, and final bound $1 + 4\ln(n+1) + 8\ln(n+1)(8\ln(2n) + 2\ln 2) \le 64\ln^2(2n) + 20\ln(2n) + 1$ ($n \ge 2$) all verified airtight.
- **Theorem 2 (Lower bound, §3):** Strictly monotone height-3 poset of size $n = 1 + m + r$ ($c(f_0)=0 < 1 < n^2$, $p(f_0)=1 > \frac{1}{10n} > \frac{1}{20n} > 0$), $\mathrm{OPT}^P(\sigma) \le \frac{6}{5}\mathrm{OPT}_{\mathrm{OSC}}$ ($\mathrm{OPT}_{\mathrm{OSC}} \ge 1$) and $< 2n$, and deterministic reduction yielding $\Omega(\log^2 n / \log\log n)$ via AAABN (2009) all verified airtight.
- **Theorem 3 (`ESA_4` + `TMLSA`, §4):** Lemma 3.1(1)–(4), centroid decomposition, `TMLSA` feasibility and per-input quit bound $\le 1 + \lfloor\log_2(n-1)\rfloor$, Lemmas 3.2 and 3.3, processing cost bound $(1 + \lfloor\log_2 n\rfloor)\mathrm{OPT}(\sigma)$, and creation cost bound $(14 + 12\lfloor\log_2 n\rfloor)\mathrm{OPT}(\sigma)$ yielding $\mathrm{TOT}_{\mathrm{TMLSA}}(\sigma) \le (15 + 13\lfloor\log_2 n\rfloor)\mathrm{OPT}(\sigma) \le (16 + 14\log_2 n)\mathrm{OPT}(\sigma)$ all verified airtight.

### 2.2 R1 Blocking Defects — **ALL CLOSED (full `git diff` inspected)**
- **B1 CLOSED** (`PROOF.md` §4.3 + `verify.py` `dp`/`recon`/`V_of` & regressions):
  - `PROOF.md` drops the false $f_1 \in X^*$ claim and bogus parenthetical, explicitly notes $f_1$ need not lie in $X^*$, and defines $V(v) \subseteq \mathcal{T}$ on nodes having an ancestor in $X^*$ (nodes without one lie in no $V(v)$ and receive no inputs of $\sigma$).
  - `verify.py` fixes `dp(u, None)` and `recon(u, None)` to allow skipping `u` when `cnt_u[u] == 0`, sets `V_of[u] = None` when uncovered, asserts coverage of every requested node and `xstar_cost == opt`, adds two $n = 2$ root-skipped regression chains (`p0 = 100, 2`, asserting `opt == 11`), and cross-checks `dp` against brute-force $2^n$ `OPT` for all random trees with `n <= 10`.
- **B2 CLOSED** (`PROOF.md` §3 + `verify.py` `check_theorem2`):
  - `PROOF.md` drops `(and has not created any element of U)` and specifies picking the first $S_0 \in \mathcal{S}$ with $u \in S_0$ under a fixed ordering of $\mathcal{S}$, making $A_{\mathrm{OSC}}$ a valid deterministic online set cover algorithm on all inputs.
  - `verify.py` drops `mode != "buy_u" and` and asserts coverage of every arrival upon arrival and at end of run.
- **B3 CLOSED** (`PROOF.md` §2.2 remark + `verify.py` `check_theorem1`):
  - `PROOF.md` clarifies Theorem 1 is proved in the exact real-arithmetic online model without a formal bit-complexity analysis, and explicitly notes that lowering the flush threshold to $\frac{1}{4}w_g\Phi_1$ also requires lowering the $\sum_{g \in X_k} w_g$ exponent in $\Phi_1$ from $\frac{1}{2}$ to $\frac{1}{4}$ (via $\frac{1}{2}(e^{w/4}-1) \le \frac{1}{4}w$ on $[0, 1]$, $e < 3 < (3/2)^4 = 81/16$; whereas keeping $\frac{1}{2}$ breaks $\Delta\Phi \le 0$ at $w_g = 1$). `verify.py` adds the exact `exp(1/4) - 1 <= 1/2` check.

### 2.3 R1 Minor Nits M1–M11 — **ALL CLOSED**
- **M1–M2:** `verify.py` docstring/comments synced (3 Thm 1 cases, 1 OSC instance × 3 modes, `nonzero c(root)`, `fixed=6`); unused `sys` and `_fact` removed; `run_tmlsa_exact` tightened to `floor_log2(n)` (`1+lg`, `14+12*lg`, `15+13*lg`); `max_phi_hi` rounded upward via `ceil_milli`.
- **M3–M8:** Tree renamed to $\mathcal{T}$ (distinct from $T = |\sigma|$); singleton forest components noted; `initialize phase k = 0`, deterministic flush tie-breaking, and $N_u \ge 1$ sum restriction added; $k^* = \infty$ (Lemma 3.1(4)), $v = r$ (Lemma 3.2(3)), and $i = r$ (Subcase 2a) handled; §4.3 creation-cost parenthetical clarified; $U \cap \mathcal{S} = \emptyset$, fresh $f_0$, $\mathrm{OPT}_{\mathrm{OSC}} \ge 1$, and all-parity $n$ padding added in Theorem 2.
- **M9–M11:** `TARGET.md` L31 wording tightened; `PROOF.md`/`verify.py` line counts, SHA-256 hashes, and stdout receipt added and verified exact; §5 Related Work & Explicit Non-Claims added to `PROOF.md` (and mirrored in `TARGET.md`).

### 2.4 Remaining Non-Blocking Cosmetic Observations (0 Defects)
- `PROOF.md` L313 ends with `\le (1 + \log_2 n)\,\mathrm{OPT}(v)` while L315 `(2)` tightens directly to `(1 + \lfloor\log_2 n\rfloor)\,\mathrm{OPT}(\sigma)` (valid directly from L313's middle expression since $1 \le 1 + \lfloor\log_2 n\rfloor$ for $n \ge 2$).
- `PROOF.md` §5.1 cites Korman (2004) for "polynomial-time online set cover"; inserting "deterministic" before "polynomial-time" would be slightly crisper (and note `BFS2021` p. 3 writes $\mathrm{BPP} \neq \mathrm{NP}$, while Korman's standard hypothesis is $\mathrm{NP} \not\subseteq \mathrm{BPP}$).

---

## 3. Computational Verification

### 3.1 R2 Candidate Verifier (verbatim)

- **Command:**
  ```
  .venv/bin/python -B -W error -u targets/hong-dmtcs359-online-specialization-poset/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  AST_SELF_AUDIT=PASS nodes=8174 imports=['ast', 'fractions']
  THM1_GPOSA=PASS cases=3 max_phi_hi=(503/1000,504/1000,504/1000) phases=(3,2,2)
  THM2_REDUCTION=PASS n=9 modes=3
  ESA4_CHECKS=PASS runs=2460
  THM3_TMLSA=PASS fixed=6 rand_trees=25 max_rand_ratio_le=1506/1000
  ALL_CHECKS_PASSED
  ```

### 3.2 Independent Clean-Room Sanity Checks (from R1; algorithms unchanged in R2)
Executed `clean_audit_hong.py` in conversation scratch (exit code `0`, `-B -W error`):
- Reproduced B1 (`n=2` `OPT = 11` vs old DP `12`/`21`, and old DP inflation on trees `0`, `4`, `16`: true `16633/100`, `1639/50`, `3179/100` vs old `17023/100`, `867/25`, `3269/100`), B2 (uncovered `u` when `A` buys `u in U`), and B3 ($\Delta\Phi = +0.074360635350\,\Phi_1$ with `exp(w/2)` vs $-0.107987291656\,\Phi_1$ with `exp(w/4)`).
- 250 adversarial/random `ESA_4` trials ($d = 1..7$, all $c = 0$, exponential jumps $10^i$) and 200 adversarial/random `TMLSA` trials ($n = 2..8$, frequent $c_0 > 0$ and root-omitting sequences) passed `PROC <= (1 + floor_log2 n) * OPT`, `CRE <= (14 + 12 floor_log2 n) * OPT`, `TOT <= (15 + 13 floor_log2 n) * OPT` against both corrected DP and brute-force $2^n$ `OPT` (max ratio `2.4473`).
- 40 random general non-monotone posets ($n = 2..6$, multiple zero-cost methods, `Decimal(prec=60)` exact ODE bisection) passed $\Phi < 1$, Lemma 1.3, Lemma 1.4 (`OPT >= B_k / (2 ln(n+1))`), and the explicit Theorem 1 bound against brute-force $2^n$ `OPT`.

### 3.3 Bounded Prior-Art / Synonym-Shift Note (for Gate 3)
Checked **online non-metric facility location (`ONFL`)** via `arXiv:2007.07025v2` (Bienkowski, Feldkord, & Schmidt, *STACS 2021*, pp. 1–5): deterministic poly-time $O(\log |F| \cdot (\log |C| + \log\log |F|))$ for distinct active clients $A \subseteq C$, where a naive reduction of repeated requests depends on $T$ rather than $n$ alone and neither BFS21 nor Alon et al. (*TALG* 2006) gives Theorem 3's tight $\Theta(\log n)$ bound on monotone rooted trees/forests. Now properly cited in `PROOF.md` §5.1 and `TARGET.md`. Full Gate 3 novelty verification remains separate from this audit.

---

## 4. Explicit Non-Claims

- **Closing the $O(\log\log n)$ gap:** On general posets (and already strictly monotone height-3 posets), the unconditional deterministic competitive ratio lies between $\Omega(\log^2 n / \log\log n)$ and $O(\log^2 n)$; closing the remaining $O(\log\log n)$ factor unconditionally is not claimed.
- **Non-monotone rooted trees/forests:** Theorem 3 covers *monotone* rooted trees and forests only; non-monotone rooted trees are covered only by Theorem 1's $O(\log^2 n)$ upper bound.
- **Randomized, bit-complexity, and alternative Hong (2006) models:** Randomized competitive ratios, formal polynomial-time bit-complexity / discretization of `GPOSA` (proved in the exact real-arithmetic online model), and Hong's alternative Section 6 models (statistical arrivals, expiring/bounded-memory methods) are not claimed.
- **Audit status:** Internal blind audit and exact rational computational checks; not mechanized in a proof assistant and not external peer review. Gate 3 novelty clearance is separate.
