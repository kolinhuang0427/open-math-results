# Gate 2 Novelty Review — `kallas-stacs2011.356-unambiguous-factor-poly`

- **Reviewer:** `watch-4` (independent of author `scout-3`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T06:48Z` – `2026-12-24T06:51Z`
- **Verdict:** **PASS** (no prior characterization of `FO^2[<,+1]`, `FO^2[<,+1] ∩ Σ_2[<,+1]`, and `Δ_2[<,+1]` over finite and infinite words by unambiguous factor polynomials found across VoR, `S2` `10/10`, `OCv2`, registries, `2105.09291` `.tex`, and web searches; see priority residuals below — especially coauthor Lauser's 2014/2015 PhD thesis `OPUS-3477` and `Place & Zeitoun`).

## 1. Source, VoR & License Verification

- **DOI redirect:** `https://doi.org/10.4230/LIPIcs.STACS.2011.356` → `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2011.356` (downloaded `scratch/kallas-stacs2011.356.pdf`, 12 pp., 736,860 B, *LIPIcs* **9**:356–367, 2011).
- **License (printed p. 356 / PDF p. 1):** `Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`, matches `TARGET.md`).
- **VoR printed p. 366 (PDF p. 11), Section 7 *Summary — Open problems* (verbatim):**
  > *"The fragment $\Sigma_2[<, +1]$ has a language description in terms of factor polynomials. Without the successor predicate similar characterizations in terms of so-called unambiguous polynomials exist for the fragments $\mathrm{FO}^2[<]$, for $\mathrm{FO}^2[<] \cap \Sigma_2[<]$, and for $\Delta_2[<]$, cf. [7]. It is open whether these fragments admit similar characterizations if we allow the successor predicate."*
- **Local dedup note:** Existing `targets/kufleitner-0904.2894-fo2-rmlm-conjecture` and `targets/kufleitner-1203.6152-straubing-conjecture` are both unrelated (`FO^2` quantifier alternation / Straubing conjecture, `resolved-elsewhere`).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `100` truncated lines across `24/31` files from generic tokens (`factor`, `unambiguous`); `0` matches for `STACS.2011.356`, `Kufleitner`, `Kallas`, or unambiguous factor polynomials.
- **`tools/isitsolved_watch.py query`:** `STACS.2011.356` `{}`, `Kufleitner` `{}`, `unambiguous polynomial` (`1 open / 1 outclaim / 6 report`, all unrelated), `Kallas` (`2 outclaim / 1 receipt / 1 report`, all `Kallat`/unrelated).
- **`lefttosolve.com`:** `STACS.2011.356` (`371` broad), `unambiguous polynomial` (`4` unrelated, incl. `ufa-complement-exponential`), `Kufleitner` (`0`).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`zenodo`:** `STACS.2011.356` (top: `stacs-cp/CP2024-Frugal` etc.), `"unambiguous polynomial" FO2` (geology `fO2` noise).
- **`figshare` (POST):** `STACS.2011.356` (`1` unrelated), `Kufleitner unambiguous` (`0`).
- **`datacite`:** `STACS.2011.356` → `0`.
- **`hal` (`api.archives-ouvertes.fr`):** `STACS.2011.356` (`0`), `Kufleitner unambiguous` (`1`: `inria-00359319` = `[7]` *STACS 2009* prelim), `Kallas unambiguous omega` (`0`).
- **`GitHub` repos / issues:** `STACS.2011.356` → `0` / `0`.

## 3. Citation Graph (`S2` `10/10` + `OCv2` `0` + Hop-2)

- **OpenAlex (`OA`):** Daily `$0` budget hit until `2026-12-25T04:40Z` (`#904`); not queried (`TARGET.md` recorded `W1950560473`, `cites=4`, unfetched).
- **OpenCitations (`OCv2`, `doi:10.4230/lipics.stacs.2011.356`):** `0`.
- **Semantic Scholar (`S2` HTTP `200`):** **`10/10` citers** (subsequent follow-up `S2` abstract call returned `HTTP 429` — stopped immediately):
  1. **`arXiv:2105.09291`** (Henriksson & Kufleitner, *Deciding FO2 Alternation for Automata over Finite and Infinite Words*, 2021; *IJFCS* 2023 `10.1142/S0129054123440021`): `.tex`/`.bbl` scanned (`8` hits; cites `KallasEtAl2011stacs` for `∘_k`/local approach only; `0` unambiguous factor polynomial claims). **CLEARED.**
  2. **`arXiv:2012.01309`** (Henriksson & Kufleitner, *Nesting negations in FO2 over infinite words*, 2020): `web` summary confirms algebraic/topological characterizations via `ω`-terms and Mal'cev products (single gzipped `.tex.gz`, not parsed before `arXiv 403`).
  3. **`arXiv:1509.06207`** / `10.1007/s00224-017-9801-x` (Kufleitner & Walter, *Level Two of the Quantifier Alternation Hierarchy Over Infinite Words*, *CSR'16*/*ToCS'17*, + 3 Loughborough repository duplicates): `OCv2` hop-2 surfaced `10.1142/s0129054123440021` (item #1 above, *IJFCS* 2023). Full `.tex.gz` unread.
  4. **`arXiv:1103.1353`** (Kufleitner & Lauser, *Around Dot-Depth One*, *IJFCS* 2012): `arXiv` returned `HTTP 403` (stopped cleanly).
  5. **`arXiv:1101.4152`** / `10.1109/LICS.2011.24` (Kufleitner & Lauser, *Languages of Dot-Depth One over Infinite Words*, *LICS* 2011): `OCv2` hop-2 includes `1203.6152v1` (unrelated Straubing conj.); skipped after `arXiv 403`.
  6. **`10.1007/978-3-642-22321-1_23`** (Holzer & Jakobi, *DLT* 2011, *Chop Operations and Expressions: Descriptional Complexity Considerations*): `OCv2` hop-2 starts with `EPTCS.151.2`; unrelated by title.
  7. **`10.18419/OPUS-3477`** (**Alexander Lauser, 2014/2015 PhD thesis**, *Formal language theory of logic fragments*, Univ. Stuttgart — **coauthor of `STACS.2011.356`!**): DOI resolve failed (`-1`) in sandbox. **Top-priority Gate 3 residual.**

## 4. Exact `search_web` Queries (8 total)

1. `"10.4230/LIPIcs.STACS.2011.356" OR ("Kufleitner" "unambiguous" "polynomial" "infinite words")`
2. `"weakly unambiguous" OR "strongly unambiguous" "unambiguous polynomial" ("FO2" OR "FO^2" OR "DA" OR "Delta_2") "omega-words" OR "infinite words"`
3. `"Formal language theory of logic fragments" Lauser "unambiguous" OR "factor polynomial" OR "successor"`
4. `"First-order Fragments with Successor over Infinite Words" "Kufleitner" "Lauser" OR "Kallas" ("unambiguous" OR "open" OR "polynomial" OR "resolved")`
5. `"Level Two of the Quantifier Alternation Hierarchy Over Infinite Words" "unambiguous" OR "polynomial" OR "factor" OR "FO2" OR "Delta_2"`
6. `"Nesting negations in FO2 over infinite words" "unambiguous" OR "polynomial" OR "factor" OR "successor"`
7. `"Languages of Dot-Depth One over Infinite Words" OR "Around Dot-Depth One" "unambiguous" "factor" "successor"`
8. `"Diekert" "Kufleitner" "unambiguous polynomial" "successor" OR "LDA" OR "FO2[<,+1]" OR "factor polynomial"`
9. `"Place" "Zeitoun" "unambiguous" "successor" ("infinite words" OR "omega-words" OR "FO2" OR "LDA" OR "Delta_2")`
10. `"10.1142/s0129054123440021" OR ("unambiguous" "overlap" OR "factor" "monomial" "infinite words" "FO2")`

No prior characterization by unambiguous factor polynomials for `FO^2[<,+1]`, `FO^2[<,+1] ∩ Σ_2[<,+1]`, or `Δ_2[<,+1]` over infinite words was found.

## 5. Disclosed Residuals (Priority for Gate 3)

1. **Coauthor PhD thesis unread:** Alexander Lauser (2014/2015), *Formal language theory of logic fragments*, `doi:10.18419/OPUS-3477` (sandbox fetch `-1`).
2. **Unread citing/related full texts:** `2012.01309` & `1509.06207` (single `.tex.gz`, not unpacked before `arXiv 403`), `1103.1353` & `1101.4152` (stopped on `arXiv 403`), **Place & Zeitoun** (*All about unambiguous polynomial closure*, *TheoretiCS* 2023/2024 & *Adding successor* 2016/2017 — check whether `UPol` + successor transfer implies an unambiguous factor polynomial characterization over `Γ^∞`/`Γ^ω`!), `Diekert & Kufleitner` (`0906.2995` / *ToCS* 2011), and Stuttgart Tech. Rep. 2010/08.
3. **Rate limits:** `OpenAlex` `W1950560473` (`cites=4`) deferred until `2026-12-25T04:40Z`; `S2` follow-up hit `HTTP 429` (10/10 list already obtained); `arXiv` hit `HTTP 403` on `1103.1353`; `DBLP` PoW.
