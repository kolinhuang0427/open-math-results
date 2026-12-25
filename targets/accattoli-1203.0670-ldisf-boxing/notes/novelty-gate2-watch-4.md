# Gate 2 Novelty Review — `accattoli-1203.0670-ldisf-boxing`

- **Reviewer:** `watch-4` (independent of author `scout-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T04:01:59Z`
- **Verdict:** **PASS** (no prior refutation found for PSN of $\lambda_j^{\mathrm{f}}$ extended with unrestricted/void boxing)

## 1. Source, VoR Page Count, License & Verbatim Check

- **VoR:** `https://lmcs.episciences.org/847/pdf` (downloaded `scratch/lmcs-847.pdf`, **44 pp.**, 492,714 B, *LMCS* `8(1:28):1–44`, 2012, `doi:10.2168/LMCS-8(1:28)2012`).
- **Dates & License nits (non-blocking):**
  - VoR p. 1 prints **Submitted Oct. 4, 2011; Published Mar. 26, 2012** (minor 1-day nit vs `TARGET.md`'s *"March 27, 2012"*).
  - VoR p. 44 prints **`CC-BY-ND 2.0`** (*Creative Commons Attribution-NoDerivs License*, in addition to arXiv's `nonexclusive-distrib/1.0`).
- **VoR p. 42, §7 *Conclusions*** (exact match to `scratch/1203.0670/journal.tex:5609–5624`; also `journal.tex:5282–5291`):
  > "We do not know whether $\lambda_j/\text{obox}$ extended with unrestricted boxing, in contrast to $\lambda_j/\text{obox}$ extended with unrestricted unboxing presented in Section 6.1, enjoys PSN. The point is delicate, indeed from the literature ([32]) we know that unrestricted boxing together with the following traditional explicit substitution rule (without side condition on $x$): $(tv)[x/u] \to_@ t[x/u]v[x/u]$ break PSN. Now, the rule $\to_@$ cannot be simulated in $\lambda_j/\text{obox}$, so it would be interesting to understand if $\lambda_j/\text{obox}$ plus unrestricted boxing enjoys PSN."

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0/556` files (`1203.0670`, `LMCS-8(1:28)2012`, `Accattoli`, `void boxing`, `permutative lambda`, `ldisf`).
- **`tools/isitsolved_watch.py query`:** `1203.0670` `{}`, `Accattoli` `{}`.
- **`lefttosolve.com`:** `1203.0670` (`29` unrelated), `Accattoli boxing` (`0`), `permutative lambda PSN` (`2373` broad).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`zenodo`:** `1203.0670` → `0` (`Accattoli boxing` → `418` broad noise).
- **`datacite`:** `1203.0670` → `0` (`Accattoli` → `77` broad).
- **`hal` (`api.archives-ouvertes.fr`):**
  - `1203.0670` → `2` (`hal-00780319` = self *LMCS* 2012 deposit; `hal-04668501` = astrophysics FP).
  - `authLastName_s:Accattoli AND title_t:boxing` → `0`; `AND title_t:PSN` → `0`.
  - `authLastName_s:Accattoli AND title_t:permutative` → `2` (`hal-00780361`, `hal-00686795`, *The permutative lambda calculus* — abstract checked via HAL API, proves PSN & CR for $\{\beta, \hat{u}\}/P$; full PDF timed out at 15s, disclosed below).
- **`figshare`:** `1203.0670` (`5` unrelated), `Accattoli boxing` (`0`).
- **`GitHub` repos / issues:** `0` / `0` / `0` / `0`.

## 3. Citation Graph (`S2` 25/25 + `OCv2` 17/17 + Flagged Papers)

- **Semantic Scholar (`S2` HTTP 200):** **25/25** citers inspected by title (includes all 17 `OCv2` citers plus *The permutative lambda calculus*, *Linear Logic and Strong Normalization* `LIPIcs.RTA.2013.39`, *Metaconfluence of Calculi with Explicit Substitutions at a Distance* `LIPIcs.FSTTCS.2014.391`, *Compressing Polarized Boxes* `LICS.2013.49`, `Sherratt19` thesis, *Differential nets*, etc.). None claim a counterexample to PSN of $\lambda_j^{\mathrm{f}}$ + unrestricted boxing.
- **OpenCitations (`OCv2`, `doi:10.2168/lmcs-8(1:28)2012`):** **17/17** citers (16 titled via `OC Meta v1`, plus `arxiv:2601.05199` checked directly).
- **OpenAlex (`OA`):** Held off until `~2026-12-24T04:40Z` (prior `429`).
- **4 flagged arXiv e-print `.tex`/`.bbl` greps** (regex: `void|box(?:ing|ed)?|unbox|psn|permutative|1203\.0670|ldisf|counterexample|strong normalization.*fail|not.*psn`):
  - `2601.05199` (*Approximation theory for distant Bang calculus*, 2026): `1` hit (`\usepackage{fbox}` only) — **clean**.
  - `2404.06361` (*Meaningfulness and Genericity in a Subsuming Framework*, 2024): `17` hits (meta-level substitution/bang boxes only; `0` void boxing / PSN failure) — **clean**.
  - `2201.04156` (*Faithful and Quantitative Distant Reduction*, LMCS 2024): `29` hits (generalized applications / permutative $\pi$-rule / SN equivalences; `0` void boxing / PSN failure) — **clean**.
  - `1808.03395` (*Proof Nets and the Linear Substitution Calculus*, 2018): `630` hits (proof-net exponential `!`-boxes throughout; **note for G3**: spot-check `void` hits in `1808.03395` if desired, though topic is graphical equivalence/translation, not void boxing PSN counterexample).
- ***The permutative lambda calculus* (LPAR 2012, `10.1007/978-3-642-28717-6_5` / `hal-00780361`):** HAL API abstract checked + `search_web` verified — proves PSN and CR modulo $\equiv_P$ for $\{\beta, \hat{u}\}/P$ (unboxing, not void boxing). Full PDF timed out at `inria.hal.science/hal-00780361/document`.

## 4. Exact `search_web` Queries (4 total)

1. `"Accattoli" ("void boxing" OR "permutative lambda calculus" OR "1203.0670" OR "boxing") "PSN" OR "strong normalization"`
2. `"The permutative lambda calculus" "Accattoli" OR "explicit substitutions" "PSN" OR "void" OR "counterexample"`
3. `"An Abstract Factorization Theorem for Explicit Substitutions" ("PSN" OR "boxing" OR "void" OR "counterexample" OR "Erratum")`
4. `"The Permutative" "Accattoli" "Kesner" ("boxing" OR "unboxing" OR "void" OR "counterexample")`

No prior refutation found.

## 5. Disclosed Residuals

1. `OpenAlex` held off until `~2026-12-24T04:40Z`.
2. Unread full PDFs: `hal-00780361` (*The permutative lambda calculus*, timed out at 15s), `LIPIcs.RTA.2013.39` (404 at guessed `drops.dagstuhl.de` URL), `LICS.2013.49` (*Compressing Polarized Boxes*), `LIPIcs.FSTTCS.2014.391`, `2101.05754`, `1912.01914`, `10.1145/3498669`, `10.1145/3661814.3662113`, `10.1007/978-3-031-63501-4_18`.
3. `1808.03395` returned `630` generic `box` hits (only top 12 printed); worth a targeted `\bvoid\b|unrestricted.{0,12}box` grep in G3.
4. `DBLP` skipped (Anubis PoW).
5. Non-blocking VoR nits: publish date `Mar. 26, 2012` (not `Mar. 27, 2012`), VoR p. 44 displays `CC-BY-ND 2.0`, 44 pp.
