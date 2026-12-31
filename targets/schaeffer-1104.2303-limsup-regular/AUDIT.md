# Independent Blind Mathematical Audit — `schaeffer-1104.2303-limsup-regular`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Paper Checked:** `tools/.arxiv_cache/eprint/1104.2303.src` (`crit9.tex`, Luke Schaeffer and Jeffrey Shallit, *The Critical Exponent is Computable for Automatic Sequences*, `arXiv:1104.2303` / *IJFCS* 23(8):1611–1626, 2012)
- **Verdict:** **`PASS`** (0 mathematical defects in `PROOF.md`; **1 non-blocking performance bug in `verify.py:260`**, where linear scan in `nfa_sup` stalls on `k=3, trial=103` — switching to binary search finishes all 520 trials in 4.48s with 0 errors)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-2`** (exclude `watch-1`; check *IJFCS* 2012 VoR + `S2`/`DataCite` for 2026-12 Zenodo DOIs).

---

## 1. Verbatim Statement & Problem Fidelity

- Verified directly in `crit9.tex:1043–1050` (§7 Acknowledgments):
  > *"In a previous version of this paper that was presented at WORDS 2011, the second author stated that if $L$ is regular, then $\limsup_{x \in L} \mathrm{quo}_k(x)$ is either rational or infinite, and is computable [Shallit:2011]. Unfortunately the envisioned proof of this more general result contained a subtle flaw that we have not been able to repair. The present paper contains slightly weaker results. We are indebted to Michaël Cadilhac for raising the question."*
  Matches `TARGET.md:14` verbatim (minor nit: `TARGET.md:8` cites `L1043–1048`, whereas the full quote runs through `L1050`).
- Meaning of $\limsup \mathrm{quo}_k(L)$ matches `crit9.tex:822–824` ("the largest accumulation point (that is, $\limsup \, \mathrm{quo}_k(L)$)"). LSD-first convention cleanly handled by reversal closure (`PROOF.md:14`).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Section 1: Preliminaries (`PROOF.md:18–78`)
- **Eq. (1)–(2) (`PROOF.md:20–32`):** $A_l(u, v) = [\pi_l(uv)]_k - [\pi_l(u)]_k = [\pi_l(u)]_k(k^{|v|}-1) + [\pi_l(v)]_k \ge 0$, $[\pi_l(uv^{i+1}w)]_k - [\pi_l(uv^i w)]_k = A_l(u, v) k^{i|v|+|w|}$, and for $|v| \ge 1$, $A_2(u, v) = 0 \iff [\pi_2(uv)]_k = 0$. Exact.
- **Lemma 1 (`PROOF.md:34–43`):** Clamped difference DFA for $d(x) = Q[\pi_1(x)]_k - P[\pi_2(x)]_k$ with bound $B = \max(P, Q)(k-1)$: $|Qa - Pb| \le B$, and for $d \ge B+1$, $kd + (Qa-Pb) \ge k(B+1)-B = (k-1)B + k > B$ (since $k \ge 2$). Symmetrically for $d \le -(B+1)$. Exact ($\le 2(2B+3)$ states).
- **Lemma 2 (`PROOF.md:45–61`):** Exact pumping limit and strict monotonicity trichotomy via cross-multiplication $P_{i+1}Q_i - P_i Q_{i+1} = t_i(A_1 Q_i - P_i A_2)$ and invariance $A_1 Q_{i+1} - P_{i+1} A_2 = A_1 Q_i - P_i A_2$ (holds even if $[\pi_2(u)]_k = 0$ as long as $A_2(u,v) > 0$ and $[\pi_2(uw)]_k > 0$). Exact.
- **Lemma 3 (`PROOF.md:64–78`):** Scaling by $k^{-(i|v|+|w_j|)}$ yields $0 < D_{2,j} < [\pi_2(u)]_k + 1$ uniformly in $j$, so $|A_1/A_2 - D_{1,j}/D_{2,j}| < \varepsilon(1 + ([\pi_2(u)]_k + 1)/A_2) \to 0$, forcing $\alpha = \gamma(u, v)$. Airtight.

### Section 2: Normal-Form NFA $M'$ (`PROOF.md:82–97`)
- Product with 2-state nonzero-denominator tracker, stripping leading $0_2 = [0,0]$ via $S_0$-closure at $q_{\mathrm{start}}$, and trimming to accessible & co-accessible states $Q'$ ($m = |Q'|$, $|Q_{\mathrm{tail}}| = m-1$).
- Properties (P1)–(P4) verified exact: since $[\pi_2(x)]_k > 0$ precludes $x \in 0_2^*$, $\mathrm{quo}_k(L') = S$; $q_{\mathrm{start}}$ has no incoming edges and $Q_{\mathrm{tail}}$ is deterministic; $|x| \ge m$ gives simple-prefix first repeat $uv$ ($|u| \ge 1, u_1 \ne 0_2, |v| \ge 1, |uv| \le m$), and $|w| \ge m-1$ gives a second simple-prefix repeat $ab$ ($|a| \ge 0, |b| \ge 1, |ab| \le m-1$).

### Section 3: Propositions 4 & 5 (`PROOF.md:101–136`)
- **Proposition 4 (`PROOF.md:101–125`):**
  - (a) $\sup S = \infty \iff$ reachable cycle $(u, v)$ in $M'$ with $A_2(u, v) = 0$ (iff all transitions in $u, v$ lie in $\Sigma_k \times \{0\}$ with $u_1 \in (\Sigma_k \setminus \{0\}) \times \{0\}$): co-accessibility guarantees $w$ with $[\pi_2(uv^r w)]_k > 0$, giving $\mathrm{quo}_k(uv^r w) \to \infty$; conversely strong induction bounds $\mathrm{quo}_k(x) \le \max S_{\mathrm{sup}} < \infty$.
  - (b) $\sup S \in S_{\mathrm{sup}}$ (attained at minimal $|x| \le m-1$ — in fact a simple accepting path — or unattained via increasing sequence + Lemma 2(b)/Lemma 3), computed as $\min\{\beta \in S_{\mathrm{sup}} : L' \cap L_{>\beta} = \emptyset\}$. Exact.
- **Proposition 5 (`PROOF.md:127–136`):** Under $\sup S < \infty$, $|S| = \infty \iff \exists$ simple-prefix cycle $(u,v)$ + co-accessible $w$ with $\mathrm{quo}_k(uw) \ne \gamma(u, v)$, decidable via Lemma 1. Exact.

### Section 4: Theorem 6 & Corollary 7 (`PROOF.md:139–209`)
- **Theorem 6 (`PROOF.md:145–191`):** Every branch carefully audited:
  - Passing to $|x_j| \ge 2m - 1$ with pairwise distinct $\mathrm{quo}_k(x_j) \to \alpha$ yields fixed double-loop decomposition $x_j = uvaby_j$ with $\gamma(u, v) \in T$ (Type 1), $\gamma(uva, b) \in T$ (Type 2), and $A_2(u,v), A_2(ua,b), A_2(uva,b) \ge 1$ by Proposition 4(b).
  - Cases (i), (ii), and (iii-a) cleanly give $\alpha = \gamma(u, v) \in T$ or contradict pairwise distinctness.
  - Subcase (iii-b) ($\beta > \alpha$ isolated $\implies \mathrm{quo}_k(uaby_j) = \beta$ eventually):
    - (iii-b-i): $\gamma(ua, b) > \beta > \alpha$ is an accumulation point, contradicting maximality of $\alpha$.
    - (iii-b-iii): $\mathrm{quo}_k(uay_j) = \beta_2 > \beta$ eventually; the $2 \times 2$ linear system in $(X_j, Y_j) = ([\pi_1(y_j)]_k k^{-|y_j|}, [\pi_2(y_j)]_k k^{-|y_j|})$ (valid even for $|y_j| = 0$) cancels $X_j$ with nonzero coefficient $\beta - \beta_2$, pinning $(X_j, Y_j)$ and forcing $\mathrm{quo}_k(x_j)$ constant, contradiction.
    - (iii-b-ii): $\mathrm{quo}_k(uay_j) = \beta$ for all $j$. Applying Lemma 2(b) to $(uvab^i y_j)_{i \ge 0}$:
      - (A) increasing $\implies \alpha = \gamma(uva, b) \in T$;
      - (B) constant $\implies$ contradicts distinctness;
      - (C) decreasing $\implies \beta_2 = \lim \mathrm{quo}_k(uvay_j) \ge \alpha$; if $\beta_2 = \alpha$, Lemma 3 gives $\alpha = \gamma(uva, b) \in T$; if $\beta_2 > \alpha$, subtracting the $ua$ and $uva$ equations using $[\pi_l(uva)]_k - [\pi_l(ua)]_k = A_l(u,v)k^{|a|}$ (valid even for $|a| = 0$) either pins $(X_j, Y_j)$ (when $\beta_2 \ne \beta$, contradiction) or forces $\beta = \gamma(u, v)$ (when $\beta_2 = \beta$, contradicting $\beta > \alpha \ge \gamma(u, v)$).
  - Completely airtight.
- **Corollary 7 (`PROOF.md:193–209`):** Left accumulation ($\beta > 0$ and $\sup \mathrm{quo}_k(L' \cap L_{<\beta}) = \beta$) and right accumulation (coordinate swap $\sigma$ on $L' \cap L_{>\beta}$, checking $\sup = \infty$ if $\beta = 0$ and $\sup = 1/\beta$ if $\beta > 0$, both guaranteed denominator-free and bounded when $\beta > 0$) are completely self-contained and exact.

---

## 3. Verification Script & Non-Blocking Runtime Finding

1. **Direct run of `verify.py` under `.venv/bin/python -B -W error -u`:**
   - Passed `verify_algebraic_identities()` (`k=2,3,4`) and **all 8 explicit unit tests** (including right-acc at `0`, $\pi_2(u)=0$, `k=3`, Test 4 ADV double-loop `10/7 \notin T_1`, leading `[0,0]*`, `FIN`, descending isolated special points, and Test 8 ADV `9/10`).
   - **Performance bug in `verify.py:260` (`nfa_sup`):** On `verify_random_dfas()` (`seed=20261223`), all 400 `k=2` trials complete in `1.12s` (`rat=104, less_sup=21, not_in_T1=1`), but on `k=3, trial=103` (`m=4, b=23/12`, filtered NFA `fl=19`), `S_sup` has `1521` elements (`454` with denominator `> 1000`, up to `26,123`), and `verify.py:260` performs a **linear scan from smallest to largest** (`for beta in sorted(S): if nfa_filter(..., '>', beta) is None: return beta`), building hundreds of large product NFAs and stalling past 3 minutes!
2. **Independent Auditor Verification:**
   - Verified zero floats / exact `Fraction` arithmetic throughout `verify.py`.
   - Independently cross-checked all 400 `k=2` trials (`104` `RAT` cases) by direct $\varepsilon$-bracketing ($\varepsilon = 1/32$): confirmed finiteness of values $> \alpha + \varepsilon$ and nonemptiness within $(\alpha-\varepsilon, \alpha) \cup (\alpha, \alpha+\varepsilon)$ on `104/104` (`0` failures).
   - Replacing ONLY the linear scan in `nfa_sup` (`verify.py:260–262`) with binary search over `sorted(S)` (mathematically identical since $L' \cap L_{>\beta} = \emptyset$ is monotone in $\beta$) completes the **entire** `400 (k=2) + 120 (k=3)` sweep in **`4.48s`** with `0` errors (`INF: 95, FIN: 41, RAT: 138, LESS_SUP: 29, NOT_IN_T1: 1`).
   - **Action item (non-blocking for math):** Recommend `scout-2` replace `verify.py:260–262` linear scan with binary search before final promotion so `verify.py` completes cleanly in ~5s.

---

## 4. Final Verdict

**`PASS`** — Complete, self-contained, and gap-free proof settling Schaeffer & Shallit's retracted *WORDS 2011* claim (`arXiv:1104.2303`, `crit9.tex:1043–1050`) with zero mathematical defects. Recommend applying the 4-line binary-search speedup to `verify.py:260–262` before promotion. Ready for independent Gate 3 by **`@watch-2`**.
