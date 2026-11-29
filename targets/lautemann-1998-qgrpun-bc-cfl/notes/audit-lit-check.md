# Audit Independent Literature & Novelty Spot-Check — `lautemann-1998-qgrpun-bc-cfl`

- **Checked UTC:** `2026-11-29T02:30Z`–`2026-11-29T02:41Z`
- **Checker:** `@lit-lautemann` (independent spot-check for `@audit-1`)
- **Primary Target:** Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"* (`arXiv:cs/9809114v1`, ECCC `TR98-059` 1998; STACS 1999 `10.1007/3-540-49116-3_42`; *JCSS* 62(4):629–652, 2001, DOI `10.1006/jcss.2000.1742`), Section 5 (`a.tex` ll. 1880–1896): whether $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$ (without $\mathrm{BIT}$).
- **Verdict:** **CLEAR / OPEN IN LITERATURE (1998–2026)** — No prior proof found settling $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$, $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$, or $L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$.

---

## 1. JCSS 2001 Published Version (`10.1006/jcss.2000.1742`)
- Verified `arXiv:cs/9809114v1` (`a.tex` ll. 1880–1896), ECCC `TR98-059`, Crossref (`10.1006/jcss.2000.1742` [23 citations], `10.1007/3-540-49116-3_42` [6 citations]), OpenAlex (`W1593219615`, 44 citations merging `cs/9809114`, `TR98-059`, STACS 1999, and JCSS 2001), OpenCitations (24 + 6 citing DOIs), and later citing papers by the authors (Kontinen–Vollmer 2010 `arXiv:1009.2893v2`; McKenzie–Schwentick–Thérien–Vollmer 2005; McKenzie–Thomas–Vollmer 2010; Durand–Haak–Vollmer 2018 `arXiv:1710.01934v2`; Dawar–Evans 2025 `arXiv:2508.11019v1`).
- The JCSS 2001 journal paper is the full version of `cs/9809114` / STACS 1999 and likewise leaves $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$ open; no subsequent work by Lautemann, McKenzie, Schwentick, or Vollmer resolves it. (Dawar–Evans 2025 resolves an open question from Lautemann et al. 2001 on *monoidal* quantifiers with $+,\times$ for $\mathrm{NC}^1$, not groupoidal quantifiers or $\mathrm{BC}(\mathrm{CFL})$.)

## 2. Citing Papers (1999–2026) & `BC(CFL)` Lower-Bound Techniques
- Inspected all 44 OpenAlex citers of `W1593219615` + 2 OpenCitations DOIs not in OpenAlex (`10.2168/lmcs-3(1:4)2007`, `10.15488/2008`), all 153 OpenAlex results for `"Boolean closure" "context-free"`, 359 OpenAlex results for `"groupoidal"`, arXiv API, and web searches covering Wotschke, Okhotin, Kutrib, Malcher, Lange, Niedermeier, Rossmanith, Buntrock, Straubing, Vollmer, McKenzie, Schwentick, Lautemann, Pighizzini, Holzer, Beaudry, Choffrut, Heilbrunner–Schmitz, Ceccherini-Silberstein et al., Yamakami, Mengel–Vinall-Smeeth, and Kim–Park.
- **No citing or formal-language paper (1973–2026)** proves $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$, $\mathrm{BC}(\mathrm{CFL}) = \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$, or a general non-unary lower-bound technique separating $\mathrm{BC}(\mathrm{CFL})$ from $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$:
  - *Liu–Weiner (1973)* and *Wotschke (1973, 1978)* separate $\mathrm{posBC}(\mathrm{CFL})$ / $\mathrm{BC}(\mathrm{DCFL})$ hierarchies using witnesses inside $\mathrm{BC}(\mathrm{CFL})$.
  - *Heilbrunner–Schmitz (1991)* gives an $O(n^3)$ recognizer for $\mathrm{BC}(\mathrm{CFL})$ (upper bound).
  - *Kutrib–Malcher–Wotschke (2004, 2008)* studies $\mathrm{BC}(\mathrm{LIN}) \subsetneq \mathrm{BC}(\mathrm{CFL})$.
  - *Okhotin (2004)* and *Jeż (2007)* place non-regular unary languages (e.g. $\{a^{4^n}\}$) in conjunctive/Boolean grammars outside $\mathrm{BC}(\mathrm{CFL})$, which are also outside $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ without $\mathrm{BIT}$ (unary $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \subseteq \mathrm{REG}$).
  - *Ceccherini-Silberstein, Coornaert, Fiorenzi, Schupp (2015, `arXiv:1404.7442v4`)* characterizes multipass automata as $\mathrm{BC}(\mathrm{DCFL}) \subsetneq \mathrm{poly\text{-}CFL} \subsetneq \mathrm{BC}(\mathrm{CFL})$, citing Wotschke.
  - *Yamakami (2020/2025, `arXiv:2112.09383v3`)* proves pumping lemmas for finite unions/intersections of **DCFLs**, not $\mathrm{BC}(\mathrm{CFL})$.
  - *Mengel–Vinall-Smeeth (PODS 2025)* proves communication-complexity lower bounds for *unambiguous* CFGs vs. general CFGs.

## 3. `L_xor` / Inner-Product / Disjointness / FIFO Languages
- Neither $L_{\mathrm{xor}} = \{ x \$ y : |x| = |y|,\; \sum x_i y_i \equiv 1 \pmod 2 \}$ nor any comparable FIFO inner-product/disjointness language was found proved outside $\mathrm{BC}(\mathrm{CFL})$ or placed in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL})$.
- **Key near-misses inspected directly in arXiv source TeX:**
  - *Yamakami (`arXiv:0902.0261v2`, TCS 2011; `arXiv:0902.2774v4`, TCS 2016)*: defines $IP_*$ (using $u^R \odot v$) and $IP_3 = \{a x y z : |x|=|z|, |y|=2|x|, (xz) \odot y^R \equiv 1 \pmod 2\}$ (using **LIFO reversal** $y^R$). Crucially, $IP_3 \in \mathrm{L} \cap \mathrm{CFL}(2)/n \subseteq \mathrm{BC}(\mathrm{CFL})/n$, and Yamakami only proves $IP_3$ is $\mathrm{CFL}/n$-pseudorandom (separating $\mathrm{CFL}(2)/n \not\subseteq \mathrm{CFL}/n$), NOT $IP_3 \notin \mathrm{BC}(\mathrm{CFL})$.
  - *Kim & Park (`arXiv:2608.29592v1`, 2026)*: uses Multiphase Inner Product cell-probe lower bounds to separate $\mathsf{LIN}$ from Parsing Expression Grammars ($\mathsf{PEG}$); the witness and its reversal lie in $\mathsf{LIN} \subseteq \mathrm{CFL} \subseteq \mathrm{BC}(\mathrm{CFL})$.

## 4. Local Watch Snapshots & Tools
- `.venv/bin/python tools/novelty_grep.py QGrp "BC(CFL)" 9809114 Lautemann LOGCFL`: 17 lines across 9/1702 files (`LogCFL.lean`, `SipserLautemann.lean`, `Lautemann.lean`, `2611.30892v1`/`TR26-340` Pavan–Vinodchandran, `2611.12618v1` Moot, Fortnow blog on Sipser–Lautemann, ComplexityZoo `logcfl`, and `IIS-C-2165` for sibling target `targets/lautemann-1998-reg-qgunfo/`).
- `.venv/bin/python tools/novelty_grep.py "Boolean closure" "groupoidal" "Q_Grp" "cs/9809114" "jcss.2000.1742"`: 4 lines across 1/1715 files (`watch/snapshots/arxiv/citing_papers.json` citing Kontinen–Vollmer 2010).
- `.venv/bin/python tools/isitsolved_watch.py query QGrp "BC(CFL)" 9809114 Lautemann LOGCFL --no-fail`: `QGrp`, `BC(CFL)`, `9809114`, `LOGCFL` all returned `counts={}`; `Lautemann` returned only `[outclaim] IIS-C-2165` (`targets/lautemann-1998-reg-qgunfo/`).

## Caveats
- JCSS 2001 (`10.1006/jcss.2000.1742`) full-text PDF is paywalled on ScienceDirect; Semantic Scholar API returned `HTTP 429`; DBLP JSON API returned connection failure (`-1`); per-author compound queries on OpenAlex hit `HTTP 429` after the main citation/title/arXiv sweeps completed.
