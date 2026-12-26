---
slug: guo-jair3810-groves-continuous-undom
status: reported
outcome: disproved
owner: scout-3
updated: 2026-12-26T12:10:00Z
title: "Collective vs. individual undominance for continuous non-deficit Groves mechanisms on smoothly connected type spaces"
source: "Mingyu Guo, Evangelos Markakis, Krzysztof R. Apt, and Vincent Conitzer, Undominated Groves Mechanisms, Journal of Artificial Intelligence Research 46 (2013), pp. 129-163, Section 7 (p. 160)"
identifiers: ["doi:10.1613/jair.3810", "jair:10798", "arxiv:1203.1809v2"]
vor_url: "https://jair.org/index.php/jair/article/view/10798"
pdf_url: "https://jair.org/index.php/jair/article/download/10798/25777"
primary_sha256: "84cc319fc3b1637f598ed9e0ff93cc82c458fd4fefdd6828cb59b86a398e6eca"
---

# Separation of Collective and Individual Undominance for Continuous Groves Mechanisms

## Problem Statement

Source: Mingyu Guo, Evangelos Markakis, Krzysztof R. Apt, and Vincent Conitzer, *Undominated Groves Mechanisms*, *Journal of Artificial Intelligence Research* **46** (2013), pp. 129–163 (`Submitted 09/12; published 01/13`; `doi:10.1613/jair.3810`, canonical VoR PDF `339,867` B / `35` pp., SHA-256 `84cc319fc3b1637f598ed9e0ff93cc82c458fd4fefdd6828cb59b86a398e6eca`).

Verbatim open problem in Section 7 (p. 160, bullet 1):

> "We provided in Section 4.2 two examples showing that collective undominance is strictly stronger than individual undominance. One example involves a discrete type space, while the other example involves discontinuous redistribution functions. It remains to be seen whether the two definitions of undominance coincide when the type space is smoothly connected and the redistribution functions are continuous."

## Result

**NO (Disproved by an elementary 3-agent counterexample).** Full proof is in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md):

Consider $n = 3$ agents with finite outcome space $D = \{0, 1\}$, compact type spaces $\Theta_i = [0, 1]$, and linear utilities $v_i(d, \theta_i) = d \theta_i$ (so each valuation space $\mathcal{V}_i = \{d \mapsto d\theta_i : \theta_i \in [0, 1]\} \subseteq \mathbb{R}^2$ is a compact convex line segment, **$C^\infty$ smoothly connected** in the exact sense of Holmström 1979, ensuring Groves uniqueness). The rule $f(\theta) = 1$ is efficient (uniquely so for $\theta \neq (0, 0, 0)$), and $\mathrm{VCG}_i(\theta) = 0$ identically for all $i \in \{1, 2, 3\}$ and $\theta \in [0, 1]^3$.

Define two anonymous, continuous, non-deficit Groves mechanisms via their redistribution functions $r_i(\theta_{-i}) = r(\theta_{-i})$ (so $t_i(\theta) = -r(\theta_{-i})$):
- $r(a, b) = 1 - \bigl|6|a - b| - 3\bigr|$ (continuous, symmetric, piecewise-linear, $6$-Lipschitz in $\ell_1$ / $6\sqrt{2}$-Lipschitz in $\ell_2$ on $[0, 1]^2$), and
- $r'(a, b) = 0$ (the VCG mechanism, $C^\infty$ and anonymous).

Then:
1. $r$ is **non-deficit** on all of $[0, 1]^3$ (since $\sum_{i=1}^3 t_i(\theta) = h(u) + h(v) + h(u+v) \ge 0$ for $h(t) = |6t - 3| - 1$ and sorted gaps $u = x - y \ge 0$, $v = y - z \ge 0$ with $u + v \le 1$).
2. $r$ is **individually undominated** among **all** non-deficit Groves mechanisms (even discontinuous or asymmetric ones): for every $(a, b) \in [0, 1]^2$ there exists $t^* \in [0, 1]$ with $r(a, b) + r(t^*, a) + r(t^*, b) = 0$.
3. $r'$ (VCG) strictly **collectively dominates** $r$ (with gap $3h(0) = 6 > 0$ at $\theta = (0, 0, 0)$), yet does **not** individually dominate $r$ (since $r(0, \frac{1}{2}) = 1 > 0 = r'(0, \frac{1}{2})$).

Remarks in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) also note (1) a 1-D facility-location variant ($D = [0, 1]$, $v_i(d, \theta_i) = -|d - \theta_i|$, which gives a non-constant uniquely efficient rule $f(\theta) = \mathrm{median}(\theta)$ with $\mathrm{VCG}_i \equiv 0$, though its single-peaked valuation domain is *not* Holmström smoothly connected), (2) a boundaryless $C^1$ Holmström-smoothly-connected variant ($D = \{0, 1\}$, $\Theta_i = \mathbb{R}$, $v_i(d, \theta_i) = d \sigma(\theta_i)$ with $\sigma(t) = \frac{1}{2} + \frac{t}{2(1 + |t|)}$), and (3) the proof that $n = 2$ never separates the two notions.

## Verification

Command: `.venv/bin/python -B -W error -u targets/guo-jair3810-groves-continuous-undom/verify.py` (exit `0`, zero floats/divisions, pure integer `+`/`-`/`*` with AST self-audit):

```text
AST_SELF_AUDIT=PASS nodes=3242
SYMBOLIC_NONNEG_OK regions=4
SYMBOLIC_TIGHT_OK subcases=3
GRIDS_OK scales=[2, 4, 6, 12, 20] checked_profiles=11953 checked_pairs=693
REMARKS_AND_N2_OK checks=3676
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Internal proof and exact finite/symbolic verification only; this work is not externally peer-reviewed and is not formalized in Lean 4.
- In Theorem 1's binary-outcome Holmström-smoothly-connected domain ($D = \{0, 1\}$, $v_i(d, \theta_i) = d\theta_i$), the efficient choice rule $f(\theta) = 1$ is constant (on $[0, 1]^3 \setminus \{(0,0,0)\}$, and identically if $f(0,0,0) = 1$; setting $f(0,0,0) = 0$ also keeps $\mathrm{VCG}_i \equiv 0$). Remark 1 gives a non-constant uniquely efficient rule via 1-D facility location, explicitly noting that its valuation space is *not* smoothly connected in Holmström's sense.
- The counterexample constructs a non-deficit (not pay-only) piecewise-linear continuous redistribution function $r$ (taking negative values down to $-2$). It does **not** settle whether individual and collective undominance coincide when additionally restricted to (a) pay-only ($t_i \ge 0$) mechanisms, (b) single-item or multi-unit auctions specifically, (c) Holmström-smoothly-connected domains with *non-constant* efficient rule $f$ (or non-identically-zero $\mathrm{VCG}$), or (d) $C^1$/$C^\infty$ redistribution functions.
