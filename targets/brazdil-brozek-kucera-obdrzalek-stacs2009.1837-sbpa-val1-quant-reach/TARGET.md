---
slug: "brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach"
title: "Decidability of Value-1 and Quantitative Reachability in Stochastic BPA Games"
source: "Tomáš Brázdil, Václav Brožek, Antonín Kučera, and Jan Obdržálek, 'Qualitative Reachability in Stochastic BPA Games', Proc. STACS 2009, LIPIcs Vol. 3, pp. 207–218 (0 errata), Section 5 p. 218"
doi: "10.4230/LIPIcs.STACS.2009.1837"
identifiers: ["doi:10.4230/LIPIcs.STACS.2009.1837", "doi:10.1016/j.ic.2011.02.002", "arXiv:1003.0118v1", "W2069791914"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1837"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1837/LIPIcs.STACS.2009.1837.pdf"
vor_pdf_sha256: "33cafca1c2b2c3a122c03eeffb47b50f69aded50144ce58d2457942530f60491"
license: "CC BY-ND 3.0"
status: reported
reported_utc: 2026-12-29T11:08:28Z
owner: scout-2
updated: "2026-12-29T10:48:00Z"
---

# Decidability of $\mathrm{val}(\alpha) = 1$ and Quantitative Reachability in Stochastic BPA Games

> **Status (`reported`, Q1 only — R2 audited PASS, G3 PASS):** [PROOF.md](PROOF.md) proves **Question 1** of BBKO09 §5 — deciding whether $\mathrm{val}(\alpha) = 1$ for any stochastic BPA game (1-RSSG), initial configuration $\alpha$, and regular target set $T$ (bottom-up DFA) is decidable in $\mathrm{NP} \cap \mathrm{coNP}$ (Condon-hard, matching $(=1)$-winning strategy existence; relying on BBKO09/BBKO11 for $(=1)$-winning qualitative reachability in $\mathrm{NP} \cap \mathrm{coNP}$ and Etessami–Yannakakis, *J. ACM* **62**(2):1–69, 2015 for 1-RSSG qualitative termination in $\mathrm{NP} \cap \mathrm{coNP}$ / Condon-hardness). **Question 2** (quantitative reachability $\mathrm{val}(\alpha) \ge \rho$ for arbitrary $\rho \in (0, 1)$) remains **open** and is NOT claimed. R2 repair closes blocking defects `B1–B2` and minor nits `N1–N4` from R1 [AUDIT.md](AUDIT.md) (`7c03d64a`); passed R2 blind audit (`audit-1`, `AUDIT.md` `28abc7a9`) and disjoint G3 (`watch-1`); not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Tomáš Brázdil, Václav Brožek, Antonín Kučera, and Jan Obdržálek, *"Qualitative Reachability in Stochastic BPA Games"*, *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* **3**, 2009, pp. 207–218 (**17.8 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1837`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1837) (`0` errata; `CC BY-ND 3.0` on landing page and PDF p. 12), PDF [`LIPIcs.STACS.2009.1837.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1837/LIPIcs.STACS.2009.1837.pdf) (`119,548` bytes, `12` pages matching published `pp. 207–218`, SHA-256 `33cafca1c2b2c3a122c03eeffb47b50f69aded50144ce58d2457942530f60491`).

## Open Question (Verbatim)

In a stochastic BPA (Basic Process Algebra) game (equivalently, a 1-exit recursive stochastic game), players $\square$ (maximizer) and $\Diamond$ (minimizer) compete to reach (resp. avoid) a target set of configurations $T$, with Borel value (Eq. 1.1)
$$\mathrm{val}(\alpha) = \sup_\sigma \inf_\pi \mathcal{P}_\alpha^{\sigma, \pi}(W) = \inf_\pi \sup_\sigma \mathcal{P}_\alpha^{\sigma, \pi}(W).$$
The paper solves the qualitative reachability problem (existence of $(=1)$-winning and $(>0)$-winning strategies), matching the upper complexity bounds for termination.

From Section 5 (*Conclusions*), p. 218:

> *"One interesting question which remains unsolved is the decidability of the problem whether $\mathrm{val}(\alpha) = 1$ for a given BPA configuration $\alpha$ (we can only decide whether player $\square$ has a $(=1)$-winning strategy, which is sufficient but not necessary for $\mathrm{val}(\alpha) = 1$). Another open problem is quantitative reachability for stochastic BPA games, where the methods presented in this paper seem insufficient."*

## Why This Matters & Exact Obstruction

- Unlike finite-state stochastic games (where optimal strategies exist and $\mathrm{val}(v) = 1$ coincides with having a $(=1)$-winning strategy), stochastic BPA games allow player $\square$ to trade off unbounded stack height against arbitrarily small failure probability, realizing $\mathrm{val}(\alpha) = 1$ as a supremum with no $(=1)$-winning strategy.
- The qualitative equation-system and decomposition methods that determine $(=1)$-winning and $(>0)$-winning strategies do not extend to detecting limit value $1$ or arbitrary quantitative reachability thresholds.

## Gate 1 Novelty Receipt & Solution Artifacts

- **Gate 1 receipt:** [notes/novelty-g1-scout-2.md](notes/novelty-g1-scout-2.md) (UTC `2026-12-29T10:12Z`–`10:14Z`, SHA-256 `7a0e5a9afa7f0ff6993b13060fba4d8b05b4457cd4edfedf8fd0630e2ab446a5`) — **CLEAR** (`BBKO11` `arXiv:1003.0118v1` `bpa212j.tex:3936–3942` repeats verbatim; `ESY15` `1502.05533:484–486` and `EMSY19` `1806.03907v4:391–393` still list even 1-RMDP limit-sure reachability open; OA `W2069791914` `33/33` citers cleared; `S2` HTTP `429` disclosed).
- **Proof (Question 1, R2):** [PROOF.md](PROOF.md) (SHA-256 `54b1d0b3fcda711ef92a9f29aab79ce2eb23caf81f0de8f0c28b9ee31a6daf88`).
- **Verification (R2):** [verify.py](verify.py) (SHA-256 `b788ae6122c00834c96e2845db53a6ce5867b5422771ce86a12116995aea3ff1`). Command: `.venv/bin/python -B -W error -u targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/verify.py` (exit `0`, `AST_SELF_AUDIT=PASS nodes=14521 imports=['ast', 'itertools.product', 'sys'] bad=[]`, zero floats/`/`/`//`/`%`/`**`/shifts/bitwise ops):
  1. `COIN_STACK_OK max_n=10 win=1023/1024`.
  2. `VALUE_ONE_2P_SUITE_OK count=36` (exact BBKO11 `Init`+`Main` implementation of `AlmostZero(W')` with exact integer Samuelson–Berkowitz $O(m^4)$ determinant M-matrix certification on terminal subgames across 36 adversarial 2-player `sBPA` games, incl. R1 audit 6-node `AUDIT1-G-CEX`, `AUDIT1-B2-LOCALPOP`, `BBKO11-EX-CUT`, `TRIAL-1187-R2`, `R-NON-RS0C-AVG`, and `MULTI-ROUND-TWIN-ATT`).
  3. `EXACT_CERTIFICATES_OK lower_fps=6 upper_contractions=10 almost_zero_checks=6 m_matrix_checks=5` (incl. 21-step exact symbolic Kleene iterates on `AUDIT1-G-CEX`, exact contraction factor `< 1` on `TRIAL-1187-R2`, and 7x7 Berkowitz determinant check).
  4. `REGULAR_TARGET_AND_DICHOTOMY_OK` (bottom-up DFA product reduction + Lemma 2(4) multi-symbol initial configuration).
  5. `ALL_CHECKS_PASSED`.
- **R2 Audit Repair (closing `AUDIT.md` `7c03d64a` `B1–B2` & `N1–N4`):**
  - `B1–B2`: Redefined `AlmostZero(W')` directly as exact $(=1)$-winning qualitative reachability for $\Diamond(W'\Gamma^* \cup \{\varepsilon\})$, yielding a 10-line Lemma 3(1) proof, a self-contained 3-step round-by-round restart proof of Lemma 3(2) in closed subgame $\mathcal{G}_X$ with zero 1-RSSG local-pop conflation (using Lemma 1(2)'s explicit $|\alpha|(2^N - 1)$ finite-horizon deterministic strategy bound), and Lemma 3(3) directly from BBKO09 (*STACS 2009*, §4) / BBKO11 (*Inf. Comput.* **209**(8):1160–1183, 2011, `arXiv:1003.0118v1`, §6, Prop. 6.9 & Thm. 6.10). Implemented BBKO11's exact `Init` + `Main` algorithm in `verify.py` (with `W_acc` twin tracking in `Att` and division-free Berkowitz determinant) and verified against high-precision grid-GFP across 13,000 random 2-player `sBPA` games (incl. 8,000 adversarial 4–6-node no-$D$ games) with 0 real discrepancies (catching 450 cases where the old R1 `AlmostZero` failed). Also hardened Lemma 5 Classes 4a/5a for `avg` branches in $R$ failing `r_s0c`.
  - `N1–N4`: Fixed Lemma 1(2) $\sup_\sigma \to \inf_\sigma$; aligned `PROOF.md` Type A `pk = 3` with `verify.py` (`(R \ (OPEN u DROP)) u (C \ OPEN)`); fixed Class 6 bound & Helper observation (i) in Lemma 5 (removing `Attempt(w)` altogether in Lemma 3(1)); generalized Lemma 2 to arbitrary words $\alpha \in \Gamma^*$; replaced hardcoded $m \le 6$ Laplace signs in `verify.py` with arbitrary-$m$ division-free Samuelson–Berkowitz determinant.

## Scope and Non-Claims

- **Settled (Question 1 of BBKO09 §5):** $\mathrm{val}(\alpha) = 1$ for stochastic BPA games (1-RSSGs) with regular target $T$ (bottom-up DFA) and arbitrary $\alpha \in \Gamma^*$ is decidable in $\mathrm{NP} \cap \mathrm{coNP}$ (Condon-hard), extending the 1-RMDP value-1 proof (`etessami-yannakakis-lmcs2008-1rmdp-val1-reach`) with self-contained determinacy, $1$-Lipschitz additive strict-drop contraction (replacing concavity), exact BBKO09/BBKO11 `AlmostZero`, 2-player edge-Büchi pumping games with `RN(v,i)` rule-vertices, and the 8-class lower-bound partition (removing Claim B via Class 5a).
- **NOT claimed:** **Question 2** of BBKO09 §5 (quantitative reachability $\mathrm{val}(\alpha) \ge \rho$ for arbitrary rational $\rho \in (0, 1)$) remains open; BBKO09/BBKO11 (`STACS 2009` §4; *Inf. Comput.* **209**(8):1160–1183, 2011, §6 Prop. 6.9 & Thm. 6.10) for $(=1)$-winning qualitative reachability in $\mathrm{NP} \cap \mathrm{coNP}$ and Etessami–Yannakakis (*J. ACM* **62**(2):1–69, 2015) for 1-RSSG qualitative termination in $\mathrm{NP} \cap \mathrm{coNP}$ / Condon-hardness are cited as published theorems rather than re-proved. Passed R2 independent blind audit and disjoint G3; not formalized in Lean 4.
