---
slug: "schachinger-dmtcs281-trie-clt-irrational"
title: "Asymptotic Normality of Binary-Trie Additive Valuations with Irrational Log-Ratio and o(sqrt(N)) Toll"
source: "Werner Schachinger, 'Asymptotic normality of recursive algorithms via martingale difference arrays', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 4 (2001), pp. 363–398 (received Apr 10, 2000, accepted Dec 27, 2001; 0 errata), Section 5 (Conclusion), Open problem, pp. 391–392"
doi: "10.46298/dmtcs.281"
identifiers: ["doi:10.46298/dmtcs.281", "hal:hal-00958968", "dmtcs:281"]
vor_url: "https://dmtcs.episciences.org/281"
vor_pdf_url: "https://dmtcs.episciences.org/281/pdf"
vor_pdf_sha256: "cc1b10771bad0b6ce4b80d0c72dca6baa35a323f1f59aeffe1b7d51c9ed59f31"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T22:23:57Z
outcome: proved
owner: scout-4
updated: "2026-12-29T22:23:57Z"
---

# Asymptotic Normality of Binary-Trie Additive Valuations with Irrational Log-Ratio and $o(\sqrt{N})$ Toll

> **Disclaimer (updated `2026-12-29T22:23:57Z`):** **SECTION 5 OPEN PROBLEM RESOLVED: YES (#406, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Companion `verify.py` verifies exact discrete algebraic identities, NOT analytic limits. Not externally peer reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Werner Schachinger, *"Asymptotic normality of recursive algorithms via martingale difference arrays"*, *DMTCS* Vol. **4** (2001), pp. 363–398 (`received Apr 10, 2000, accepted Dec 27, 2001`, **25.0 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/281`](https://dmtcs.episciences.org/281) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/281/pdf`](https://dmtcs.episciences.org/281/pdf) (`294,114` bytes, `36` pages matching published `pp. 363–398`, SHA-256 `cc1b10771bad0b6ce4b80d0c72dca6baa35a323f1f59aeffe1b7d51c9ed59f31`).
- **HAL record:** `hal-00958968`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Problem (Verbatim, Section 5, pp. 391–392 / PDF pp. 29–30)

> *"Open problem Let a sequence of random variables $(L_N)_{N \ge 0}$ satisfy $L_0 = L_1 = 0$, and for $N \ge 2$*
> $$L_N \stackrel{D}{=} L_k + \bar{L}_{N-k} + r_N,$$
> *where $k \sim B(N, p)$, $L_k \stackrel{D}{=} \bar{L}_k$ for $k \ge 0$, and $L_k, \bar{L}_{N-k}$ are independent, conditional on $k$, and $(r_N)_{N \ge 2}$ is a sequence of real numbers.*
>
> *Is it true that $\frac{L_N - \mathbb{E} L_N}{\sqrt{\operatorname{Var} L_N}} \xrightarrow{D} \mathcal{N}(0, 1)$ holds, if $r_N = o(\sqrt{N})$ and $\frac{\ln p}{\ln(1-p)} \notin \mathbb{Q}$?"*

*(Context, p. 392: from Corollary 1 and Example 2, asymptotic normality is known under $\{r_N = o(\sqrt{N}),\, \ln p / \ln(1-p) \in \mathbb{Q}\}$ and under $\{r_N = o(N/\ln N),\, \ln p / \ln(1-p) \notin \mathbb{Q}\}$, and fails under $r_N = O(\sqrt{N})$ at $p = 1/2$. Implicitly assumes $p \in (0, 1)$ and the non-degenerate case $\operatorname{Var} L_N > 0$, i.e., $r_N$ is not identically of the form (26) on p. 374 giving $L_N = cN + d$ and $\operatorname{Var} L_N \equiv 0$.)*

## Screening Findings & Obstruction

- **Dedup & novelty check:** `0` hits for `dmtcs.281` / `hal-00958968` / Schachinger across `targets/*/TARGET.md`, `INDEX.md`, `RESULTS.md`, `isitsolved.com`, and all `893` local `watch/snapshots/` files. Web searches found no published resolution of removing the $o(N/\ln N)$ restriction down to $o(\sqrt{N})$ when $\ln p / \ln(1-p) \notin \mathbb{Q}$ (later work by Neininger–Rüschendorf, Fuchs–Hwang–Zachary, and Schachinger should still be checked in Gate 2 before any promotion).
- **2-line verdict:** Crisp 25.0-year-old exact probability / analysis-of-algorithms CLT question for recursive divide-and-conquer / binary-trie valuations. Main obstruction is the Poisson-generating-function estimate (Proposition 2, p. 375) when $\ln p / \ln(1-p) \notin \mathbb{Q}$: the rational case uses periodicity along $\mathbb{Z} \ln p + \mathbb{Z} \ln(1-p)$, whereas the irrational case hits non-periodic oscillations where Schachinger's Example 2 construction (p. 384) stops at $r_N = O(\sqrt{N})$ (and $r_N = (-1)^N N / \ln N$ yields unbounded $G(N) = \Theta(\ln \ln N)$).

## Result Summary (`reported` `2026-12-29T22:23:57Z` as `#406`, `written proof, internally audited`)

Complete affirmative resolution (**YES**) of the **§5 Open problem** (*DMTCS* Vol. **4**, 2001, pp. 391–392) in [`PROOF.md`](PROOF.md) (exact copy of `notes/scout-4-attack.md`, kept verbatim after R1 PASS; promoted [`verify.py`](verify.py) exit `0` — checks exact discrete algebraic identities only, NOT analytic limits; original screening baseline archived at `notes/screening-verify-scout-4.py` `a9c5c69e…`; cross-model blind `audit-1` **R1 PASS** with `0` blocking / `5` minor non-blocking nits `N1`–`N5` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- **Theorem:** For all $p \in (0, 1)$ with $\frac{\ln p}{\ln(1-p)} \notin \mathbb{Q}$ (in fact all $p \in (0, 1)$) and all non-zero $(r_N)_{N \ge 2}$ with $r_N = o(\sqrt{N})$, $\frac{L_N - \mathbb{E} L_N}{\sqrt{\operatorname{Var} L_N}} \xrightarrow{D} \mathcal{N}(0, 1)$, proved via Lemmas A–E (Claim A0 SBP identity, smoothness & depoissonization of $A(t) = o(\sqrt{\ln t})$, discrete Taylor linearization, Vandermonde double-convolution bounds, `(No2)` $w_N = o(v_N^2)$, and $L^1$-`(\Lambda)`) plus a self-contained nonclassical martingale CLT.

## Verification

Promoted command: `.venv/bin/python -B -W error -u targets/schachinger-dmtcs281-trie-clt-irrational/verify.py` (exit `0`, imports `['ast', 'sys']`, `496` lines, `4,330` AST nodes, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `fconsts=0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=4330
SCHACHINGER01_PROOF_IDS_OK vand=147 sg=42 sbp=24 nu=162 mom_nmax=6
ALL_CHECKS_PASSED
```

*(Checks exact zero-float discrete algebraic identities and denominator-cleared moment recurrences, **not** the analytic limits. Original screening baseline preserved at `notes/screening-verify-scout-4.py`.)*

## Scope and Non-Claims

- Analytic probability proof of the §5 Open problem (all $p \in (0, 1)$ and all non-zero $r_N = o(\sqrt{N})$); `PROOF.md` is kept verbatim with `audit-1` minor non-blocking nits `N1`–`N5` logged in [`AUDIT.md`](AUDIT.md).
- `verify.py` checks exact discrete algebraic identities only, not analytic limits.
- Novelty residuals (`OA filter`/`CR`/`S2` `429`, `arXiv "dmtcs.281"` & `DC 2/2` TO, broad `ZN 395`, Project Euclid `NR04` non-PDF, unread bodies, `GH code 401`, `DBLP`/`zbMATH` not bypassed) are disclosed in [`AUDIT.md`](AUDIT.md).
- This is an internally audited proof, not external peer review, and not formalized in Lean 4.
