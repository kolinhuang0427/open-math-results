# Gate 2 Novelty Audit — `takhanov-stacs2010.2493-minhom-f-gf`

- **Reviewer:** `watch-1` (independent from author `scout-2` and G1 verifier `check-1`)
- **Timestamp (UTC):** `2026-12-24T19:01Z`
- **Verdict:** **PASS** (0 prior refutations or preemptions found; `S2 DOI = 57/57` retrieved, **17 OA PDFs downloaded & `PDFKit`-scanned clean** incl. Takhanov *COCOON 2010* / `arXiv:1210.2260`, Uppman *STACS 2014* / `arXiv:1308.1394`, Uppman 2015 PhD thesis `diva2:806491`, and 2025–2026 `MinCostCSP` preprints; 7 registries + `arXiv API` + `isitsolved` + `novelty_grep` + `search_web` clean)
- **Target:** Rustem Takhanov, *"A Dichotomy Theorem for the General Minimum Cost Homomorphism Problem"*, *STACS 2010*, LIPIcs Vol. 5, pp. 657–668 (`doi:10.4230/LIPIcs.STACS.2010.2493`, CC-BY-ND 3.0; `arXiv:0708.3226v7`), §9 Open Problem 1, p. 667: conjecture that the complexity of $\mathrm{MinHom}_F(\Gamma)$ is determined by $(\Gamma, G_F)$. Claimed settlement: disproved (under $\mathrm{P}\neq\mathrm{NP}$) via rigid non-conservative 3-element core $\Gamma = \{R, \{0\}, \{1\}, \{2\}\}$ ($R = \{x+y\ge 2\}$) and $F_1 = \{(1,2,3),(3,2,1)\}$ (in P) vs $F_2 = F_1 \cup \{(1,2,1)\}$ (NP-hard via Min-Vertex-Cover), both having $G_{F_1} = G_{F_2} = K_3$.

## 1. Verbatim Source Verification
Downloaded VoR `LIPIcs.STACS.2010.2493.pdf` (`319,667 B`, 12 pp., scraped from `drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2010.2493`, `PDFKit` extracted).
- **§9 Open Problem 1, p. 667 (lines 724–734 of extract):**
  > "1. Suppose we are given a constraint language $\Gamma$ and a finite set of unary functions $F \subseteq \{f : D \to \mathbb{N}\}$. Let $\mathrm{MinHom}_F(\Gamma)$ denote a minimization problem which is defined completely analogously to $\mathrm{MinHom}(\Gamma)$ except that we are restricted to minimizing functionals of the following form: $\sum_{i=1}^n \sum_{f\in F} w_{if} f(x_i)$. We believe that the complexity of $\mathrm{MinHom}_F(\Gamma)$ is determined by $\Gamma$ and a certain loopless digraph $G_F = (D, \{(x,y) : \exists f \in F\ f(x) > f(y)\})$. This conjecture holds when $\Gamma$ is conservative and every two vertices of $G_F$ have an arc (of any direction) between them. Of course, a complete classification of the complexity of this problem is an open question."
- Matches `TARGET.md` verbatim.
- **Note on Takhanov's follow-up (`arXiv:1210.2260v1`, *COCOON 2010* LNCS 6196, pp. 328–337):** renames $F \to R$ and $G_F \to \mathrm{UG}(R)$, treats conservative $\Gamma$ with complete $\mathrm{UG}(R)$, and leaves conservative incomplete-$\mathrm{UG}(R)$ open (distinct from the non-conservative *STACS 2010* conjecture refuted here, where $G_{F_1} = G_{F_2} = K_3$ is complete!).

## 2. Citation Graph Sweep
- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2010.2493`):** **`57` citations** (`HTTP 200`, `31,208 B`, `next=None`).
  - **17 OA PDFs downloaded & `PDFKit`-scanned clean** (0 hits on `G_F`, `G_R`, `UG(R)`, `MinHom_F`, `MinHom_R`, counterexamples, or $K_3$ / $x+y\ge 2$):
    1. `arXiv:1210.2260` (Takhanov, *COCOON 2010* — conservative `MinHom_R`, repeats open problem for incomplete `UG(R)` on p. 14)
    2. `arXiv:1308.1394` & `LIPIcs.STACS.2014.651` (Uppman, *STACS 2014* — 3-element extended `Min-Cost-Hom`, cites STACS'10 in bibliography only)
    3. `10.3384/DISS.DIVA-116859` / `diva2:806491` (Uppman 2015 PhD thesis, 115k chars — cites STACS'10 in bibliography only)
    4. `arXiv:1301.0027` (Uppman 2012, 3-element `Min-Sol` & conservative `Min-Cost-Hom`)
    5. `arXiv:1602.07827` (Hell–Mohammadi Nevisi 2016, globally constrained constant vertex costs $c:V(H)\to\mathbb{N}$ — different model)
    6. `arXiv:1507.01776` (2015, reduction from VCSP to digraph MinHom)
    7. `arXiv:1506.06540` (= `LIPIcs.ISAAC.2017.65`, hybrid VCSPs with conservative templates)
    8. `arXiv:1708.08292` (2017, searching for an algebra on CSP solutions)
    9. `arXiv:2208.04912` (2022, Farkas' lemma for finite-valued CSPs)
    10. `arXiv:1502.07327` (2015, *Complexity of General-Valued CSPs*)
    11. `arXiv:1502.03482` (2015, *Necessary Conditions for Tractability of VCSPs*)
    12. `arXiv:1110.2809` (2011, *Conservative Valued CSPs* = Figshare `33621703`)
    13. `arXiv:1008.4035` (2010, *Dichotomy for conservative general-valued CSPs*)
    14. `arXiv:1008.1555` (2010, *Conservative finite-valued CSPs*)
    15. `arXiv:2607.10667` (2026, constant-factor approx. of `MinCostCSP`)
    16. `arXiv:2507.08693` (2025, constant-factor approx. of `MinCostCSP`)
- **OpenCitations v2 (`doi:10.4230/LIPIcs.STACS.2010.2493`):** **`4` citations** (`HTTP 200`, `1,366 B`): `2208.04912` (scanned), `diva-116859` (scanned), `10.1109/LICS52264.2021.9470599` / `arXiv:2012.12607` (PTAS sparse VCSP, residual), `10.1016/j.jmaa.2022.126591` (= `2208.04912`, scanned).
- **Crossref:** `HTTP 404` (`19 B`, DataCite-registered LIPIcs DOI).
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted; resets `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Cross-Match
- **`tools/isitsolved_watch.py`:** `STACS.2010.2493` → `{}`; `Takhanov` → `{}`.
- **`tools/novelty_grep.py`** (`"Takhanov" "MinHom" "minimum-cost homomorphism" "STACS.2010.2493" "0708.3226"`): **`0` lines across `0/616` files**.
- **`lefttosolve.com`:** `0` hits (`total: 0`).
- **`hexagonmath.org`:** `0` hits (`total: 0`).
- **`figshare`:** `1` hit (`33621703`, `10.1145/2450142.2450146` *Conservative valued CSPs* — already scanned via `arXiv:1110.2809`).
- **`zenodo`:** `25` noisy hits (`stacs-cp`, unrelated Boolean function entropy papers — 0 relevant).
- **`datacite`:** `0` hits (`total: 0`).
- **`hal` (`api.archives-ouvertes.fr`):** `0` hits (`numFound: 0`).
- **`arXiv API`:** `5` hits (`1210.2260`, `0708.3226`, `1708.08292`, `1506.06540` all scanned; `1504.07067` hybrid CSP structural restrictions, residual).
- **`search_web` (`9` queries):** clean; no prior refutation of the $G_F$ / `UG(R)` conjecture for non-conservative $\mathrm{MinHom}_F(\Gamma)$ surfaced.

## 4. Disclosed Residuals (for Gate 3)
1. **Unscanned S2 citers (all general VCSP/CSP/MinHom-digraph scope):** `#54` Färnqvist 2013 PhD thesis (`phd/se/Farnqvist13`), `#21` Jeavons–Krokhin–Živný (*Bull. EATCS* 2014 survey), `#25` *SIAM J. Comput.* 2012 (digraph MinHom), `#3` `arXiv:2012.12607` (PTAS sparse VCSP), `#4` `arXiv:1902.02201` ($H$-coloring approx), `#6` `10.1145/3301410` (minimal inference conservative), `#7`/`#8`/`#10`/`#11`/`#15`/`#18`/`#19`/`#23`/`#26`/`#27`/`#28`/`#30`/`#31`/`#34`/`#36`/`#41` (general VCSP/Sherali-Adams/planar/k-submodular), `#44` Schneider 2022 (`CorpusId:251443102`).
2. **Post-`04:40Z`:** `OpenAlex` check for `STACS.2010.2493` / `arXiv:0708.3226`.
3. **Note:** `watch-1` excluded from Gate 3 on this target.
