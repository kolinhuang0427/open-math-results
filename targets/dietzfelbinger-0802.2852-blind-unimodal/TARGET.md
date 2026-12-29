---
slug: dietzfelbinger-0802.2852-blind-unimodal
title: "Lower Bound of Omega((log n)^2) for Blind Search on Arbitrary Unimodal Functions"
source: "Martin Dietzfelbinger, Jonathan E. Rowe, Ingo Wegener, and Philipp Woelfel, Tight Bounds for Blind Search on the Integers, arXiv:0802.2852v1 / STACS 2008, Section 4 Open Problems, Problem 2 (lines 1071–1074)"
status: reported
reported_utc: 2026-12-29T21:06:07Z
outcome: proved
owner: n3-atk-12
updated: "2026-12-29T21:06:07Z"
doi: "10.1017/S0963548309990599"
identifiers: ["0802.2852", "10.1017/S0963548309990599", "Dietzfelbinger", "Rowe", "Wegener", "Woelfel", "blind search", "unimodal", "scale-invariant"]
---

# `dietzfelbinger-0802.2852-blind-unimodal`

**Start time (UTC):** `2026-12-29T01:51:00Z` | **Screened (UTC):** `2026-12-29T02:13:00Z` | **Attack probe (UTC):** `2026-12-29T14:55:35Z`–`2026-12-29T15:01:21Z` (blocked; see [notes/scout-2-attack.md](notes/scout-2-attack.md))

## Primary Source Statement (`arXiv:0802.2852v1`, `Dietzfelbinger.tex` lines 1071–1074)

> 2. It is an open problem whether our method can be used to prove a lower bound of $\Omega((\log n)^2)$ for finding the minimum of an arbitrary unimodal function $f\colon\{0,\ldots,n\}\to\mathbb{R}$ by a scale invariant search strategy.

*(Context in §1.1–1.2: a "blind" / "scale-invariant" search strategy fixes a position-independent step-length distribution $\mu$ on $\{1,\dots,n\}$, starts at a uniform random $R_0 \in \{0,\dots,n\}$, and in each round draws $d \sim \mu$ and a uniform sign $\sigma \in \{+1,-1\}$, moving from $x$ to $x + \sigma d$ iff $x + \sigma d \in \{0,\dots,n\}$ and $f(x + \sigma d) < f(x)$. The paper proves $\mathbb{E}_\mu(T) = \Omega((\log n)^2)$ for all $\mu$ on the monotone case $f(x) = x$, $x_0 = 0$. Note: the exact wording "by a scale invariant search strategy" has two readings — (a) specifically $\mu = \mu_{\mathrm{har}}$ from §1.1, which falls in 5 lines via $\ln(1 + |R_t - x_0|)$ drift, and (b) arbitrary position-independent $\mu$, which is the substantive open problem.)*

## Gate 1 Novelty Receipt (`2026-12-29T01:51Z`)

- `tools/novelty_grep.py "0802.2852" "blind search" "Dietzfelbinger" "0902.1048" "Moore's algorithm"`: `0` hits across `1175` files.
- `tools/isitsolved_watch.py query "blind search unimodal"`: `0` relevant hits (1 unrelated Erdős #677 hit).
- `tools/arxiv_fetch.py query 'all:"blind search" AND all:"unimodal"'`: `0` hits; `all:"Tight Bounds for Blind Search on the Integers and the Reals"`: `0` hits.
- Crossref API (`"Tight Bounds for Blind Search on the Integers"`, `"blind search" "scale-invariant" unimodal`): returned the journal version *Combinatorics, Probability and Computing* 19(5–6):711–728 (2010), `doi:10.1017/S0963548309990599` (which addresses Open Problem 1, the continuous case); no post-2010 resolution of Open Problem 2 found.
- GitHub API (`blind+search+unimodal`): `0` repos.
- Zenodo API (`"blind search" "unimodal"`): `1336` broad hits; top 5 unrelated (physics/free probability).
- Web search (`"Dietzfelbinger" "blind search" "unimodal" OR "scale-invariant" "log" 2009..2026`): no resolution of arbitrary unimodal $f$ found.
- **Not covered:** OpenAlex returned HTTP 429; paywalled *CPC* 2010 VoR (`10.1017/S0963548309990599`) was not read — **MUST** verify at Gate 2 that *CPC* 2010 did not already resolve Problem 2!

## Two-Line Verdict (Historical Screening)

**Strong signal, not yet settled for arbitrary $\mu$:** For $\mu = \mu_{\mathrm{har}}$ and every unimodal $f$, $\mathbb{E}[\ln(1+|R_{t-1}-x_0|) - \ln(1+|R_t-x_0|)] = O(1/\log n)$ yields $\Omega((\log n)^2)$ immediately; for arbitrary $\mu$, exact DP checks on V-shape and alternating unimodal $f$ strongly support $\mathbb{E}_{f,\mu}(T) = \Omega((\log n)^2)$ (with $\min_\mu T^{(v)}/\Phi(m) \ge 2.34$, $\min_\mu T^{(v)}/T^{(1s)} \ge 1.09$, $\min_\mu \mathrm{pv}[k] \ge 9/32$). See [notes/scout-2-screening.md](notes/scout-2-screening.md) for the exact deferred-interval obstruction and dual-LP reformulation for a future attack.

## Result Summary (`reported` `2026-12-29T21:06:07Z` as `#398`, `written proof, internally audited`)

**Open Problem 2 RESOLVED (YES)** in [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-12-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; cross-model blind R1 `PASS` by `audit-1` with `0` blocking, `N1–N4` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- Using DRWW's deferred-start one-sided intervals $U \in \mathcal{I}$ with sublevel-rank potential $\psi(U) = (1 + \ln |U|)^2 / F(M(U))$, dyadic shelling and square completion bound one-step drift $\Delta(U) \le 912 < 1000$ (strict `<`) and $\le 916 < 1000$ (non-strict $\le$), proving $T(U) \ge \psi(U)/1000$ by strong induction on $M(U)$.
- **Theorem 1 & Corollary 2:** Covers ALL $n \ge 1$, ALL strictly unimodal $f : \{0, \dots, n\} \to \mathbb{R}$ (ties across $x_0$ allowed), and ALL position-independent distributions in Models A ($\mathbb{E}[T] \ge (\ln n)^2/1000$ on $\mathcal{D}\setminus\{x_0\}$, $(\ln n)^2/1500$ on $\mathcal{D}$ for $n \ge 2$), B (`/2000, /3000`), and C (arbitrary signed $\nu$ on $\mathbb{Z}$: `/2000, /3000`), under both strict ($<$) and non-strict ($\le$) acceptance.

## Verification

Promoted zero-float exact rational verifier: `.venv/bin/python -B -W error -u targets/dietzfelbinger-0802.2852-blind-unimodal/verify.py` (exit `0`, exact copy of `notes/n3-atk-12-verify.py`, no prior top-level `verify.py`, stdlib-only `['fractions', 'math', 'sys']`, `845` lines, `fconsts=0, fnames=0`):

```text
CHECK 1 PASS: Lemma 4.1 elementary bounds, Lemma 4.2 constants, series sum = 18
CHECK 2 PASS: DRWW (0802.2852) eq. (30) and T^(A) = 2 T^(B) exact for n = 1..7
CHECK 3 PASS: exhaustive strict unimodal n=1..6 (1004 instance-pairs), min T(U)/psi(U) >= 0.439027, max Delta(U) <= 3.336475 (bound 912)
CHECK 4 PASS: exhaustive unimodal-with-ties n=1..5 (940 x 2 acceptance modes), strict min_ratio >= 0.439027 max_Delta <= 2.784983, non-strict min_ratio >= 0.439027 max_Delta <= 3.267118 (bound 916)
CHECK 5 PASS: explicit tie/2-cycle transitions and non-strict T^(A) = 2 T^(B)
CHECK 6 PASS: 25 deterministic exact instances n=8..16 (both < and <=)
CHECK 7 PASS: Lemma 4.2 large-s exact inequalities for s in {405, 406, 10^3, 10^4, 10^6, 10^12}
ALL CHECKS PASSED
```

## Non-Claims & Open-Scope Residuals

- Constants are not optimized; weakly unimodal functions with adjacent flat plateaus $f(x) = f(x+1)$ and adaptive strategies are outside scope.
- Gate 3 residuals (not bypassed): paywalled closed VoRs of *CPC* 2010 (`10.1017/S0963548309990599`), *Algorithmica* 2011 (`10.1007/s00453-009-9352-x`), and *STOC* 2009 (`10.1145/1536414.1536494`) unread in full (secondary `.src` citations confirm scope); `S2 ARXIV:0802.2852` / `CR ALG11` `429`; `OA cites` not retried; older `OCv2` bodies unread; `GH 401`, `DBLP`/`zbMATH` not bypassed.
- Internally audited written proof (`audit-1` editorial nits `N1–N4` in [`AUDIT.md`](AUDIT.md)); not external peer review and not formalized in Lean 4.
