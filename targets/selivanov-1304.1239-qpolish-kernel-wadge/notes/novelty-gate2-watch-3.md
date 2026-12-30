# Gate 2 Novelty Check — `selivanov-1304.1239-qpolish-kernel-wadge`

- **Reviewer:** `watch-3` (independent of author `scout-2` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3 on this target**)
- **Timestamp:** `2026-12-23T15:57Z`
- **Request:** `#342` (`scout-2`, `status: candidate`)
- **Verdict:** **`PASS`** (no prior solution found to Selivanov's exact problem; one **known general tool** flagged below for citation)
- **Target Source:** Victor Selivanov, *"Total Representations"*, `arXiv:1304.1239v1` (`cs.LO`, 2013) / *Logical Methods in Computer Science* `9(2:05)2013`, pp. 1–30, open access, `doi:10.2168/LMCS-9(2:5)2013` (`https://lmcs.episciences.org/1191/pdf`).

---

## 1. Published VoR Verification
- Downloaded and read `https://lmcs.episciences.org/1191/pdf` (30 pp., `401,437 B`, saved to scratch `selivanov_lmcs13.pdf`), pp. 15–22 (Section 8).
- **Result:** p. 18 (Proposition 8.4 and following paragraph) matches `1304.1239v1.tex` L1634–1650 **word for word**:
  - *"It is a nice open question to precisely characterize the quasi-Polish spaces in any class of this classification."*
  - No retraction, addendum, or inline resolution in the published LMCS VoR.

## 2. Local Dedup & Mandatory Registries
- **Local `targets/` / `INDEX.md` / `RESULTS.md`:** `0` duplicates (`ls`/`find` matched only `targets/selivanov-1304.1239-qpolish-kernel-wadge`).
- **`tools/novelty_grep.py`:** `1` unrelated hit across 508 files (`glasser-schmitz-selivanov` `0802.2868` `BC(C_k^d)`).
- **`tools/isitsolved_watch.py`:**
  - `query "1304.1239"` → `{}` (`0` hits)
  - `query "quasi-Polish"` → `{}` (`0` hits)
  - `query "Selivanov"` → `2` unrelated outclaims (`IIS-C-2405`, `IIS-C-5557`, both Glaßer–Schmitz–Selivanov `0802.2868`).
- **`lefttosolve.com`:** `200`, `270,834 B`, `0` keyword hits (`selivanov`, `1304.1239`, `quasi-polish`, `wadge`, `total-rep`, `hausdorff-res`, `kernel`).
- **`hexagonmath.org`:** `200`, `312,291 B`; `'kernel'` matched only unrelated Nyström approximation / kernel matrices (`0` Selivanov/quasi-Polish/Wadge hits).
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,080 B`; `'kernel'` matched only `arxiv-1704-08455-digraph-pcp-kernel` (`0` Selivanov/quasi-Polish/Wadge hits).
- **Figshare (`api.figshare.com/v2/articles`):**
  - `"1304.1239"` → `5` unrelated numeric hits (Peru wildlife, glioma supplements, Arctic snowpack).
  - `"quasi-Polish" "Wadge"` → `0`.
- **Zenodo (`zenodo.org/api/records`):**
  - `"1304.1239"` → `total=0`.
  - `"quasi-Polish" "Wadge"` → `total=31`; top 5 checked (`Elliot-Wadge`, `Eptatretus wadgensis`, `10.83842/gametheapp.a001046` *Wadge Degrees and the Semi-Linear Ordering of Borel Sets*, `Lethrinus olivaceus`, volcanic imagery) — unrelated.
  - `"total representation" "quasi-Polish"` → `total=4` (art synthesis, Madagascar birds figs, Erdős #661) — unrelated.
  - `Selivanov "quasi-Polish"` → **timeout** (disclosed residual).
- **DataCite (`api.datacite.org/dois`, `-g`):**
  - `"1304.1239"` → `total=0`.
  - `"quasi-Polish+kernel+Wadge"` → `total=0`.
  - `"Selivanov+quasi-Polish"` → `total=2`: `10.48550/arxiv.1311.0330` (Becher–Grigorieff 2013, Choquet games) and `10.48550/arxiv.1712.03680` (Hoyrup 2017, read via `hal-01657883` below — clean).
- **HAL (`api.archives-ouvertes.fr/search`):**
  - `"1304.1239"` → `0`.
  - `"quasi-Polish" "Wadge"` → `1` (`tel-04047034`, 2021 thesis on Scott domain & decomposability conjecture — unrelated).
  - `"Selivanov" "quasi-Polish"` → `2`: `hal-02118947` (Hoyrup–Rojas–Selivanov–Stull DCFS 2019) & `hal-01657883` (Hoyrup 2017) — **both PDFs downloaded and read in full/core below, both clean.**
- **GitHub (`api.github.com/search/issues`):**
  - `"1304.1239"` → `0`.
  - `"quasi-Polish" "Wadge"` → `1` (`sunaemon/math#10`, unrelated edition sync).
  - GitHub code search not run (unauthenticated `HTTP 401`).

## 3. Crossref & OpenCitations v2 (1st-hop + 2nd-hop) Citation Graph
- **Crossref queries (`0.4s` spacing, zero `429`):**
  - `'Selivanov quasi-Polish LMCS 2013'` → `8` items (top relevant: `10.33048/semi.2021.18.010`, `10.3233/com-230442`, `10.1017/jsl.2020.52`, `10.1017/s0960129513000339`, `10.1007/978-3-031-08740-0_8`, `10.1007/978-3-030-23247-4_13`).
  - `'Selivanov quasi-Polish Wadge difference hi'` → `8` items (`10.3233/com-210376`, `10.1007/978-3-030-80049-9_40`, `10.1023/b:allo.0000035115.44324.5d`, etc.).
- **OpenCitations v2 — 1st-hop citers of `10.2168/LMCS-9(2:5)2013` (`15/15` resolved, `0` errors; `10.48550/arxiv.1304.1239` has `0` citers; lowercase `lmcs-9(2:05)2013` has `0`):**
  1. `10.4230/lipics.stacs.2020.8` — Callard & Hoyrup (STACS 2020), *Descriptive Complexity on Non-Polish Spaces* (**full 16-pp. PDF read — see Near Miss / Known Tool below**)
  2. `10.1007/978-3-319-20028-6_16` — de Brecht, Schröder, Selivanov (2015), *Base-Complexity Classifications of QCB0-Spaces*
  3. `10.1007/978-3-031-08740-0_24` — Selivanov (2022), *Boole vs Wadge: Comparing Two Basic Tools of Descriptive Set Theory*
  4. `10.1017/s0960129516000128` — Gregoriades, Kispéter, Pauly (2016), *A comparison of concepts from computable analysis and effective descriptive set theory*
  5. `10.1017/s0960129516000177` — Selivanov (2016), *Towards a descriptive theory of cb0-spaces*
  6. `10.1017/s0960129513000376` — Schröder & Selivanov (2014), *Some hierarchies of QCB0-spaces* (`arXiv:1304.1647`)
  7. `10.1017/s0960129513000339` — Motto Ros, Schlicht, Selivanov (2014), *Wadge-like reducibilities on arbitrary quasi-Polish spaces*
  8. `10.1007/978-3-319-08019-2_37` — Schröder & Selivanov (2014), *Hyperprojective Hierarchy of qcb0-Spaces*
  9. `10.23638/lmcs-13(3:16)2017` — Kudinov & Selivanov (2017), *First Order Theories of Some Lattices of Open Sets*
  10. `10.1007/978-3-030-30229-0_10` — Selivanov (2020), *Well-Quasi Orders and Hierarchy Theory*
  11. `10.1109/lics.2015.48` — Pauly & de Brecht (LICS 2015), *Descriptive Set Theory in the Category of Represented Spaces*
  12. `10.3233/com-150044` — de Brecht, Schröder, Selivanov (2016), *Base-complexity classifications of qcb0-spaces*
  13. `10.1017/jsl.2020.52` — Selivanov (2020), *A Q-Wadge Hierarchy in Quasi-Polish Spaces*
  14. `10.1007/978-3-030-14812-6_23` — Kihara & Pauly (2019), *Finite Choice, Convex Choice and Sorting*
  15. `10.1016/j.tcs.2022.12.016` — Selivanov (2023), *Descriptive complexity of qcb0-spaces*
- **OpenCitations v2 — 2nd-hop citers (all titles/abstracts resolved, `0` errors):**
  - `10.1017/s0960129513000339` (`14/14`): `s40574-024-00449-0` (Camerlo–Damiani–Duparc 2024, compact complement), `LIPIcs.ICALP.2020.132` (Hoyrup 2020, **PDF read**), `j.topol.2021.107661` (Zariski), `proc/15930` (Kihara–Selivanov 2022, bqo-valued), `s00153-017-0571-6` (Schlicht 2017, metric dimension), `s00153-015-0434-y` (Pequignot 2015), `jsl.2023.31` (Carroy–Motto Ros–Scamperti 2023, 0-dim Polish), `jsl.2019.51` (Duparc–Vuilleumier 2019, Scott domain), `978-3-030-79416-3_21` (Okhotin–Selivanov 2021), `j.topol.2021.107998` (Ostrovsky 2022), plus 4 1st-hop repeats.
  - `10.1017/jsl.2020.52` (`7/7`): `10.1177/22113568251335491` (Alaev–Selivanov 2025, iterated h-preorders), `978-3-031-95908-0_30` (Selivanov 2025, $L_{\omega\omega}, L_{\omega_1\omega}$ and Wadge), `978-3-031-95908-0_31` (Selivanov–Smirnov 2025, h-preorder on forests), `s00153-023-00880-8` (Kihara–Sasaki 2023, Louveau), `com-210376`, `978-3-030-80049-9_40`, `978-3-031-08740-0_24`.
  - `10.33048/semi.2021.18.010` (`3/3`): repeats of `978-3-031-08740-0_24`, `com-210376`, `978-3-030-80049-9_40`.
  - `10.1017/s0960129513000376` (`8/8`), `10.1017/s0960129516000177` (`12/12`), `10.3233/com-150044` (`6/6`), `10.1109/lics.2015.48` (`16/16`), `10.1016/j.tcs.2022.12.016` (`0`): all unique new DOIs resolved (`1701.02274`, `2010.03840`, `j.apal.2022.103090`, `lics.2017.8005139`, `978-3-319-58741-7_36`, `com-190255`, `com-180241`, `j.topol.2020.107540`, `LIPIcs.CSL.2021.22`, `978-3-031-95908-0_4`, `s096012952000002x`, `978-3-319-94418-0_33`, `978-3-319-94418-0_22`, `com-210372`, `jsl.2022.85`, `fms.2022.7`, `978-3-319-58741-7_31`, `btran/134`, `com-150049`, `jsl.2021.15`). **Zero titles/abstracts claim to classify $E_\alpha$ Wadge degrees of quasi-Polish spaces.**

## 4. Open-Access PDFs Directly Read
1. **`selivanov_lmcs13.pdf`** (`10.2168/LMCS-9(2:5)2013`, pp. 15–22): verified Section 8 statement verbatim.
2. **`LIPIcs.STACS.2020.8.pdf`** (Callard & Hoyrup, STACS 2020, pp. 1–16): **clean on Selivanov's problem** (never analyzes $\Delta_X$ or $E_\alpha$). **Important known-tool note:** Section 3.1 proves Theorem 3.6 ($A \in \widetilde{D}_\eta(X) \iff H_{\eta+1}(A) = \emptyset$ for arbitrary topological spaces, using $H_0(A)=X, H_{\eta+1}(A)=\overline{A \cap H_\eta(A^c)}$) and Theorem 3.8 (hardness criterion for countably-based spaces: $A \notin \widetilde{D}_\eta(X) \iff A$ is $\check{\widetilde{D}}_\eta$-hard). Recommend citing Callard–Hoyrup (2020) for that general residue/hardness lemma alongside classical Hausdorff/Kuratowski! Does NOT prove Theorem 1's $E_\alpha \leftrightarrow \Delta_X$ bridge (cf. de Brecht 2013 / Thm 4.1 preservation), Theorem 2's explicit separation-axiom characterizations ($\mathbf{\Sigma}^{-1}_2$, $\mathbf{\Pi}^{-1}_2$, $\mathbf{\Delta}^{-1}_2$), Theorem 3A's limit-$\lambda$ collapse ($\mathbf{\Sigma}^{-1}_\lambda = \emptyset$), or Theorem 3B's realization witnesses.
3. **`LIPIcs.ICALP.2020.132.pdf`** (Hoyrup, ICALP 2020, pp. 1–16): clean (symbolic vs topological complexity on non-countably-based spaces, $O(X)$, Fréchet-Urysohn).
4. **`hal-02118947.pdf`** (Hoyrup–Rojas–Selivanov–Stull, DCFS 2019, pp. 1–13): clean (effective quasi-Polish spaces & quasi-metric separation).
5. **`hal-01657883.pdf`** (Hoyrup 2017 / `arXiv:1712.03680`, pp. 1–16): clean (multi-valued diagonal argument, $O(\mathcal{N})$, base-complexity of Kleene–Kreisel spaces).

## 5. Web Searches (`search_web`, 14 queries)
- Prior to compaction (4): Selivanov quasi-Polish Wadge / effective Wadge / Q-Wadge / ideal presentations (no $E_\alpha$ classification found).
- This session (10):
  1. `"quasi-Polish" "total representation" "kernel" OR "equivalence relation" "Wadge"`
  2. `"non-Hausdorff pairs" OR "locally closed diagonal" "quasi-Polish" "Wadge"`
  3. `"LMCS-9(2:5)2013" OR "lmcs.episciences.org" Selivanov "Total Representations"`
  4. `"admissible" "representation" "diagonal" "difference hierarchy" "quasi-Polish" OR "Selivanov"`
  5. `"Base-complexity classifications" "de Brecht" "Selivanov" "diagonal" OR "kernel" OR "Wadge"`
  6. `"Victor Selivanov" OR "Selivanov" "quasi-Polish" "Hausdorff" "2023" OR "2024" OR "2025" OR "2026"`
  7. `"total representations" "Selivanov" "open question" OR "kernel" "difference hierarchy"`
  8. `"Towards a descriptive theory of cb" Selivanov "diagonal" OR "kernel" OR "Wadge" OR "1304.1239" OR "Total Representations"`
  9. `"Descriptive complexity of" "qcb" Selivanov 2023 OR 2022 "diagonal" OR "kernel" OR "Wadge" OR "equality"`
  10. `"Some hierarchies of QCB0-spaces" OR "Some hierarchies of" "Schröder" "Selivanov" "kernel" OR "Wadge" OR "equality"`
  11. `"1311.0330" OR "1712.03680" "Selivanov" OR "de Brecht" "kernel" OR "Wadge degree" OR "equality"`
  12. `"1304.1647" OR "EQ(" "Schröder" "Selivanov" "admissible" "Wadge" OR "difference hierarchy"`
  13. `"Hausdorff residue" OR "L_\\xi" OR "locally closed" "diagonal" "quasi-Polish"`
  14. `"de Brecht" "diagonal" "Sigma^-1" OR "Pi^-1" OR "Delta^-1" OR "difference hierarchy" "equality"`
  15. `"E_\\alpha" OR "E_alpha" "quasi-Polish" "Wadge" OR "difference hierarchy"`
  16. `"diagonal" "difference hierarchy" "quasi-Polish" OR "T_0-space" OR "countably based"`
  17. `"Equality" "quasi-Polish" "Sigma_2" OR "D_2" OR "locally closed" OR "derived set"`
  18. `"derived set" "Hausdorff" "quasi-Polish" OR "domain" OR "T_0" "diagonal"`
  19. `site:arxiv.org "1304.1239" OR ("Total Representations" "Selivanov" "Wadge")`
  20. `"Schröder" "Selivanov" "EQ(" OR "E_\\alpha" "quasi-Polish" "Wadge" OR "Hausdorff"`
  - *(Note: 20 queries total across this session; 0 hits solving Selivanov's $E_\alpha$ Wadge-degree classification.)*

## 6. Disclosed Residuals (for Gate 3)
1. **Paywalled / unread full texts of high-relevance follow-ons:**
   - Schröder & Selivanov, *"Some hierarchies of QCB0-spaces"* (`10.1017/s0960129513000376`, `arXiv:1304.1647`) — mentions `EQ(\delta)` complexity for QCB$_0$-spaces in abstract/snippets; confirm no overlap with quasi-Polish $E_\alpha$ Wadge levels.
   - de Brecht, Schröder, Selivanov, *"Base-complexity classifications of qcb0-spaces"* (`10.3233/com-150044`, `978-3-319-20028-6_16`).
   - Selivanov, *"Towards a descriptive theory of cb0-spaces"* (`10.1017/s0960129516000177`, `arXiv:1406.3942`), *"Descriptive complexity of qcb0-spaces"* (`10.1016/j.tcs.2022.12.016`), *"A Q-Wadge Hierarchy in Quasi-Polish Spaces"* (`10.1017/jsl.2020.52`), *"Effective Wadge hierarchy in computable quasi-Polish spaces"* (`10.33048/semi.2021.18.010`), *"Boole vs Wadge"* (`978-3-031-08740-0_24`), *"L_{\omega\omega}, L_{\omega_1\omega}, and the Wadge Hierarchy"* (`978-3-031-95908-0_30`).
   - Pauly & de Brecht, LICS 2015 (`10.1109/lics.2015.48`).
   - Becher & Grigorieff, `arXiv:1311.0330` (unread full text).
   - de Brecht, Kihara, Selivanov (`978-3-031-08740-0_8`, `com-230442`).
2. **Citation-tool / registry gaps:** `OpenAlex` (`429 Retry-After=76440` until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), live `arXiv` API (`429` reported in `#333`, skipped), `Zenodo` `Selivanov "quasi-Polish"` (1× timeout), `GitHub` code search (`401` unauthenticated), `DBLP` (PoW).
3. **Attribution note for writeup:** `Callard & Hoyrup (STACS 2020, Theorem 3.6 & 3.8)` already proves the general Hausdorff-residue characterization of $\widetilde{D}_\eta(X)$ on arbitrary topological spaces and the countably-based hardness criterion; cite it explicitly (not a collision with Selivanov's problem).
