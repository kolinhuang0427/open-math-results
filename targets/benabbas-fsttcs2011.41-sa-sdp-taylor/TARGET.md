---
slug: benabbas-fsttcs2011.41-sa-sdp-taylor
status: reported
owner: scout-1
created: 2026-12-24
updated: 2026-12-25
source: doi:10.4230/LIPIcs.FSTTCS.2011.41
venue: LIPIcs (FSTTCS 2011, Vol. 13, pp. 41-54, CC-BY-NC-ND 3.0)
authors: Siavosh Benabbas, Siu On Chan, Konstantinos Georgiou, Avner Magen
title: Tight Gaps for Vertex Cover in the Sherali-Adams SDP Hierarchy
year: 2011
verdict: answered-yes
---

# Nonnegative Taylor Expansion of $D_\zeta(x)$ for Arbitrary Even $t$ (Conjecture 5.12)

## Problem Statement (Verbatim, §5.3 p. 52)

> **Conjecture 5.12.** Set $t$ be any even integer and $\rho^2 \in [\zeta, \zeta + \zeta^3]$. Then for sufficiently small $\zeta$, the function $D_\zeta(x)$ as it reads in Lemma 5.10 has Taylor expansion with nonnegative coefficients.

From Lemma 5.10 (p. 52), with $\kappa_\zeta(x) = \zeta + (1 - \zeta)x$:
$$D_\zeta(x) := -(\arccos(\kappa_\zeta(x)))'\left(1 - \frac{2\rho^2}{1 + \kappa_\zeta(x)}\right)^{t/2} = \frac{1 - \zeta}{\sqrt{1 - \kappa_\zeta(x)^2}}\left(1 - \frac{2\rho^2}{1 + \kappa_\zeta(x)}\right)^{t/2}.$$

(Context: $t \ge 0$ is an even integer parameterizing the level-$(t+2)$ Sherali–Adams SDP relaxation of Vertex Cover. By Theorem 5.13 of the same paper, Conjecture 5.12 implies a $2 - \varepsilon$ integrality gap for every constant level $t$ and every $\varepsilon > 0$.)

## Source & License

- **Paper:** S. Benabbas, S. O. Chan, K. Georgiou, A. Magen, *Tight Gaps for Vertex Cover in the Sherali-Adams SDP Hierarchy*, *FSTTCS 2011*, *LIPIcs* Vol. 13, pp. 41–54.
- **DOI:** `10.4230/LIPIcs.FSTTCS.2011.41` (15.0 years old; pure-OA *LIPIcs*, `CC-BY-NC-ND 3.0`; ECCC TR10-169 preprint; no paywalled journal extension found).

## Result (`answered-yes`)

**Proved in full generality** for every even integer $t = 2s \ge 0$ and every $\rho^2 \in [\zeta, \zeta + \zeta^3]$, with an explicit threshold $\zeta_0(s) = \min\!\big(\tfrac{1}{4}, \sqrt{c_s / (2 C_s)}\big)$ such that for every $\zeta \in (0, \zeta_0(s))$, **every** Taylor coefficient $[x^n] D_\zeta(x)$ ($n \ge 0$) is strictly positive.

### Proof Overview

1. **Exact Mehler–Hermite integral formula (endpoint $\rho^2 = \zeta$):** Writing $r = \frac{1-\zeta}{1+\zeta}$, $\delta = 1 - r = \frac{2\zeta}{1+\zeta}$, and $q = \sqrt{\delta/2} = \sqrt{\frac{\zeta}{1+\zeta}}$, we combine the Laplace transform of Laguerre polynomials, Kummer's transformation, the cosine integral of $e^{-\delta u} L_k^{(-1/2)}(\delta u)$, and Mehler's formula to obtain
   $$a_n^{(k)}(\zeta) := [x^n]\!\left((1-x)^{-1/2}(1+rx)^{-1/2}\!\left(1-\frac{\delta}{1+rx}\right)^k\right) = \frac{\sqrt{\pi}\, r^k}{M_k} \int_0^\infty w^{2k} e^{-(1-q^2)w^2}\,\psi_n(qw)^2\,dw \ge 0,$$
   where $\psi_n$ are the $L^2$-normalized Hermite functions and $M_k = \frac{\Gamma(k+1/2)}{2}$. (In particular, at $\rho^2 = \zeta$, all Taylor coefficients are strictly positive for all $t \ge 0$ and all $\zeta \in (0, 1)$.)
2. **Self-contained Sonin-energy bounds on $\psi_n$:** Using $F(y) = (2n+1-y^2)\psi_n(y)^2 + \psi_n'(y)^2$ (decreasing) and $E(y) = \psi_n(y)^2 + \psi_n'(y)^2/(2n+1-y^2)$ (increasing) on $[0, \sqrt{n}]$, together with elementary Wallis bounds and $\|\psi_n\|_{L^2(\mathbb{R})} = 1$, we establish:
   - $0 \le a_n^{(k)}(\zeta) \le A_k (n+1)^{-1/2}$ for all $n, k \ge 0$;
   - $a_n^{(s)}(\zeta) \ge c_s (n+1)^{-1/2}$ for $n+1 \ge 64/q^2$, and $a_n^{(s)}(\zeta) \ge c_s \zeta (n+1)^{1/2}$ for $n+1 < 64/q^2$.
3. **Perturbation bound for $\rho^2 \in [\zeta, \zeta + \zeta^3]$:** Expanding $\left(1 - \frac{\delta + \eta}{1+rx}\right)^s$ in powers of $\eta = \frac{2(\rho^2-\zeta)}{1+\zeta} \le \zeta^2 \delta$, the error term $E_n$ satisfies $|E_n| \le C_s \zeta^3 (n+1)^{1/2}$ for $n+1 < 64/q^2$ and $|E_n| \le C_s \zeta^2 (n+1)^{-1/2}$ for $n+1 \ge 64/q^2$, yielding $a_n^{(s)}(\zeta) + E_n \ge \tfrac{1}{2} a_n^{(s)}(\zeta) > 0$ for all $n \ge 0$ whenever $0 < \zeta < \zeta_0(s)$.

## Files

- `PROOF.md` — Complete self-contained proof (including a self-contained derivation of Mehler's formula, Kummer's cosine integral, Wallis inequalities, Sonin bounds, and perturbation estimate).
- `verify.py` — Zero-float Python 3.9 exact-rational (`Fraction`/integer) verifier with AST self-audit checking:
  - exact Laguerre-square / Mehler polynomial identity $P_n(\lambda) = \frac{1}{2^n n!} H_n(\sqrt{\lambda/2})^2$ for $n = 0..18$;
  - exact rational match between $a_n^{(k)}(\zeta)$ Taylor series and the Hermite–Gaussian moments $\frac{r^k}{M_k} \int_0^\infty w^{2k} e^{-w^2} \frac{H_n(qw)^2}{2^n n!}\,dw$ (pure rational arithmetic via $(k+\tfrac{1}{2})_j$!);
  - exact Wallis bounds $\frac{1}{4m+1} \le W_m^2 \le \frac{1}{2m+1}$ for $m = 0..200$;
  - exact positivity of $[x^n] D_\zeta(x)$ for $t \in \{0, 2, 4, 6, 8, 10\}$, $\rho^2 \in \{\zeta, \zeta + \zeta^3\}$, small rational $\zeta$, up to $n = 35$;
  - explicit threshold inequalities for $A_k, c_s, C_s, \zeta_0(s)$ and elementary calculus inequalities used in the proof.
