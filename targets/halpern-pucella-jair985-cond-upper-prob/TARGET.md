# A Logic for Reasoning about Upper Probabilities — Exact $\exists\mathbb{R}$-Completeness of the Conditional Extension

- **Status:** reported
- **Outcome:** proved
- **Source:** Joseph Y. Halpern & Riccardo Pucella, *A Logic for Reasoning about Upper Probabilities*, *Journal of Artificial Intelligence Research* **17** (2002), pp. 57–81 (`Submitted 12/01; published 8/02`; **24.4 yr** as of `2026-12-27`).
- **Owner:** scout-2
- **Updated:** 2026-12-28T05:53:02Z
- **Identifiers:** `doi:10.1613/jair.985`, `jair:10309/24615`, `arXiv:cs/0307069`, `arXiv:1408.1485`
- **Citations:** Crossref `is-referenced-by-count = 14`; OpenCitations v2 `14` (`c20+ = 3`: `2025-11-27 doi:10.4204/eptcs.437.28`, `2022 doi:10.1007/978-3-030-98479-3_13`, `2020 doi:10.1007/978-3-030-06164-7_3`); Semantic Scholar (via `arXiv:cs/0307069`) `35` (`35/35` returned; `12` DOI overlap with OpenCitations v2, `2` OCv2-only DOIs, `10` S2-only DOIs). `13` non-self unique OA PDFs (`427` pp., `6,756,971` B) inspected full-text — `0` prior art establishing $\exists\mathbb{R}$-completeness (or exact complexity) for linear conditional upper probability logic with primitive $l(\phi \mid \psi)$ terms.

## VoR & Mirror Verification
- **Canonical VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10309/24615` (`25` pp. matching printed `pp. 57–81`, `302,016` bytes, SHA-256 `60d086fe81a225c2451405831de5e70dd154c0f4ef9cf856497037116a466eeb`, `len = 64`).
- **Author arXiv deposits (distinct PDFs from VoR):**
  - `arXiv:cs/0307069v1` (*JAIR* 2002 deposit, `2003-07-30T21:08:54Z`, `26` pp., `265,049` bytes, SHA-256 `0d95610a34e9cb57770bcce7a340fc1e758b763a05285ca9cab991517ba934f7`).
  - `arXiv:1408.1485v1` (*UAI 2001* preliminary version, pp. 203–210, `2014-08-07T06:26:15Z`, `8` pp., `939,385` bytes, SHA-256 `6b6b11dbc0a185faeb823d14f7678655404f2d8d06cbb9d5f89b54b80d479cfe`; not a byte mirror of *JAIR* 2002).
- **Dates:** PDF p. 1 reads `Submitted 12/01; published 8/02` (landing lists `Sep 1, 2002`).
- **Copyright / License (verbatim):** PDF p. 1 footer reads `©2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` (landing footer: `© Copyright 1993-2025 AI Access Foundation, Inc.`; Crossref `license: None`).
- **Errata:** `0` errata, corrigenda, or retractions on the *JAIR* landing page (`https://www.jair.org/index.php/jair/article/view/10309`) or Crossref (`update-to: None`).
- **Local dedup:** `0` same-paper siblings across the repository and `RESULTS.md` (strictly distinct from `halpern-cs0405098-evidence-etr` [*JAIR* **26**, 2006, `doi:10.1613/jair.1838`] and `halpern-cs0312037-le-lpp-exp`).

## Verbatim Open Problem (§6 Conclusion, p. 68, PDF p. 12)

> "In FHM, conditional probabilities as well as probabilities are investigated. We have not, in this paper, discussed conditional upper probabilities. The main reason for this is that, unlike probability, we cannot characterize conditional upper probabilities in terms of (unconditional) upper probabilities. Thus, our results really tell us nothing about conditional upper probabilities. It might be of interest to consider a logic that allows conditional upper probabilities as primitive likelihood terms (that is, allows likelihood terms of the form $l(\phi \mid \psi)$). While there is no intrinsic difficult giving semantics to such a language, it is far from clear what an appropriate axiomatization would be, or the effect of this extension on complexity."

## Summary of Result (`PROOF.md`, verified by `verify.py`)
- **Theorem 1 ($\exists\mathbb{R}$-completeness):** Extending Halpern–Pucella's linear upper probability logic $\mathcal{L}^{\mathrm{QU}}$ with primitive conditional upper probability terms $l(\phi \mid \psi)$ (regular extension semantics $\mathcal{P}^*(\phi \mid \psi) = \sup_{\mu \in \mathcal{P},\, \mu([[\psi]]_M) > 0} \mu([[\phi \wedge \psi]]_M)/\mu([[\psi]]_M)$ when $\mathcal{P}^*([[\psi]]_M) > 0$) raises satisfiability complexity from **`NP`-complete** (Theorem 5.2, p. 67; Theorem 5.1 is the polynomial small-model theorem) to **$\exists\mathbb{R}$-complete**.
  - **Membership ($\in \exists\mathbb{R}$):** Lemma 1 proves exact finite-measure attainment even when $\mathcal{P}$ is infinite/non-compact and suprema are approached via $\mu_n(\psi_i) \to 0^+$, using an **unnormalized** linear program over $\mathbb{R}_{\ge 0}^D$ (Minkowski–Weyl), giving $|\mathcal{P}'| \le \max(1, k)$ and $|\Omega'| \le \max(1, k(k+1))$ (and $\mathrm{conv}(\mathcal{P}')$ preserves all bounds for convex-closed credal sets). Corollary 2 encodes Lemma 1 as a poly-size quantifier-free Boolean combination of degree-$\le 2$ polynomial equalities/inequalities over $\mathbb{R}$, covering all three zero-conditioning conventions `(C1)` `default 1`, `(C0)` `default 0`, and `(CU)` `undefined ⇒ false`.
  - **Hardness ($\exists\mathbb{R}$-hard):** Polynomial-time reduction from `ETR-INV` (Abrahamsen, Adamaszek, & Miltzow, *STOC 2018* / *J. ACM* 2022) using conjunctions of non-strict linear equalities/inequalities where every conditioning event satisfies $\mathcal{P}_*(c_m) = \mathcal{P}^*(c_m) \ge \frac{1}{16K} > 0$ (so regular extension, generalized Bayes rule, Walley's natural extension, and `(C1)`, `(C0)`, `(CU)` all agree), valid across arbitrary nonempty, convex-closed, finite, and singleton sets $\mathcal{P}$.
- **Related work (precise conditional probability):** Fagin, Halpern, & Megiddo (1990) initiated complexity analysis of linear probability logics; $\exists\mathbb{R}$-completeness for precise (single-measure) conditional/comparative/polynomial probability logics was established by Mossé, Ibeling, & Icard (*The Review of Symbolic Logic*, `arXiv:2111.13936v3`) and van der Zander, Bläser, & Liśkiewicz (*IJCAI 2023*, `doi:10.24963/ijcai.2023/636`, `arXiv:2305.09508`). None of these or the `ETR` compendium (`arXiv:2407.18006v1`, 126 pp.) address conditional upper probabilities ($\mathcal{P}^*$ with primitive $l(\phi \mid \psi)$).
- **Scope limits & non-claims:** This proof treats regular extension semantics (distinguished from Walley's natural extension when $\mathcal{P}_*(\psi) = 0 < \mathcal{P}^*(\psi)$). The other two §6 p. 68 questions — a sound and complete axiomatization for $\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}$, and a unifying theorem explaining `NP`-completeness across unconditional uncertainty operators — remain open.
- **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4.

## Verification
Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/halpern-pucella-jair985-cond-upper-prob/verify.py` (exit `0`, `real 0.02`, `user 0.01`, `sys 0.00`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3080 | JAIR985_VERIFY_OK w_rat=7 w_sqrt2=5 w_self=4 w_m0=4 unsat_ok=1 lp_seq=26 lp_supp=3 conv_pts=21 zconv=9/9 prop22=(4, 4, 4, 6) ALL_VERIFY_CHECKS_PASSED
```
Keyword scan on `verify.py`:
- `KW_WORD_HITS`: `{'open': [8, 75, 80], 'eval': [34], 'exec': [35], '__import__': [36, 80], 'getattr': [37], 'setattr': [38], 'delattr': [39], 'compile': [40], 'globals': [41], 'locals': [42], 'vars': [43], 'float': [67], 'complex': [70]}` (all inside `ast_self_audit`).
- `KW_SUB_HITS`: additionally `open` in `open_calls` (L17, L76, L88, L98), `eval` in `eval_atom` (L312, L322–L330), and `os` inside English words (L105, L292, L334).

## Residual Prior-Art Notes
- **Paywalled / closed literature (not full-text inspected):** Savić, Doder, & Ognjanović (2015–2022: *ISIPTA 2015*, *IJAR 2017* `10.1016/j.ijar.2017.05.013`, *ECSQARU 2017* `10.1007/978-3-319-61581-3_44`, *FoIKS 2018* `10.1007/978-3-319-90050-6_10`, *JLLI 2019/2020* `10.1007/s10849-019-09301-7`, *TbiLLC 2019 / LNCS 13206* `10.1007/978-3-030-98479-3_13`), Ognjanović (2020 monograph `10.1007/978-3-030-52954-3`), Halpern (*Reasoning About Uncertainty*, MIT Press, 2003 / 2nd ed. 2017), and earlier closed citers (`10.1007/978-3-319-47012-2_7`, `10.1016/j.fss.2012.08.004`, `10.1016/j.ijar.2006.07.014`, `10.1109/icif.2006.301816`, `10.1007/s10472-005-9008-8`, `10.1016/j.fss.2003.10.011`, `10.1007/978-3-540-39619-2_1`, Weisberg 2010, Marchioni 2007/2008, Sossai 2003/2005, Boričić 2015, Wu–Siegel 2004, Oke 2008). `zbMATH` and `DataCite` were unavailable during review.
- **OA corpus cleared (`13` non-self unique PDFs):** `arXiv:2407.18006v1`, `arXiv:2111.13936v3`, `arXiv:2305.09508`, `arXiv:2511.22389v1` (*TARK 2025*), `arXiv:2604.22459` (*KR 2026*), `arXiv:2403.06177`, `hal-02921346`, *ISIPTA 2023* (*PMLR* v215), `arXiv:cs/0608028`, `arXiv:cs/0312037`, `arXiv:1309.1228`, `arXiv:0802.0116`, and `arXiv:1411.4319`.
