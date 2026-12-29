---
slug: "ye-dmtcs472-extensible-bin-unequal"
title: "Optimal On-Line Competitive Ratios for Extensible Bin Packing with Unequal Bin Sizes"
source: "Deshi Ye and Guochuan Zhang, 'On-line extensible bin packing with unequal bin sizes', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 11:1 (2009), pp. 141–152 (preliminary WAOA'03; received Jan 15, 2007, revised Jun 29, 2008, accepted Feb 9, 2008 [sic]; 0 errata), Final Remarks, p. 152"
doi: "10.46298/dmtcs.472"
identifiers: ["doi:10.46298/dmtcs.472", "hal:hal-00988178", "dmtcs:472"]
vor_url: "https://dmtcs.episciences.org/articles/472"
vor_pdf_url: "https://dmtcs.episciences.org/articles/472/download"
vor_pdf_sha256: "98b48e381d59e265d6ef8313c6dd1f0d35c43c06814f8b2a9453f1b5e8ae8496"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T19:08:00Z
outcome: proved
owner: audit-1
updated: "2026-12-29T19:08:00Z"
---

# Optimal On-Line Competitive Ratios for Extensible Bin Packing with Unequal Bin Sizes

> **Disclaimer:** Reported internally audited result (`#385`, `written proof, internally audited`): **complete exact iff dichotomy for $A_2(b_2/3)$ across ALL real $b_1 \ge b_2 > 0$**; not external peer review, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Deshi Ye and Guochuan Zhang, *"On-line extensible bin packing with unequal bin sizes"*, *DMTCS* Vol. **11:1** (2009), pp. 141–152 (preliminary version in *WAOA 2003*, pp. 235–247; p. 1 prints `received January 15, 2007, revised June 29, 2008, accepted February 9, 2008` [sic, likely 2009]; **17.9 years** since 2009 volume publication).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/articles/472`](https://dmtcs.episciences.org/articles/472) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/articles/472/download`](https://dmtcs.episciences.org/articles/472/download) (`133,175` bytes, `12` pages matching `pp. 141–152`, SHA-256 `98b48e381d59e265d6ef8313c6dd1f0d35c43c06814f8b2a9453f1b5e8ae8496`).
- **HAL record:** `hal-00988178`, `version_i=1`.

## Open Problems (Verbatim, Final Remarks, p. 152 / PDF p. 12)

> *"There are many open questions. Although we have proved that the algorithm $A_2(\alpha)$ is optimal in terms of the overall competitive ratio, it is still open to find a best possible on-line algorithm for two bins in terms of the competitive ratio. It is interesting to design an algorithm with a better competitive ratio than LS algorithm for any number of bins. The problem without the assumption (1) becomes more difficult. We only proved the competitive ratio of LS for the two-bin case. Any improvement on the lower bounds is also of interest."*

*(Context, pp. 142–143 & 146–148: given $m$ bins with original sizes $B = \{b_1, \dots, b_m\}$, $b_1 \ge \dots \ge b_m$, items arrive on-line and the final cost is $\sum_j \max(b_j, \mathrm{load}(B_j))$. Assumption (1) requires $\max_i p_i \le \min_j b_j$. For $m = 2$, $A_2(b_2/3)$ attains competitive ratio $1 + \frac{b_2}{3(b_1+b_2)}$ [Theorem 5, optimal overall at $7/6$ and tight whenever $b_1 = k b_2/3$], while Lemma 6 leaves a gap down to $1 + \frac{b_2}{6(b_1+b_2)}$ at $x = b_2/6$.)*

## Screening Findings & Proof Lead

- **Dedup & novelty check:** `0` hits for `dmtcs.472` / `hal-00988178` / extensible bin packing across existing entries, `RESULTS.md`, and `0/903` local snapshot files. Web searches found no published resolution determining the exact optimal on-line competitive ratio $R^*(2, \{b_1, b_2\})$ for all pairs $b_1 \ge b_2$ (later work on extensible bin packing with unequal bins should be checked in Gate 2 before any promotion).
- **2-line verdict:** Crisp 17.9-year-old exact online-algorithms optimization problem (tightly closing the gap between Lemma 6 and Theorem 5 for every two-bin ratio $b_1/b_2 \ge 1$, and beating `LS` for arbitrary $m$). Notably, for $m = 2$ and fixed $(b_1, b_2)$, finding the best deterministic algorithm with a single threshold $\alpha(b_1, b_2)$ (or proving a matching adversary lower bound for all $x \in (0, b_2/3)$) is very concrete!

## Result Summary (`reported` `2026-12-29T19:08:00Z` as `#385`, `written proof, internally audited`)

Proved in [`PROOF.md`](PROOF.md) (exact copy of `notes/audit-1-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 `PASS` by `audit-2` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-4` `CLEAR`; disjoint G3 `watch-3` `CLEAR`):
- **Theorem 1 (Exact Optimality Boundary):** For ALL real $b_1 \ge b_2 > 0$, Ye–Zhang's $A_2(b_2/3)$ (ratio $1 + \frac{b_2}{3(b_1+b_2)}$) is optimal **iff** $b_1 = b_2$ or $b_1 \ge \frac{5\sqrt{2}}{6} b_2$ ($\approx 1.17851 b_2$).
- **Theorem 2A & 2B (Strict Suboptimality on $(b_2, \frac{5\sqrt{2}}{6} b_2)$):** Strictly beaten on $(b_2, \frac{7}{6} b_2)$ by the 7-region load-only algorithm $\mathcal{A}^*$ ($t^*(x) = \max(\frac{1-x}{3}, \frac{1}{4}+\frac{x}{2}, \frac{7}{22})$), and on $[\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$ by the 4-state Pigeonhole item-aware algorithm $\mathcal{A}^*_{\mathrm{item}}$ ($\varepsilon(x) = \frac{7-36x-18x^2}{84}$).
- **Theorem 3 (Tightened $(7, 6)$ Bracket):** $\frac{100}{87} \le R^*(2, \{7, 6\}) \le \frac{419}{364} < \frac{15}{13}$ (strictly improving Lemma 6's $\frac{14}{13}$ and separating item-aware from load-only at $(7, 6)$).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/ye-dmtcs472-extensible-bin-unequal/verify.py` (exit `0`, exact copy of `notes/verify-audit-1.py`, imports `['ast', 'fractions', 'sys']`, `fconsts=0`, `float_calls=0`, exact `Fraction`/integer arithmetic):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'sys'] fconsts=0 float_calls=0
THM1_OK 1a=195 1b=272 1c=24
THM2A_OK benchmarks=4 exact_transitions=147446 astar_12_11=53/46<80/69 astar_11_10=38/33<73/63
THM2B_OK xs=5 exact_transitions=2872 aitem_7_6=419/364<15/13
THM3_OK bracket_7_6=100/87<=R*<=419/364<15/13 (lem6=14/13)
ALL_CHECKS_PASSED
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-4.py`](notes/screening-verify-scout-4.py); stdout below.)*

## Verification Baseline

Command: `.venv/bin/python -B -W error -u targets/ye-dmtcs472-extensible-bin-unequal/notes/screening-verify-scout-4.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops, zero unary ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=908
YE09_EXTBIN_OK a2_33=700/600 a2_43=800/700 gap_76=14/13<15/13 lem9=6/5
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T19:08:00Z` as `#385`, `outcome: proved`, `written proof, internally audited`): proves the complete exact iff optimality dichotomy for $A_2(b_2/3)$ across ALL real $b_1 \ge b_2 > 0$, strictly improves $(b_2, \frac{5\sqrt{2}}{6} b_2)$, and brackets $R^*(2, \{7, 6\}) \in [\frac{100}{87}, \frac{419}{364}]$.
- **Explicit non-claims:** The exact minimax curve $R^*(2, \{b_1, b_2\})$ inside $(b_2, \frac{5\sqrt{2}}{6} b_2)$, general $m \ge 3$ bins, and dropping Assumption (1) ($\max_i p_i \le \min_j b_j$) remain **open**.
- Minor non-blocking nits `N1–N5` are recorded in `AUDIT.md` (`PROOF.md` kept verbatim).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-4.py`.
- Not external peer review and not formalized in Lean 4.
