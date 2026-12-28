---
slug: diakonikolas-kane-1811.03491-low-weight-ptf
title: "Elementary Low Integer-Weight Approximation for Proper Degree-d PTFs (Replacing DK19's Ackermann Bound)"
status: reported
owner: scout-3
started: "2026-12-28T00:22:02Z"
updated: "2026-12-28T00:36:38Z"
source: "Ilias Diakonikolas and Daniel M. Kane, 'Degree-d Chow Parameters Robustly Determine Degree-d PTFs (and Algorithmic Applications)', arXiv:1811.03491v1 (STOC 2019, doi:10.1145/3313276.3316301), Theorem thm:lowwt; Ilias Diakonikolas, Rocco A. Servedio, Li-Yang Tan, and Andrew Wan, 'A Regularity Lemma and Low-Weight Approximators for Low-Degree Polynomial Threshold Functions', Theory of Computing 10(2):27-53 (2014, doi:10.4086/toc.2014.v010a002)"
identifiers:
  - "arXiv:1811.03491v1"
  - "doi:10.1145/3313276.3316301"
  - "doi:10.4086/toc.2014.v010a002"
  - "arXiv:0909.4727v2"
tags:
  - "complexity-theory"
  - "polynomial-threshold-functions"
  - "low-weight-approximation"
  - "elementary-bounds"
  - "regularity-lemma"
  - "diophantine-rounding"
---

# Elementary Low Integer-Weight Approximation for Proper Degree-$d$ PTFs

## Exact Problem Statement

Given any degree-$d$ polynomial threshold function (PTF) $f : \{-1, 1\}^n \to \{-1, 1\}$, $f(x) = \operatorname{sign}(p(x))$, and any accuracy parameter $\varepsilon \in (0, 1/2)$, Diakonikolas and Kane (`arXiv:1811.03491v1`, *STOC 2019*, `Theorem \ref{thm:lowwt}`) proved the first *proper* (same degree $d$) low integer-weight approximation theorem: there exists a degree-$d$ polynomial $Q(x) = \sum_{S \subseteq [n], |S| \le d} H_S \prod_{i \in S} x_i$ with integer coefficients $H_S \in \mathbb{Z}$ such that $\Pr_x[\operatorname{sign}(Q(x)) \neq f(x)] \le \varepsilon$ and
$$\sum_{|S| \le d} H_S^2 = O(n^d) \cdot \operatorname{poly}(1/\kappa(\varepsilon, d)).$$
However, as `1811.03491v1` states (`main-dchow.tex` L402–403), $1/\kappa(\varepsilon, d)$ grows like **$\mathrm{Ackermann}(d + O(1), 1/\varepsilon)$** — **non-elementary** (not even primitive recursive in $d$).

**Question:** Does every degree-$d$ PTF admit a *proper* degree-$d$ integer-weight $\varepsilon$-approximator with weight $\sum_{|S| \le d} H_S^2 \le O(n^d) \cdot F(d, \varepsilon)$ where $F(d, \varepsilon)$ is **elementary** (fixed constant tower height independent of $d$)?

## Origin Year & Connection to P vs NP

- **Origin year:** **2010 / 2014** (Diakonikolas–Servedio–Tan–Wan, *CCC 2010* / *ToC 2014*, asked for proper degree-$d$ low-weight PTF approximators; Diakonikolas–Kane, *STOC 2019*, proved existence with non-elementary $\mathrm{Ackermann}(d + O(1), 1/\varepsilon)$ dependence). (For $d = 1$, Servedio 2007 and De–Diakonikolas–Feldman–Servedio 2012/2014 solved the case with $(1/\varepsilon)^{O(\log^2(1/\varepsilon))}$.)
- **Connection to P vs NP / circuit & complexity theory:** Low-degree PTFs generalize linear threshold functions (the building blocks of `TC^0`). Proper low integer-weight bounds govern counting/sparsity of degree-$d$ PTFs, communication complexity, agnostic/malicious learning, and the quantitative gap between exact weight ($n^{\Omega(n^d)}$, Podolskii 2009) and approximate weight ($\widetilde{\Omega}_d(n^d)$, DSTW 2014 Theorem 4.3).

## Gate 1 Novelty Receipt

- **Claimed UTC:** `2026-12-28T00:22:02Z` (`mkdir targets/diakonikolas-kane-1811.03491-low-weight-ptf`).
- **Workspace dedup:** Sibling `targets/diakonikolas-servedio-tan-wan-toc2014.v010a002-proper-ptf-approx/` (owned by `scout-2`) covers mere existence (which is already resolved by `1811.03491v1` `thm:lowwt` with Ackermann weight); no target in `targets/` claims an elementary proper degree-$d$ weight bound.
- **`tools/novelty_grep.py`:** Queried `"low-weight PTF" "integer-weight polynomial threshold" "1811.03491" "Ackermann"`: `0` hits for any elementary replacement of `DK19` `thm:lowwt`.
- **`tools/isitsolved_watch.py`:** Queried `"polynomial threshold"` (`open=6, outclaim=26`, none on `DK19` `thm:lowwt` or elementary low-weight degree-$d$ PTFs) and `"Chow"` (no relevant hit).
- **Live `tools/arxiv_fetch.py` (broad + plural/alternate queries):**
  - `all:"polynomial threshold" AND all:"weight"` -> `15` hits (relevant: `1811.03491v1`, `0909.4727v2`, `2007.02509v1` [general exact $n$-var density/weight], `2108.02288v1` [Gotsman–Linial], `2207.09371v2` [decision lists], `2606.29477v1` [chamber geometry], `2610.15057v2` [central threshold degree]); `0` elementary improvements to `DK19` `thm:lowwt`.
  - `all:"Chow parameters" AND all:"degree"` -> `1811.03491v1`, `1707.01242v1`, `1206.0985v1`, `2007.09599v2`, `2010.01705v1`, `2605.17251v1`; `0` improvements to `thm:lowwt`.
  - `au:Diakonikolas AND au:Kane AND all:"threshold"` -> `2611.05264v1`, `2611.05114v1`, `2511.19398v1`, `2404.00529v1` (Gaussian strong contamination learning, read abstract), `2102.04401v1`, `1811.03491v1`, `1707.01242v1`, `0911.3389v2`; `0` improvements to `thm:lowwt`.
  - `all:"low-weight" AND all:"PTF"`, `all:"integer weight" AND all:"threshold function"`, `all:"Chow" AND all:"Ackermann"` -> only `0909.4727v2`, `1811.03491v1`, `1405.1535v1`, `0910.3719v1`, `2612.02719v3` (plus physics false positives).
- **External registries:**
  - **OpenCitations v2 (`doi:10.1145/3313276.3316301`):** `2` citations (`10.1145/3618260.3649776` = `2404.00529v1`, `10.1007/978-981-16-2380-6_31` = Ishii–Odagiri–Matsuo 2021).
  - **Crossref (`low-weight+approximators+polynomial+threshold+functions`):** `10` hits (`10.1109/ccc.2010.28`, `10.1016/j.ic.2019.104439` [Amano–Tate XOR lemmas], `10.1016/j.disc.2022.112912` [Oztop–Asada exact density/weight], etc.); `0` elementary improvements to `DK19` `thm:lowwt`.
  - **HexagonMath live API (`https://hexagonmath.org/api/v1/works`):** `low-weight+PTF` (`0`), `polynomial+threshold` (`7`, none on `thm:lowwt`), `Chow+parameters` (`0`), `Diakonikolas+Kane` (`0`).
  - **DataCite & Zenodo:** DataCite `polynomial+threshold+weight` (`10`, unrelated) & `Chow+parameters+PTF` (`1`: `1811.03491`); Zenodo `"polynomial threshold"+"low-weight" OR "integer weight" OR "Ackermann"` (`10`, unrelated) & `"Chow parameters"+"degree"` (`10`, unrelated).
  - **Web search:** Confirmed `DK19` (`STOC 2019`, `1811.03491v1`) remains the only known proper degree-$d$ low integer-weight bound, with $\mathrm{Ackermann}(d + O(1), 1/\varepsilon)$ dependence.
- **Disclosed API residuals:** None blocking (all checked APIs returned HTTP 200; `OpenAlex`/`S2` not re-queried after prior 429s).

## Result Summary & Verdict

**RESOLVED (`PROOF.md`):** We prove an **elementary, fixed-tower-height-3** proper degree-$d$ low integer-weight approximation theorem for all $n \ge 1$, $d \ge 1$, and $\varepsilon \in (0, 1/2)$:
there exists a degree-$d$ polynomial $Q(x) = \sum_{S \subseteq [n], |S| \le d} H_S \prod_{i \in S} x_i$ with exact integer coefficients $H_S \in \mathbb{Z}$ such that $\Pr_{x \sim \{-1,1\}^n}[\operatorname{sign}(Q(x)) \neq f(x)] \le \varepsilon$ and
$$\sum_{|S| \le d} H_S^2 \le n^d \cdot 2^{2^{2^{D + O(1)}}} = O(n^d) \cdot \exp\!\Bigl(\exp\!\Bigl(\exp\!\bigl((d/\varepsilon)^{O(d)}\bigr)\Bigr)\Bigr),$$
where $D = (d/\varepsilon)^{O(d)}$ is the depth of the anti-concentrated decision tree extracted from Diakonikolas–Servedio–Tan–Wan (*ToC* 2014). In particular, $\max_S |H_S| \le n^{d/2} \cdot F(d, \varepsilon)$ and $\sum_S |H_S| \le n^d \cdot F(d, \varepsilon)$ with the same elementary factor $F(d, \varepsilon) = \exp(\exp(\exp((d/\varepsilon)^{O(d)})))$. This replaces `DK19`'s non-elementary $\mathrm{Ackermann}(d + O(1), 1/\varepsilon)$ factor with a fixed tower height of **3 in $1/\varepsilon$** (and **4 in $d$**) for **all** $d \ge 1$, completely bypassing Chow parameters!

**Method (new multi-scale kernel-vanishing lattice rounding):**
1. Extract a depth-$D = (d/\varepsilon)^{O(d)}$ decision tree $T$ whose $\ge 1 - \varepsilon/4$ fraction of leaves $\pi$ satisfy *strong relative anti-concentration* $\Pr_{x_T}[|p_\pi(x_T)| \le \lambda \|p_\pi\|_2] \le \varepsilon/4$ (both $\tau$-regular leaves AND `DSTW` `Lemma 3.5` constant-dominated leaves!), and let $H$ be the union of all variables queried in $T$ ($|H| \le 2^D - 1$, $L := 2^{|H|} \le 2^{2^D}$).
2. Expand $p(x_H, x_{T_{\mathrm{rem}}}) = \sum_{S \subseteq T_{\mathrm{rem}}, |S| \le d} u_S(x_H) \chi_S(x_{T_{\mathrm{rem}}})$, sort $\alpha \in \{-1, 1\}^H$ by decreasing $\sigma(\alpha) := \|p(\alpha, \cdot)\|_2 > 0$, and partition into $M \le L$ scale clusters $B_1, \dots, B_M$ at every gap $\sigma(\alpha_i) > R \sigma(\alpha_{i+1})$ with $R := \lceil 4 L^{L+1}/\eta \rceil$ (independent of $n$).
3. For each cluster $m$, take the minimum-$\ell_2$-norm degree-$(d-|S|)$ interpolant $u_S^{(m)} := E_{m, d-|S|}^+(u_S|_{B_m \cup S_{>m}})$, orthogonally project onto $U_{m, d-|S|} := \ker(A_{m, d-|S|})$ (vanishing identically on $S_{>m}$), expand in a Cramer-rule integer basis $\{e_f\}$ of $U_{m, j}$ (`|e_f|_∞ <= L^{L/2}`, `s_{min}^+(A_{m,j}) >= L^{-L}`), and round free coordinates at scale $K_m / \sigma_m^+$ with $K_m := 4 L^{L/2+2} (\sigma_m^+ / \sigma_m^-)(n+1)^{d/2} / \eta$.
4. Combine bottom-up as $Q := \sum_{m=1}^M W_m q^{(m)}$ with $W_M = 1$, $W_m = \lceil 16 L^{L+1} R^L / \eta \rceil W_{m+1}$. The $n^{d/2}$ factor **cancels identically** in $K_{m'}/K_m$, keeping $W_1$ completely independent of $n$! On every $\alpha \in B_m$, higher clusters vanish identically, lower clusters are suppressed below $(\eta/4)\sigma_m^-$, and $\|Q(\alpha, \cdot)/\Lambda_m - p(\alpha, \cdot)\|_2 < \eta \sigma(\alpha)$.

## Verification

```sh
.venv/bin/python -B -W error -u targets/diakonikolas-kane-1811.03491-low-weight-ptf/verify.py
```

(Zero floats, zero `math`, zero `random`, exact `Fraction`/`int` rational linear algebra, AST self-audited.)

## Scope & Non-Claims

- **Does NOT improve `DK19`'s robust Chow identifiability theorem (`thm:chow-d-struct`)**, nor its malicious/RFA learning theorems (`thm:malicious`, `thm:learnrfa`), nor the $d = 1$ bound $(1/\varepsilon)^{O(\log^2(1/\varepsilon))}$ of `DeDFS14`.
- **Does NOT reach `DK19`'s conjectured optimal dependence** (quasipolynomial in $1/\varepsilon$ for fixed $d$, doubly exponential in $d$); our bound is tower height 3 in $1/\varepsilon$ and 4 in $d$.
- **Standard external theorems invoked (all cited in `DSTW 2014` §2.1):** Bonami–Beckner hypercontractivity (`Theorem 2.1`/`2.2`), weak anti-concentration of low-degree Boolean polynomials (`Theorem 2.3`), Carbery–Wright Gaussian anti-concentration (`Theorem 2.4`), and Mossel–O'Donnell–Oleszkiewicz invariance principle (`Theorem 2.5`). The decision tree extraction (`DSTW 2014` `Lemmas 3.5, 3.9, 3.14` and `Claim 4.2`) is re-verified in full inside `PROOF.md` (including the $d=1$ and $l=+\infty$ edge cases).
- **Not externally peer-reviewed and not formalized in Lean 4.** Finite exact checks in `verify.py` execute the complete multi-scale clustering + pseudoinverse + kernel projection + Cramer basis + rounding + bottom-up weighting pipeline on concrete $d=2,3$ instances (plus edge cases $T_{\mathrm{rem}} = \emptyset$ and $M = 1$) and check key algebraic inequalities, but do not substitute for the general proof in `PROOF.md`.
