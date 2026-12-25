# Gate 2 Novelty Check — `neumann-1506.05127-sunny-fixed-points`

- **Reviewer:** `watch-2` (independent of `scout-4`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T16:16:32Z` (finalized after 28-paper OA full-text scan + web checks)
- **Verdict:** **`PASS`** (0 real collisions found across primary source, `S2` 52 citers / `OCv2` 19 / `CR` 16, 28 OA full-text scans incl. Kohlenbach–Sipoş `1812.04940`, all 7 registries, `arXiv API`, and `search_web`).

## 1. Primary Statement & License Verification

- **Source:** `arXiv:1506.05127` e-print tarball (`lmcs_final.tex` + `lmcs_final.bbl`, 175,759 chars; published *LMCS* **11**(4:20)2015, `doi:10.2168/LMCS-11(4:20)2015`, pure OA, landing `https://lmcs.episciences.org/1621`, `cclicenses.sty` bundled).
- **Verbatim Conjectures (Section 6, verified against `lmcs_final.tex`):**
  1. **`projection lemma in Banach space`:**
     > Let $E$ be a smooth and uniformly convex Banach space of dimension two, let $K \subseteq E$ be nonempty, closed, bounded, and convex and let $f\colon K \to E$ be nonexpansive with $\mathrm{Fix}(f) \neq \emptyset$. Let $P\colon E \to K$ be the sunny nonexpansive retraction onto $K$. Then we have $\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f)$.
  2. **`characterisation of fixed point sets in two dimensional smooth and convex Banach space`:**
     > Let $E$ be a uniformly convex, smooth, computable Banach space of dimension two, and let $K \subseteq E$ be bounded, convex, and located. Then the multi-valued mapping $\mathrm{Fix}^{-1}\colon \mathcal{K}^{\mathrm{conv}}(K) \setminus \{\emptyset\} \rightrightarrows \mathcal{NE}(K)$ is computable.
- **Definition note (verified in `lmcs_final.tex`):** Neumann defines *sunny* as $Q(\alpha x + (1-\alpha) Q(x)) = Q(x)$ for all $x \in E, \alpha \in [0,1]$, matching `PROOF.md`'s use of $\alpha = \frac{1}{2}$.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `1506.05127|sunny\s+nonexpansive|sunny.{0,20}fixed.?point|LMCS-11\(4:20\)`:
  - Match: `neumann-1506.05127-sunny-fixed-points` (self only). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.2168/LMCS-11(4:20)2015` / `arXiv:1506.05127`:**
  - `Crossref`: HTTP `200`, `cited_by=16`.
  - `OCv2`: HTTP `200`, **19/19** records fetched.
  - `S2 DOI` & `S2 ARXIV`: HTTP `200`, **52/52** citers fetched (superset of `OCv2` + `CR` modulo 1–2 journal duplicates; includes proof-mining literature by Kohlenbach, Sipoş, Pinto, Pischke, Powell, Leustean, Körnlein and computable-analysis literature by Brattka, Pauly, Gherardi, Marcone, Kihara, Neumann).

## 4. OA Full-Text Scans (28 Papers — All Clean)

Scanned for `Fix(P ∘ f)` / `Fix(Q ∘ T)` / `Fix^{-1}` / `two dimensional.*Banach` / `sunny nonexpansive` / `Neumann`:
- **26 arXiv e-prints (`.tex`/`.bbl`):**
  1. **`1812.04940`** (Kohlenbach & Sipoş, *"The finitary content of sunny nonexpansive retractions"*, *CCM* 2021, 163.8k chars) — cites `Neu15` on Halpern iteration only; `0` hits on `Fix(P ∘ f)` or either §6 conjecture.
  2. `1805.12026` (Gherardi–Marcone–Pauly 2018, 106.2k chars) — clean.
  3. `1905.03190` (Kihara–Pauly 2019, 99.6k chars) — clean.
  4. `2203.06166` (Brattka 2022, 96.5k chars) — clean.
  5. `1707.03202` (Brattka–Gherardi–Pauly 2017, 220.0k chars) — clean.
  6. `1902.09284` (Powell 2019, 53.5k chars) — clean.
  7. `1610.00515` (Körnlein 2016, 57.3k chars) — clean.
  8. `1610.00517` (Körnlein 2016, 105.0k chars) — clean.
  9. `2310.06528` (Kohlenbach–Pinto 2023, 38.7k chars) — clean.
  10. `2312.01852` (Pischke 2023, 168.0k chars) — clean.
  11. `2210.11131` (Sipoş 2022, 49.8k chars) — clean.
  12. `2301.06880` (Pinto–Pischke 2023, 115.9k chars) — clean.
  13. `2605.06129` (Pischke–Powell 2026, 160.9k chars) — clean.
  14. `2602.22741` (Neri–Pischke–Powell 2026, 174.4k chars) — clean.
  15. `2112.14525` (Dinis–Pinto 2021, 116.6k chars) — `Fix(J∘...)` / `Fix(R∘R)` only (CAT(0) alternating resolvents), unrelated.
  16. `2108.13994` (Sipoş 2021, 80.2k chars) — clean.
  17. `2006.02167` (Sipoş 2020, 44.6k chars) — clean.
  18. `2001.10040` (Leustean–Pinto 2020, 62.0k chars) — clean.
  19. `1908.06734` (Kohlenbach–Powell 2019, 75.9k chars) — clean.
  20. `1711.02130` (Kohlenbach–López-Acedo–Nicolae 2017, 80.9k chars) — clean.
  21. `2205.01801` (Pischke 2022, 64.9k chars) — clean.
  22. `2101.12675` (Dinis–Pinto 2021, 124.8k chars) — clean.
  23. `2203.11003` (Cheval–Kohlenbach–Leustean 2022, 55.3k chars) — clean.
  24. `2102.03981` (Kohlenbach–Pinto 2021, 118.5k chars) — clean.
  25. `1610.09209` (Neumann–Pape–Streicher 2016, 77.8k chars) — clean.
  26. `2008.00583` (Neumann 2020, 108.1k chars) — clean.
- **2 OA journal PDFs (`PDFKit`):**
  27. `Pischke` (*MSCS* 2025, `10.1017/S0960129525000167`, 90,603 chars) — cites Neumann only; `0` hits on `sunny nonexpansive` / `Fix(P∘f)`.
  28. `Kohlenbach` (*J. Convex Anal.* 2021, `10.68381/jca28002`, 16,453 chars) — cites Neumann only; `0` hits.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `'1506.05127'`, `'LMCS-11(4:20)2015'`, `'sunny nonexpansive'` -> all `counts={}`.
- **`lefttosolve.com`:** `q=1506.05127` -> HTTP `200`, `total=17` (unrelated fallback, e.g., `mo-150621`).
- **`hexagonmath.org`:** `1506.05127` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `1506.05127` -> HTTP `200`, `total=0`.
- **`hal.science`:** `1506.05127` -> HTTP `200`, `numFound=0`.
- **`datacite.org`:** `1506.05127` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `1506.05127` -> HTTP `200`, unrelated (`22876286`).
- **`GitHub`:** repos `"1506.05127"` -> `0`; issues `"1506.05127"` -> `0`.
- **`arXiv API`:**
  - `all:"sunny nonexpansive" AND all:"Fix"` -> `1` hit (`1812.04940v4`, scanned above).
  - `all:"sunny nonexpansive" AND all:"Neumann"` -> `0`.
  - `all:"fixed point sets" AND all:"nonexpansive" AND all:"computable"` -> `10` hits (only `1506.05127v2` itself relevant).
- **`search_web` (12 queries incl. classical prior-art checks):**
  - `"1506.05127" OR "LMCS-11(4:20)2015" "Neumann"`
  - `"Eike Neumann" "fixed point" OR "computable" "nonexpansive" "strictly convex" OR "retract"`
  - `"computable" "fixed points" "nonexpansive" "strictly convex" "Weihrauch" OR "Brouwer" "Neumann"`
  - `"sunny nonexpansive retraction" "Fix(P" OR "Fix(Q" OR "Fix(R" "strictly convex"`
  - `"sunny nonexpansive" "Fix(P" "nonexpansive" "Banach space"`
  - `"projection lemma" "sunny nonexpansive" "fixed point" "Banach"`
  - `"P_K" "nonexpansive" "Fix(P_K" "strictly convex" OR "sunny"`
  - `"sunny nonexpansive retraction" "fixed point" "nonself" OR "non-self" "strictly convex"`
  - `"sunny nonexpansive" "P(f(x)) = x" OR "Q(T(x)) = x" "f(x) = x" OR "T(x) = x"`
  - `"The finitary content of sunny nonexpansive retractions" "Neumann" OR "Fix" OR "conjecture"`
  - `"Fix(P" "Fix(f)" "sunny" OR "nonexpansive retraction"`
  - `"F(PT) = F(T)" "nonexpansive" "Banach"` / `"F(PT)=F(T)" OR "Fix(PT)=Fix(T)" ... "sunny"` / `"Fix(P" "Fix(T)" ... "weakly inward"` / `"F(PT) = F(T)" "strictly convex"` / `"PTx = x" "Tx = x" "sunny"` / `"P(Tx) = x" "Tx = x" "strictly convex"`
  - *Note:* Classical nonself-mapping papers prove `F(PT) = F(T)` under **weakly inward** hypotheses (to establish existence without assuming `Fix(f) != ∅`), whereas Neumann's conjecture assumes `Fix(f) != ∅` with no inwardness condition; no exact prior statement of Theorem 1 (without inwardness) or Theorem 2 was surfaced.

## 6. Disclosed Residuals (for Gate 3)

1. **Classical Banach-space prior-art sanity check (G3):** Double-check classic monographs (e.g., Goebel–Reich 1984, Takahashi 2000, Chidume 2009, Bruck 1973, Reich 1977/1980) for whether the 5-line midpoint squeeze proof of `Fix(P ∘ f) = Fix(f)` (for sunny nonexpansive `P`, nonexpansive `f` with `Fix(f) ≠ ∅`, strictly convex `E`) already appears in print as a standard lemma. (Note also that Theorem 2 — computability of `Fix^{-1}` in 2D smooth uniformly convex computable Banach spaces — is NOT in those classical monographs.)
2. **Unread `S2` / `OCv2` citers (remaining 24/52, mostly proof-mining/optimization papers):** incl. `Eike Neumann 2019` PhD thesis (`phd/ethos/Neumann19`), `Iljazović–Kihara 2021` (`10.1007/978-3-030-59234-9_2`), `Kohlenbach 2017/2018/2019` (`FLAP`, `Computability`, `ICM`), `Coronel–Frank–Hoyrup–Rojas TCS'22`, `Brattka–Le Roux–Miller–Pauly CiE'16` & `JML'12`, `Le Roux–Pauly 1302.0380`, `Pauly 1408.5329`, `Towsner 1705.10355`, `s10589-025-00744-2`, `s10589-026-00836-7`.
3. **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z`).
