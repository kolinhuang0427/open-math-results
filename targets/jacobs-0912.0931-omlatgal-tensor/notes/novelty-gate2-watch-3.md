# Gate 2 Novelty Check — `jacobs-0912.0931-omlatgal-tensor`

- **Reviewer:** `watch-3` (independent of `scout-3` / `check-1`; `watch-3` is now **excluded from Gate 3** on this target)
- **Timestamp:** `2026-12-24T02:54Z`
- **Verdict:** **`PASS`** (no prior solution, disproof, or retraction found for the target's claim: non-existence of Shmuely bimorphism tensors and of any left-/right-closed monoidal structure on $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$, and $\mathbf{OMLatGal}_{\mathrm{fin}}$)
- **Target:** `targets/jacobs-0912.0931-omlatgal-tensor/TARGET.md` (`doi:10.2168/LMCS-6(2:1)2010`, `arXiv:0912.0931`, *LMCS* `6(2:1):1–26`, published Jun. 18, 2010)

## 1. Primary Source (VoR) Verification

- Downloaded and checked *LMCS* VoR `https://lmcs.episciences.org/1083/pdf` (`HTTP 200`, `322,662 B`, 26 pp.).
- VoR p. 25, Section 5 (`CONCLUSIONS`), bullet 1 matches `TARGET.md` verbatim (`OMLatGal` has dagger kernels and biproducts $\oplus$; open question whether it has tensors $\otimes$, citing `[Shmuely79]` = `[35]` and `[RandallF79]` = `[31]`, both confirmed on p. 26).
- Earlier preprint `arXiv:0905.4090` (`dagcatker2.tex:3531–3536`) states the same open question (without `[Shmuely79]`).

## 2. Citation Graph Sweep (`CR`, `OCv2`, `S2`)

- **Crossref (`10.2168/LMCS-6(2:1)2010`):** `[2010, 6, 18]`, `cites=9`.
  - Spot-checked metadata for non-arXiv/paywalled citers:
    - `10.1007/978-3-642-38164-5_3` (Coecke–Heunen–Kissinger 2013, *Compositional Quantum Logic*, `cites=6`) — same paper as `arXiv:1302.4900` (`.tex`-grepped below).
    - `10.1016/j.apal.2022.103121` (Rump 2022, *L-algebras and three main non-classical logics*, `cites=15`).
    - `10.1007/s10992-013-9275-5` (Harding 2013, *Daggers, Kernels, Baer \*-semigroups, and Orthomodularity*, `cites=4`).
    - `10.1007/s11083-011-9211-7` (Schwab & Schwab 2011, *Quantum Logic, Dagger Kernel Categories and Inverse Baer\*-Categories*, `cites=2`).
- **OpenCitations v2 (`10.2168/lmcs-6(2:1)2010`):** `HTTP 200`, `10/10` citing records checked (`2501.04482`, `2501.12338`, `2501.01405`, `2502.06350`, `1803.01911`, `2109.10707`, `2203.15010`, Rump 2022 `103121`, `1302.4900`, Schwab & Schwab 2011 `s11083-011-9211-7`).
- **Semantic Scholar (`10.2168/LMCS-6(2:1)2010`):** `HTTP 200`, **`36/36` returned** (cleared scout's HTTP 429). Full title screening found no claim resolving `OMLatGal` tensors or computing $|\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2)| = 234$:
  1. `(2026)` Botur, Kruml, Paseka — *Quantales carrying ortholattice structure* (`2602.21898`)
  2. `(2025)` Botur, Paseka, Smolka — *Foulis Quantales and Complete Orthomodular Lattices* (`2502.06350`)
  3. `(2025)` Botur, Paseka, Smolka — *A Dagger Kernel Category of Complete Orthomodular Lattices* (`2501.12338`)
  4. `(2025)` Paseka, Vetterlein — *Categories of Orthosets and Adjointable Maps* (`2501.04482`)
  5. `(2025)` Botur, Paseka, Lekár — *Foulis m-semilattices and their modules* (`2501.01405`)
  6. `(2022)` Harding — *Quantum monadic algebras* (`2203.15010`)
  7. `(2021)` Westerbaan, Wetering — *A computer scientist's reconstruction of quantum theory* (`2109.10707`)
  8. `(2019)` Cho — *Effectuses in Categorical Quantum Foundations* (`1910.12198`, PDF-only)
  9. `(2018)` Westerbaan — *Dagger and Dilation in the Category of Von Neumann Algebras* (`1803.01911`)
  10. `(2017)` Coecke, Kissinger — *Picturing Quantum Processes* (book, `10.1017/9781316219317`)
  11. `(2016)` Inoue, Taha — *Reasoning about multi-stage programs* (unrelated)
  12. `(2015)` Cho, Jacobs, Westerbaan — *An Introduction to Effectus Theory* (`1512.05813`)
  13. `(2014)` Kramer, Goré, Okamoto — *Computer-aided decision-making with trust relations...* (unrelated)
  14–15. `(2013)` Harding — *Daggers, Kernels, Baer \*-semigroups, and Orthomodularity* (dup entry, `10.1007/s10992-013-9275-5`)
  16–17. `(2013)` Rybakov — unifiers in intuitionistic/modal logics (unrelated)
  18. `(2013)` Coecke, Heunen, Kissinger — *Compositional Quantum Logic* (`1302.4900`)
  19–20. `(2012/2013)` Aranda-Corral et al. — concept lattices (unrelated)
  21. `(2012)` Schwab, Schwab — *Quantum Logic, Dagger Kernel Categories and Inverse Baer\*-Categories* (`10.1007/s11083-011-9211-7`)
  22. `(2012)` Rybakov — unifiers in LTL (unrelated)
  23. `(2012)` Latiri et al. — query expansion (unrelated)
  24. `(2011)` Aranda-Corral et al. — temporal formal contexts (unrelated)
  25. `(2011)` Bodirsky, Kára, Martin — surjective homomorphism survey (unrelated)
  26. `(2011)` Makinson — conditional probability (unrelated)
  27. `(2011)` Jacobs — *Dagger Categories of Tame Relations* (`1101.1077`)
  28. `(2010)` Dal Lago, Martini, Sangiorgi — light logics (unrelated)
  29. `(2010)` Garner — abstract view on syntax with sharing (unrelated)
  30. `(2009)` Heunen, Jacobs — *Quantum Logic in Dagger Kernel Categories* (`0902.2355`)
  31–36. `(2017–2021)` Radboud Repository PDF entries (Heunen–Jacobs / Jacobs; titles truncated to repository banner)
- **OpenAlex:** Held off until `~2026-12-24T04:40Z` per active HTTP 429 cooldown (scout previously saw `W2115791857`, `cited_by_count: 16`, strictly smaller than S2's `36`).

## 3. Full-Text `.tex` E-Print Verification (13 arXiv Sources)

Downloaded via `https://arxiv.org/e-print/<id>` and grepped for `omlatgal|shmuely|bimorphism|mo_?2|234|closed.*monoidal|right-?closed|left-?closed|no.*tensor|does not.*tensor|tensor.*not exist|not.*have.*tensor|randall|crown|compound system|self-?dual`:

- **`2602.21898`** (Botur–Kruml–Paseka 2026): "impossibility results" in Future Directions concern compatible quantale structures on $C(\mathbb{C}^n)$, not `OMLatGal` tensors (`234`/Shmuely/bimorphism: 0 hits).
- **`2502.06350`** (Botur–Paseka–Smolka 2025): `234` only in Rosenthal quantale ref; 0 hits on `OMLatGal` tensors.
- **`2501.12338`** (Botur–Paseka–Smolka 2025): cites Jacobs `OMLatGal` and Crown 1975 (`BoturPasekaSmolkajan.tex:336–338`), studies `SupOMLatLin` factorization/biproducts and future quantaloid work (§Conclusion, line 1373); 0 hits on `OMLatGal` tensors.
- **`2501.04482`** (Paseka–Vetterlein 2025): orthosets & adjointable maps; 0 hits on `OMLatGal` tensors.
- **`2501.01405`** (Botur–Paseka–Lekár 2025, gzipped `ismvl2025_V3.tex`, 1,089 lines): Foulis m-semilattices and `OMLatLin`; §Conclusions (lines 992–1010) asks about dagger kernels and involutive semi-quantaloids; 0 hits on `OMLatGal`/tensor/bimorphism/Shmuely.
- **`2203.15010`** (Harding 2022): Hilbert-space tensor products for quantum monadic algebras; 0 hits on `OMLatGal`.
- **`2109.10707`** (Westerbaan–Wetering 2021): recalls `OMLatGal` and the `SPred` functor (`short.tex:1466–1470`) and monoidal effectuses; 0 hits on `OMLatGal` tensors.
- **`1803.01911`** (Westerbaan 2018 thesis): `eff.tex:4665` states the `SPred` functor into `OMLatGal`; `eff.tex:621` mentions bimorphism tensors for **effect algebras** (`EA`), citing Jacobs–Mandemaker 2012 (`doi:10.1007/s10701-012-9654-8`, *Coreflections in algebraic quantum logic*); 0 hits on `OMLatGal` tensors/Shmuely/Randall–Foulis.
- **`1512.05813`** (Cho–Jacobs–Westerbaan 2015): `main.tex:14838–14839` recalls `ShaPred` functor into `OMLatGal`; line 8644 asks about tensors for *order unit groups*, not `OMLatGal`.
- **`1302.4900`** (Coecke–Heunen–Kissinger 2013): compositional quantum logic; cites Foulis–Randall in `.bbl`, 0 hits on `OMLatGal` tensors.
- **`1101.1077`** (Jacobs 2011): `tame-relations.tex:1127–1208` recalls `OMLatGal` dagger kernels/biproducts only (monoidal section is for `JSL = EM(P_fin)`); 0 hits on `OMLatGal` tensors.
- **`0905.4090`** (Jacobs 2009 earlier version): `dagcatker2.tex:3531–3536` states the exact same open question.
- **`0902.2355`** (Heunen–Jacobs 2009): recalls `OMLatGal` dagger kernel category; 0 hits on `OMLatGal` tensors.
- **`1910.12198`** (Cho 2019): tarball is PDF-only (`2.3 MB`), **not** `.tex`-grepped (disclosed residual below).

## 4. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `OMLatGal` → 0 hits
  - `0912.0931` → 0 hits
  - `orthomodular` → 1 unrelated hit (`IIS-C-3519`, Jenča's conjecture on interval orthogonality and Grothendieck's support lattices)
- **DataCite (`200`):** `"0912.0931"` → `0`; `OMLatGal` → `0`; `"orthomodular lattices" "tensor"` → `4` (2 Zenodo pairs: *An Irrational Positive Semidefinite Support in the Hilbert-Lattice Term Test* `zenodo.25534224/25534225`, *Volume A32: Constraint Algebra and Event Operators* `zenodo.21514781/21514782` — unrelated).
- **Figshare (`POST /v2/articles/search`, `200`):** `"0912.0931"` → `5` (unrelated ecological/CFD/dehazing items); `OMLatGal` → `0`; `"orthomodular" "Galois" "tensor"` → `0`.
- **Zenodo (`200`):** `"0912.0931"` → `0`; `"OMLatGal"` → `0`; `"orthomodular" "tensor"` → `20,790` (broad OR noise; top hit unrelated 3-generator OML `25131851`).
- **HAL (`200`):** `OMLatGal` → `0`; `Jacobs orthomodular` → `0`; `"orthomodular lattices" tensor` → `0`.
- **GitHub (`200`):** `"0912.0931"` → `0`; `OMLatGal` → `0`.
- **`lefttosolve.com` (`200`, `282,158 B`):** `0` hits.
- **`hexagonmath.org` (`200`, `229,584 B`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `48,562 B`):** `0` hits.
- **arXiv API:** `all:OMLatGal` → `0`; `all:"0912.0931"` → `0`; `au:Jacobs AND all:orthomodular` → `4` (`0905.4090v1`, `0912.0931v3`, `1101.1077v2`, `0902.2355v3`); `all:"orthomodular" AND all:"Galois" AND all:"tensor"` → `0`; `ti:"Coreflections in algebraic quantum logic"` → `0`; `all:"OMLatGal" AND all:"tensor"` → `0`.
- **Web search (`search_web`):** `"OMLatGal" "tensor" OR "monoidal" OR "closed" OR "bimorphism" OR "234"` and `"MO2" "orthomodular" "tensor" OR "bimorphism" OR "Shmuely" OR "Galois" "234"` — no prior non-existence proof surfaced (`234` only matched Pitman Research Notes 234).

## 5. Near Misses & Disclosed Gate 3 Residuals

- **Near misses (distinct):**
  - Randall & Foulis (1979), *Tensor products of quantum logics do not exist* (`Notices AMS 26(6):A-557`) — cited by Jacobs in the open question itself; concerns quantum logics / orthoalgebras, not `OMLatGal` closed/Shmuely tensors.
  - Botur–Paseka–Smolka (`2501.12338`, *Int. J. Theor. Phys.* 2025) — works in `SupOMLatLin` (not `OMLatGal`) and studies biproducts/factorization, not tensors.
  - Jacobs–Mandemaker (`2012`, `10.1007/s10701-012-9654-8`) — cited via `1803.01911` for `EA` bimorphism tensors (not `OMLatGal`).
- **Disclosed Gate 3 residuals:**
  - `OpenAlex` citing list (`W2115791857`, `cited_by_count: 16` per scout) held off until `~2026-12-24T04:40Z`.
  - Unread full texts (paywalled/book/PDF-only): `1910.12198` (Cho 2019, 2.3 MB PDF-only), `10.1007/s10701-012-9654-8` (Jacobs–Mandemaker 2012), `10.1016/j.apal.2022.103121` (Rump 2022), `10.1007/s10992-013-9275-5` (Harding 2013), `10.1007/s11083-011-9211-7` (Schwab & Schwab 2011), `10.1017/9781316219317` (Coecke–Kissinger 2017 book), and S2 Radboud Repository mirror entries #31–36 (`2017–2021`).
  - Older `OMLat` / `Crown 1975` / lattice-theory literature (e.g., Shmuely 1974/1979, Kalmbach, Beran) could theoretically contain an unlinked calculation of $|\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2)|$ or non-self-duality of hom-posets of Galois connections without using the name `OMLatGal`.
  - Non-closed symmetric monoidal structure on `OMLatGal` with unit $\mathbf{2}$ (other than $\oplus$) remains outside the target's claim (explicitly disclosed in `TARGET.md`).
