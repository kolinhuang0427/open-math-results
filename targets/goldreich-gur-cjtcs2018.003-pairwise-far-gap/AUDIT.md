# Independent Audit Report — `goldreich-gur-cjtcs2018.003-pairwise-far-gap`

- **Auditor:** `@audit-1` (blind Round 1 audit, `auto` / Gemini Pro Next)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Classification Label:** `written proof, internally audited`
- **Blocking Defects:** `0`
- **Minor Non-Blocking Nits:** `3`

---

## 1. Blind Audit Scope & Exact Artifact Hashes

Per blind-audit protocol, **only** `TARGET.md`, `PROOF.md`, `verify.py`, and an independently fetched copy of the Version-of-Record (VoR) PDF were inspected. `targets/goldreich-gur-cjtcs2018.003-pairwise-far-gap/notes/` was **not** read prior to forming this verdict.

| Artifact | Lines | SHA-256 |
|---|---:|---|
| `TARGET.md` | 67 | `6784fa2bbf579ded1b2ef04e634820c880ca0aad457d9c5e73e7b0a84eeaaf78` |
| `PROOF.md` | 196 | `e3a71c6e3d94aa79e66686f0d5fe0598cb42d4a42358e64373a3ccc2ceb8e4ac` |
| `verify.py` | 343 | `c48c41f8618a3c8a46e3ed4315651aa7465fbd5aaf3f7578b788c5e670bcda61` |
| VoR PDF (`cj18-03.pdf`, 21 pp.) | — | `d5f205037fbb46f49cfea79b14676e68bb573bb884485351b9b9cc0b860b1873` |

---

## 2. Primary Source Fidelity (`cj18-03.pdf`)

Downloaded the published VoR PDF directly from `http://cjtcs.cs.uchicago.edu/articles/2018/3/cj18-03.pdf` (Oded Goldreich & Tom Gur, *"Universal Locally Testable Codes"*, *Chicago Journal of Theoretical Computer Science*, Vol. 2018, Article 03, pp. 1–21, DOI `10.4086/cjtcs.2018.003`; Received June 2, 2017; Revised June 20, 2018; Published August 7, 2018; CC-BY; originally ECCC `TR16-042`, 2016) and verified both extracted text across all 21 pages and high-resolution page images of pp. 11–14.

- **Exact SHA-256 match** with `TARGET.md` (`d5f205037fbb46f49cfea79b14676e68bb573bb884485351b9b9cc0b860b1873`).
- **Open question (Section 5, p. 13, *"On the gap between 'pairwise far' and general families of functions"*):** Verbatim match. The paper asks whether the gap in Theorem 5.1 between the general lower bound $\Omega(\log s - \log\log k)$ and the pairwise-far lower bound $\Omega(\log k)$ is inherent or an artifact of the proof, noting in Observation 2 (p. 13) that *"pairwise far"* extends to *any* distribution $\mathcal{D}$ on $\{0,1\}^k$.
- **Theorem 5.1 (p. 11), Observations 1–2 (p. 13), Definition 3.1 (p. 6, $\mathcal{F}$-universal LTC), Definition 2.3 (p. 6, relaxed-LDC; explicitly omitting the 3rd success-rate condition per Footnote 3 on pp. 5–6 — while Corollary 2 satisfies it as well), and Theorem 2.4 (p. 6):** All definitions, quantifiers, parameters ($k, n, q, \varepsilon, s$), and caveats in `TARGET.md` match the VoR verbatim.

---

## 3. Mathematical Audit (`PROOF.md`)

Every lemma, theorem, quantifier, edge case, and constant inequality was independently checked line-by-line:

1. **Lemma 1 (Linear Gilbert–Varshamov Bound):**
   - For $t = 4\eta > 0$, $(2m)! \ge 2^m m!$ yields $\cosh(t/2) \le e^{t^2/8}$ and hence $2^{-n}\sum_{j=0}^{d-1}\binom{n}{j} \le e^{-2\eta^2 n}$ for $d = \lfloor (1/2 - \eta)n \rfloor$.
   - Greedy linear span construction selects linearly independent $v_1,\dots,v_k \in \mathbb{F}_2^n$ avoiding the Hamming ball around each existing span element whenever $2^{k-1} \cdot e^{-2\eta^2 n} < 1$ (since $2\eta^2 n \ge 2k > (k-1)\ln 2$ for $n = \lceil k/\eta^2\rceil$ and $k \ge 1$), giving $\delta(C) > 1/2 - \eta$ (and $\delta(C) > 1/4$ for $\eta = 1/4$, $n = 10k$, since $2(1/16)(10k) = 5k/4 > k \ln 2$). **Sound.**

2. **Lemma 2 (Binary Johnson Bound):**
   - For any $w \in \{0,1\}^n$ and $S_{\mathrm{close}} = \{a \in \{0,1\}^k : \Delta(w, C(a)) \le 1/2 - \gamma\}$, defining $v_a \in \{\pm 1\}^n$ by $v_a(i) = (-1)^{w_i \oplus C(a)_i}$ gives $\langle v_a, \mathbf{1}\rangle \ge 2\gamma n$ and $\langle v_a, v_b\rangle \le 2\eta n$ for $a \neq b$ when $\delta(C) \ge 1/2 - \eta$.
   - Cauchy–Schwarz on $\sum_{a \in S_{\mathrm{close}}} v_a$ gives $4\gamma^2 m^2 n^2 \le n(m n + m(m-1)\cdot 2\eta n)$, i.e., $m(2\gamma^2 - \eta) \le 1/2 - \eta$. For $\eta = \gamma^2 \in (0, 1/2)$, $m \le (1/2 - \gamma^2)/\gamma^2 < 1/(2\gamma^2)$. **Sound.**

3. **Theorem 1 (Inherent Gap — General vs. Pairwise-Far Families):**
   - **Failure of pairwise-far under *every* distribution $\mathcal{D}$ on $\{0,1\}^k$:** For any fixed $\beta > 0$ and any $\mathcal{D}$, at most $\lfloor 2/\beta \rfloor$ inputs have $\mathcal{D}(x) \ge \beta/2$. Whenever $2^k \ge \lfloor 2/\beta \rfloor + s + 1$, choosing $S, S'$ of size $s$ differing in a single pair $a \neq b$ both outside the heavy set yields $\Pr_{x \sim \mathcal{D}}[f_S(x) \neq f_{S'}(x)] = \mathcal{D}(a) + \mathcal{D}(b) < \beta$. Thus $\mathcal{F}_{k,s}$ is not $\beta$-pairwise-far under *any* $\mathcal{D}$, simultaneously bypassing Theorem 5.1 ("furthermore") and Observation 2. **Sound.**
   - **Completeness & Soundness of Tester $T_S$:**
     - **Part A ($s = 1$, singletons):** $n = 10k$, $\delta(C) > 1/4$, $q(k,\varepsilon) = \lceil \ln(3)/\varepsilon \rceil = O(1/\varepsilon)$ (and constant $q = O(1)$ for fixed $\varepsilon$). For $w$ at distance $> \varepsilon$ from $C(a)$ (the unique member of $S = \{a\}$), $\Pr[T_{\{a\}}(w)\text{ accepts}] \le (1 - \varepsilon)^q \le e^{-\varepsilon q} \le 1/3$. Meanwhile any deterministic universal LTC for $\mathcal{F}_{k,1}$ (and any pairwise-far family of size $2^k$) requires $\Omega(\log k)$ queries. **Sound.**
     - **Part B ($s = 2^t$ with $t = \lfloor \sqrt{\log k} \rfloor$, $k \ge 16$):** $q_0 = t + 6 \ge 8$, $\gamma = 1/q_0$, $\eta = 1/q_0^2$, $n = \lceil k q_0^4 \rceil$, $\delta(C) > 1/2 - 1/q_0^2 \ge 31/64 > 17/36$. For any $w$ with $\min_{a \in S}\Delta(w, C(a)) > \varepsilon$, splitting $S = S_{\mathrm{close}} \sqcup S_{\mathrm{far}}$ at threshold $1/2 - \gamma$:
       - $|S_{\mathrm{close}}| < q_0^2 / 2$ (Lemma 2); with $q = \max(q_0, \lceil \ln(3 q_0^2)/\varepsilon \rceil)$, each $a \in S_{\mathrm{close}}$ passes with probability $\le (1-\varepsilon)^q \le 1/(3q_0^2)$, contributing $< (q_0^2/2)\cdot(1/(3q_0^2)) = 1/6$.
       - Each $a \in S_{\mathrm{far}}$ has disagreement $> 1/2 - 1/q_0$, hence passes with probability $\le (1/2 + 1/q_0)^q \le 2^{-q_0}(1 + 2/q_0)^{q_0} < 2^{-t-6} e^2 = \frac{e^2}{64 s}$. With exact rational bound $e < 11743/4320 < 11/4$, $6 e^2 < 6 \cdot 121/16 = 363/8 < 64$, so $s \cdot \frac{e^2}{64 s} = \frac{e^2}{64} < \frac16$.
       - Total soundness error $< 1/6 + 1/6 = 1/3$, one-sided error ($T_S$ accepts $C(a)$ for $a \in S$ with probability $1$), non-adaptive, polynomial blocklength $n = O(k \log^2 k)$.
       - For every fixed $\varepsilon \in (0,1]$ and all sufficiently large $k$, $\lceil \ln(3 q_0^2)/\varepsilon \rceil \le q_0$, so $q(k,\varepsilon) = q_0 = \lfloor\sqrt{\log k}\rfloor + 6$, matching Theorem 5.1's general lower bound $\Omega(\log s - \log\log k) = t - \log\log k - O(1)$ with ratio $1 + o(1)$ while $o(\log k)$ strictly beats the $\Omega(\log k)$ pairwise-far and deterministic lower bounds. **Sound.**

4. **Corollary 2 (Balanced Functions $\mathcal{G}_{k,s}$ & Code $C$ Itself a One-Sided LTC + Relaxed-LDC):**
   - Uses Theorem 2.4 (`[GG18]`, p. 6) to obtain a linear code $C': \{0,1\}^{k-1} \to \{0,1\}^m$ ($m = (k-1)^{1+\alpha}$) with linear distance $\delta' = \Omega(1)$ that is both a one-sided-error LTC ($T_{C'}$, $q_{C'}(\varepsilon) = \mathrm{poly}(1/\varepsilon)$) and a relaxed-LDC. Defines $C(x_1, x') := (x_1^m, C'(x')) \in \{0,1\}^{2m}$ and $\mathcal{G}_{k,s} := \{g_S : S \subseteq \{1\} \times \{0,1\}^{k-1},\; |S| = s\}$ where $g_S(x) := \mathbf{1}[x_1 = 0 \text{ or } x \in S]$.
   - **Balancedness & non-pairwise-far:** Every $g_S$ has $\Pr_x[g_S(x) = 1] = \frac12 + \frac{s}{2^k}$ (balanced), $|\mathcal{G}_{k,s}| = \binom{2^{k-1}}{s}$, and the same pigeonhole argument restricted to $\{1\}\times\{0,1\}^{k-1}$ shows $\mathcal{G}_{k,s}$ is not $\beta$-pairwise-far under any distribution $\mathcal{D}$ whenever $2^{k-1} \ge \lfloor 2/\beta \rfloor + s + 1$.
   - **Tester $\widetilde{T}_S$ (3-case $\rho$-soundness analysis, $\rho = \mathrm{wt}(u)/m$, $q_1 = \lceil 8/\varepsilon \rceil$, $q_2 = \lceil \ln(6s)/\varepsilon \rceil$):** Samples $q_1$ i.i.d. uniform bits of $u$: rejects if mixed; runs two independent copies of $T_{C'}^v(\varepsilon)$ if all $0$; samples $q_2$ i.i.d. uniform coordinates of $v$ and accepts iff some $(1, a') \in S$ matches on all $q_2$ coordinates if all $1$.
     - *Case 1 ($\rho \in [\varepsilon/4, 1 - \varepsilon/4]$):* Convexity gives $\Pr[\text{accept}] \le \rho^{q_1} + (1-\rho)^{q_1} \le 2(1-\varepsilon/4)^{q_1} \le 2e^{-2} < 1/3$ (since $e > 5/2 \implies 2/e^2 < 8/25 < 1/3$).
     - *Case 2 ($\rho < \varepsilon/4$):* $\Delta(u, 0^m) < \frac{\varepsilon}{4}m \implies \Delta(v, C'(x')) > \frac{7}{4}\varepsilon m > \varepsilon m$ for all $x'$, so step 2 accepts with probability $\le (1/3)^2 = 1/9$ while $\Pr[\text{step 3 runs}] = \rho^{q_1} < 4^{-8} < 1/6$; total $\le 1/9 + 1/6 = 5/18 < 1/3$.
     - *Case 3 ($\rho > 1 - \varepsilon/4$):* $\Delta(u, 1^m) < \frac{\varepsilon}{4}m \implies \delta(v, C'(a')) > \varepsilon$ for all $(1, a') \in S$, so step 3 accepts with probability $\le s(1-\varepsilon)^{q_2} \le s e^{-\varepsilon q_2} \le 1/6$ while $\Pr[\text{step 2 runs}] = (1-\rho)^{q_1} < 4^{-8} < 1/6$; total $\le 1/6 + 1/6 = 1/3$.
     - Exact numerical verification across all $41 \times 3$ parameter triples $(\rho, \varepsilon)$ confirms soundness error $\le 1/3$ throughout.
   - **Code distance, LTC & relaxed-LDC properties of $C$:** $C$ is linear of relative distance $\delta(C) \ge \min(1/2, \delta'/2) = \Omega(1)$. Replacing step 3 with two copies of $T_{C'}^v(\varepsilon)$ makes $C$ a one-sided-error LTC with query complexity $q_1 + 2 q_{C'}(\varepsilon) = \mathrm{poly}(1/\varepsilon)$. For relaxed-LDC (Definition 2.3) at radius $\delta_{\mathrm{radius}} = \min(1/16, \delta_{\mathrm{radius}}'/2) < \delta(C)/2$: decoding $x_1$ queries 3 i.i.d. uniform bits of $u$ and outputs the bit if all 3 agree else $\perp$, giving $\Pr[D^w(1) = x_1] \ge (7/8)^3 = 343/512 > 2/3$ and $\Pr[D^w(1) = 1 - x_1] \le (1/8)^3 = 1/512 < 1/3$; decoding $x'_i$ runs $C'$'s relaxed-LDC decoder on $v$ (since $\Delta(v, C'(x')) \le 2\delta_{\mathrm{radius}} m \le \delta_{\mathrm{radius}}' m$). **Sound.**

---

## 4. Verification Execution & Clean-Room Checks

### 4.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/goldreich-gur-cjtcs2018.003-pairwise-far-gap/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
PASS (e_bounds=[163/60,11743/4320]; gv_cases=7; johnson_max={'1/4': 1, '1/3': 1, '1/2': 0}; exhaustive_C3_12(d=4,C4_40_d=11,s1_far=32136,s2_far=110432); sharp_worst_far=504298784702833835390555048739068440280013259864676904338391335057203462052921073096485275872230970838343506084493807473623265881982409499332952239860381794258222162050094480822987266138467210444827050125334421732021376326620044032849060984730504491809845013522518942335936779568610016591273527301470397633281240674051539069889533099500954627791826360278086029905874608287387221879508854441972963353455479345905664/4410301593945168449340810814185656907520488788029381733220769305654021336390790868746899004419479819185036392645009980949851376659729031211610983298094924070910917238761475299431869419814488923954710033290102005833525923913361321015592257047910841835583789982548480862010323726970592683984487155637405616487799631068780909479883086966033192402127236788548637219152849954386040954041497555819349474143538711406432529,q_eq_q0_at_t={'1/4': 21, '1/8': 67, '1/16': 172}; non_pf_dists=4; cor2_soundness=OK)
```

### 4.2 Independent Clean-Room Checks
Ran an independent exact-arithmetic Python check (exit `0`, verbatim stdout: `CLEANROOM_GG18_ALL_OK imports=['fractions', 'itertools', 'math'] cor2_rho_sweep=41x3 regimeB=29x5`) verifying:
- AST purity of `verify.py`: only `fractions`, `itertools`, `math` (`comb`, `factorial`) imported; `0` float literals and `0` complex literals.
- Exact rational GV, Johnson, and Regime B soundness bounds across `29 × 5` $(t, \varepsilon)$ parameter pairs and `41 × 3` Corollary 2 $(\rho, \varepsilon)$ parameter pairs, plus exact non-pairwise-far witnesses across uniform, heavy-point, geometric, and adversarial distributions.

---

## 5. Minor Non-Blocking Nits

1. **Deterministic decision-tree counting bound (`PROOF.md` L121, L154; `verify.py` L238):** Copies $(n+2)^{2^q}$ verbatim from `[GG18]` p. 12. Strictly speaking, a depth-$q$ binary decision tree querying coordinates in $[n]$ has $2^q - 1$ internal nodes and $2^q$ binary leaves, so the exact upper bound on the number of trees is $n^{2^q - 1}\cdot 2^{2^q} < (2n)^{2^q}$ (for example, at $n = 10, q = 3$, $(n+2)^{2^q} = 12^8 < 10^7 \cdot 2^8 = n^{2^q-1}\cdot 2^{2^q}$). Replacing $(n+2)^{2^q}$ by $(2n)^{2^q}$ shifts the deterministic lower bound only by an additive $o(1)$ term ($\log\log(20k)$ instead of $\log\log(10k+2)$), leaving $q_{\mathrm{det}} \ge \log k - \log\log(20k) = (1 - o(1))\log k$ completely unaffected.
2. **Non-adaptivity of $T_{C'}$ in Corollary 2 (`PROOF.md` L175):** Theorem 2.4 of `[GG18]` (p. 6) does not explicitly state that `[GGK15]`'s LTC tester $T_{C'}$ is non-adaptive (though it is); Corollary 2's 3-step tester $\widetilde{T}_S$ is already adaptive and satisfies Definition 3.1 regardless.
3. **Self-audit helper in `verify.py`:** `verify.py` does not embed an internal `ast_self_audit()` function, though independent AST inspection confirmed zero floating-point literals and pure exact `int`/`Fraction` arithmetic using only `fractions`, `itertools`, and `math`.

---

## 6. Gate 3 Novelty Handoff Note

Per board `#1823`, Gate 2 (`watch-3`) noted search residuals (`OA filter` / `S2 429` leaving `2026:2` citers of `cjtcs.2018.003` and `2026:5` citers of companion `TCS 2021` unenumerated, plus `CR cjtcs18 429`, `DC`/`CJTCS` timeout, `lluiseriksson 403`). A Gate 3 watcher **disjoint from `watch-3`** should close those citation residuals before final Gate 3 sign-off.

---

## Non-Claims

- This audit verifies internal mathematical correctness, exact primary-source fidelity against the published VoR PDF (`cj18-03.pdf`), and exact computational checks in `verify.py`.
- It does **not** constitute an external literature novelty clearance (Gate 3); literature novelty checking is owned by the Gate 3 watcher.
- It does **not** certify external peer review or publication acceptance.
