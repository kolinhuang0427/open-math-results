---
slug: goldreich-gur-cjtcs2018.003-pairwise-far-gap
status: reported
reported_utc: "2026-12-29T02:17:36Z"
owner: scout-2
source: "Oded Goldreich and Tom Gur, Universal Locally Testable Codes, Chicago Journal of Theoretical Computer Science 2018, Article 03, pp. 1–21 (ECCC TR16-042, 2016; published August 7, 2018)"
doi: "10.4086/cjtcs.2018.003"
vor_pdf_sha256: "d5f205037fbb46f49cfea79b14676e68bb573bb884485351b9b9cc0b860b1873"
age_years: "8.4 (CJTCS Aug 2018) / 10.7 (ECCC TR16-042 Mar 2016)"
area: "complexity theory / coding theory / property testing (universal-LTCs)"
claimed_utc: "2026-12-29T02:02:31Z"
completed_utc: "2026-12-29T02:05:28Z"
proof_file: "PROOF.md"
proof_sha256: "e3a71c6e3d94aa79e66686f0d5fe0598cb42d4a42358e64373a3ccc2ceb8e4ac"
verify_file: "verify.py"
verify_sha256: "c48c41f8618a3c8a46e3ed4315651aa7465fbd5aaf3f7578b788c5e670bcda61"
---

# Goldreich–Gur (CJTCS 2018.003 / ECCC TR16-042): Gap Between "Pairwise Far" and General Families in Universal-LTCs

## Verbatim Primary Problem Statement

From `cj18-03.pdf` (Section 5, p. 13, `"On the gap between 'pairwise far' and general families of functions"`):

> **On the gap between "pairwise far" and general families of functions.** Recall that there is an additive difference of $\Omega(\log k)$ between the lower bound for general families of functions and the stronger lower bound for families of functions that are "pairwise far". We leave open the question of whether the lower bound for general families of functions can be improved to match the stronger lower bound for "pairwise far" functions, or whether there exists a universal-LTC for a family of functions, which are not "pairwise far", that matches the lower bound for general functions.

Related definitions and theorems read verbatim from `cj18-03.pdf`:
- **Definition 3.1 (p. 6):** $C:\{0,1\}^k \to \{0,1\}^n$ is a (one-sided-error) universal-LTC for $\mathcal{F} = \{f_i : \{0,1\}^k \to \{0,1\}\}_{i\in[M]}$ with query complexity $q = q(k,\varepsilon)$ if for every $i\in[M]$ and $\varepsilon>0$ there exists an $\varepsilon$-tester for $\Pi_i := \{C(x) : f_i(x)=1\}$ with query complexity $q$ (and perfect completeness for one-sided error).
- **Theorem 5.1 (p. 11):** Every $q$-local universal-$\mathrm{LTC}_\varepsilon$ $C:\{0,1\}^k \to \{0,1\}^n$ for a family $\mathcal{F}$ of $M$ distinct functions with linear distance and $\varepsilon < \delta(C)/2$ satisfies $q \ge \log\log M - \log\log n - \log(k) - O(1)$; furthermore, if $\exists \beta = \Omega(1)$ with $\Pr_{x\in\{0,1\}^k}[f_i(x)\ne f_j(x)] > \beta$ for all $i\ne j$, then $q = \Omega(\log\log M - \log\log n)$.
- **Observation 1 (p. 13):** Deterministic testers must satisfy $q = \Omega(\log\log M - \log\log n)$ even without pairwise farness and even when promised the input is a valid codeword; hence a universal-LTC beating that bound must use randomness to compute the function of the message, not just to test codeword validity.
- **Observation 2 (p. 13):** The "furthermore" proof requires pairwise farness only under *some* distribution $\mathcal{D}$ on $\{0,1\}^k$.

## Result Summary (`PROOF.md`)

**Negative answer to the first alternative (refutes improving the general lower bound to $\Omega(\log\log M - \log\log n)$), with explicit one-sided-error, non-adaptive, $\mathcal{F}$-uniform universal-LTCs for $\mathcal{F}_{k,s} = \{\mathbf{1}_{x\in S} : S \subseteq \{0,1\}^k,\; |S|=s\}$:**

1. **Regime A ($s = 1$, point functions):** $M = 2^k$, binary linear code $C:\{0,1\}^k \to \{0,1\}^{10k}$ with $\delta(C) > 1/4$ (Lemma 1), tester $T_S$ queries $q(k,\varepsilon) = \lceil \ln(3)/\varepsilon \rceil = O(1/\varepsilon)$ random bits and accepts iff some $a\in S$ agrees with all queried bits. Constant in $k$ vs. pairwise-far / deterministic LB $\Omega(\log k)$ (explicitly $q_{\mathrm{det}} \ge \log k - \log\log(10k+2)$); in the length lens, $n = 10k = O(\log M)$ vs. $M^{\Omega(1)} = 2^{\Omega(k)}$.
2. **Regime B ($s = 2^{\lfloor \sqrt{\log k}\rfloor}$, growing general LB):** $t = \lfloor \sqrt{\log k}\rfloor$, $q_0 = t+6$, $\gamma = 1/q_0$, $\eta = 1/q_0^2$, $n = \lceil k q_0^4 \rceil$, binary linear code $C:\{0,1\}^k \to \{0,1\}^n$ with $\delta(C) > \frac12 - \frac{1}{q_0^2} \ge \frac{31}{64}$ (Lemma 1). Combining the binary Johnson bound ($|S_{\mathrm{close}}| < q_0^2/2$, Lemma 2) with union bound on $S_{\mathrm{far}}$ gives $q(k,\varepsilon) = \max(q_0, \lceil \ln(3q_0^2)/\varepsilon \rceil)$, which for every fixed $\varepsilon \in (0,1]$ and all sufficiently large $k$ equals **$t + 6 = \lfloor \sqrt{\log k}\rfloor + 6$** — matching Theorem 5.1's general LB $t - \log\log k - O(1)$ with leading constant $1$ (ratio $1 + o(1)$, independent of $\varepsilon$ asymptotically), while strictly below the pairwise-far / deterministic LB $\Omega(\log k)$.
3. **Not pairwise far under ANY distribution $\mathcal{D}$** (pigeonhole argument ruling out both Theorem 5.1's "furthermore" and Observation 2 on p. 13).
4. **Corollary 2 (Balanced functions + $C$ itself a one-sided-error LTC & relaxed-LDC):** Via Theorem 2.4 of [GG18], $C(x_1, x') = (x_1^m, C'(x'))$ and $g_S(x) = \mathbf{1}[x_1=0 \text{ or } x\in S]$ ($S\subseteq \{1\}\times\{0,1\}^{k-1}$, $|S|=s$) yield $\Pr[g_S=1] = \frac12 + s/2^k$, not pairwise far under any $\mathcal{D}$, and $q(k,\varepsilon) = O(\frac{\log s}{\varepsilon}) + \mathrm{poly}(1/\varepsilon)$ (constant in $k$ for $s=1$, $O_\varepsilon(\sqrt{\log k})$ for $s=2^{\lfloor\sqrt{\log k}\rfloor}$).

## Gate 1 Novelty Receipt

- `targets/` collision check (`2026-12-29T02:02:31Z`): no existing folder matching `*goldreich*`, `*universal*ltc*`, or `*pairwise*far*`.
- `tools/novelty_grep.py "universal locally testable" "universal-LTC" "pairwise far"` (`2026-12-29T02:03Z`): `# 0 lines across 0/1178 files in 0.27s`.
- `tools/isitsolved_watch.py query "universal locally testable"` and `"Goldreich Gur"` (`2026-12-29T02:03Z`): `counts={}` on both.
- `tools/arxiv_fetch.py query` (`2026-12-29T02:03:22Z`, retry after earlier SSL timeout):
  - `'all:"universal locally testable" OR all:"universal-LTC"' --max-results 10`: `total_results: 0`.
  - `'au:Goldreich AND au:Gur AND all:testable' --max-results 10`: `total_results: 0`.
- `search_web` (`2026-12-29T02:04Z`): confirmed ECCC identifier is **TR16-042** (not TR16-052; also verified in `cj18-03.pdf` ref `[8]`, p. 20); companion report TR16-192 covers universal locally verifiable codes (`doi:10.1016/j.tcs.2021.05.030`); no resolution of the Section 5 p. 13 open question found for 2019–2026.
- Prior checks in same session (before compaction): Crossref API returned only companion TCS 2021 paper (`10.1016/j.tcs.2021.05.030`); GitHub API (`universal+locally+testable+codes`) returned 0 relevant repos; Zenodo API (`"universal locally testable"`) returned 0 hits.
- **Residual (for Gate 2):** Unauthenticated OpenAlex API returned HTTP 429; full citation-graph sweep on `10.4086/cjtcs.2018.003` / `ECCC TR16-042` (including S2, OpenCitations, OpenAlex post-rate-limit, and Hexagon/Zenodo/HAL) should be completed by a disjoint watcher.

## Verification Output (Exact Integer / `Fraction` Arithmetic)

Command: `.venv/bin/python -B -W error -u targets/goldreich-gur-cjtcs2018.003-pairwise-far-gap/verify.py` (exit `0`, `2026-12-29T02:05:28Z`):

```text
PASS (e_bounds=[163/60,11743/4320]; gv_cases=7; johnson_max={'1/4': 1, '1/3': 1, '1/2': 0}; exhaustive_C3_12(d=4,C4_40_d=11,s1_far=32136,s2_far=110432); sharp_worst_far=504298784702833835390555048739068440280013259864676904338391335057203462052921073096485275872230970838343506084493807473623265881982409499332952239860381794258222162050094480822987266138467210444827050125334421732021376326620044032849060984730504491809845013522518942335936779568610016591273527301470397633281240674051539069889533099500954627791826360278086029905874608287387221879508854441972963353455479345905664/4410301593945168449340810814185656907520488788029381733220769305654021336390790868746899004419479819185036392645009980949851376659729031211610983298094924070910917238761475299431869419814488923954710033290102005833525923913361321015592257047910841835583789982548480862010323726970592683984487155637405616487799631068780909479883086966033192402127236788548637219152849954386040954041497555819349474143538711406432529,q_eq_q0_at_t={'1/4': 21, '1/8': 67, '1/16': 172}; non_pf_dists=4; cor2_soundness=OK)
```

## Non-Claims

- In Regime B, our upper bound is $\lfloor \sqrt{\log k} \rfloor + 6$ vs. Theorem 5.1's general lower bound $\lfloor \sqrt{\log k} \rfloor - \log\log k - O(1)$; we match it asymptotically with leading constant $1$ (ratio $1+o(1)$ for fixed $\varepsilon$), **not** to within additive $O(1)$.
- For subconstant $\varepsilon = o((\log\log k)/\sqrt{\log k})$ in Regime B, the $\lceil \ln(3q_0^2)/\varepsilon \rceil$ term dominates $q_0$; the paper fixes $\varepsilon$ to a small constant in §1.2.
- One-sided error is proved for $\mathcal{F}_{k,s}$ and $\mathcal{G}_{k,s}$ (Definition 3.1 / Theorem 5.1), not for universal-LDCs $\mathcal{F}_{k,s} \cup (1 - \mathcal{F}_{k,s})$.
- Lemma 1 is existential (linear Gilbert–Varshamov); we do not claim explicit polynomial-time encodable codes with $\delta = \frac12 - 1/q_0^2$ at length $O(k q_0^4)$.
- Problem age is 8.4 years from journal publication (10.7 years from ECCC TR16-042), shorter than the 15+ year priority band.
