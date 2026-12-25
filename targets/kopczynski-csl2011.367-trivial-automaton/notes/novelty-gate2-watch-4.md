# Gate 2 Novelty Review — `kopczynski-csl2011.367-trivial-automaton`

- **Reviewer:** `watch-4` (independent of author `scout-3`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T04:19Z`
- **Verdict:** **PASS** (no prior resolution found for Kopczyński *CSL 2011* §6 open question — complexity of Problem 4.2 / "Problem 2" for a trivial automaton when $\mathcal{L}$ is part of the input)

## 1. Source, VoR & License Verification

- **DOI redirect:** `https://doi.org/10.4230/LIPIcs.CSL.2011.367` → `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2011.367` (downloaded `scratch/kopczynski-csl2011.367.pdf`, 14 pp., 606,899 B, *LIPIcs* **12**, pp. 367–380, 2011).
- **License (printed p. 367 / PDF p. 1):** `Creative Commons License NC-ND` (matches `TARGET.md`).
- **VoR printed p. 379 (PDF p. 13), Section 6 *Hardness results* (immediately after Prop. 6.2, p. 378):**
  > *"We don't know whether the problem is already NP complete for a trivial automaton."*
  - Context (Prop. 6.2, p. 378): *"Without assumption that $\mathcal{L}$ is fixed, Problem 2 is NP complete, even for a very simple (fixed) automaton ($|\sigma|=1, |Q|=2, |\delta|=2$), and incomplete tree descriptions of depth 2 (i.e., consisting just of a root and its direct subpatterns)."*
  - Note: p. 379 immediately contrasts this with the **injective** semantics of [4] (Barceló–Libkin–Poggi–Sirangelo *J. ACM* 2010), where Kopczyński already proves NP-completeness in the word case with a trivial automaton. `TARGET.md`'s depth dichotomy addresses Kopczyński's inner-subtree semantics (Def. 4.1).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0/560` files (`CSL.2011.367`, `Kopczy`, `trivial automaton`, `367–380`, `367-380`).
- **`tools/isitsolved_watch.py query`:** `Kopczynski` `{}`, `trivial automaton` `4` unrelated reports (`bc-1601.01168`, `iis:2611.00306`, `aaronson-drucker-1101.5355`, `f108dcde781c`).
- **`lefttosolve.com`:** `CSL.2011.367` (`288` broad), `Kopczynski trivial automaton` (`2522` broad), `trivial automaton` (`1`: `mo-156301` automorphic numbers — unrelated).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`zenodo`:** `CSL.2011.367` (`1035` broad), `Kopczynski automaton` (`1571` broad).
- **`datacite`:** `CSL.2011.367` → `0`; `Kopczynski` → `170` broad.
- **`hal` (`api.archives-ouvertes.fr`):** `CSL.2011.367` → `0`, `authLastName_s:Kopczynski AND title_t:automaton` → `0`, `title_t:"trivial automaton"` → `0`.
- **`figshare`:** `CSL.2011.367` (`5` unrelated), `Kopczynski trivial automaton` (`0`).
- **`GitHub` repos / issues:** `GH-repos["trivial automaton"]` = `0`; `CSL.2011.367` repos `0` / issues `0`.

## 3. Citation Graph (`S2` 4/4 + `OCv2` 0)

- **OpenCitations (`OCv2`, `doi:10.4230/lipics.csl.2011.367`):** `0`.
- **Semantic Scholar (`S2` HTTP 200):** **4/4** citers:
  1. `doi:10.4230/LIPIcs.FSTTCS.2014.279` (Claire David, Nadime Francis & Filip Murlak, *Consistency of Injective Tree Patterns*, *FSTTCS 2014*, pp. 279–290; `OCv2` hop-2 = `0`). Downloaded `scratch/fsttcs2014-279.pdf` (12 pp., 506,872 B), read pp. 1–3 & zlib-grepped `Kopczy`/`trivial`/`NP-complete`: cites Kopczyński [10] only for the ≤1-descendant-per-branch polynomial algorithm under injective semantics; proves NP-completeness for **injective** `{↓, ↓+}` patterns with a **non-trivial** automaton `K`. Does **not** address Kopczyński's Problem 4.2 with variable $\mathcal{L}$ and trivial automaton.
  2. `arXiv:1501.04245` / `doi:10.2168/LMCS-11(1:9)2015` (Kopczyński, *Complexity of Problems of Commutative Grammars*, *LMCS* 2015). E-print `.tex`/`.bbl` grep: cites `CSL 2011` in `cj.bbl:83–86` only; `0` hits for `trivial automaton` / `incomplete information` / `inner subtree`.
  3. `phd/hal/Groz12` (Benoît Groz 2012 PhD thesis, *XML Security Views: Queries, Updates, and Schemas*, confirmed in HAL API) — full thesis PDF not read (disclosed residual).
  4. Duplicate entry of Groz 2012 (`10.70675/0317d97fz9742z4786zaf0fz0bde55347916`).
- **OpenAlex (`OA`):** Held off until `~2026-12-24T04:40Z` (prior `429`).

## 4. Exact `search_web` Queries (4 total)

1. `"Kopczyński" OR "Kopczynski" "CSL" "2011" "367" OR "trivial automaton"`
2. `"Kopczyński" OR "Kopczynski" ("universal" OR "language" OR "finite languages" OR "regular languages") ("NP-complete" OR "depth 2" OR "depth 3" OR "trivial")`
3. `"10.4230/LIPIcs.CSL.2011.367" OR "Eryk Kopczyński" "open question" OR "open problem"`
4. `"Consistency of Injective Tree Patterns" "Kopczy" OR "trivial" OR "trees in trees" OR "depth 2" OR "depth 3"`

No prior resolution of the depth-2 PTIME / depth-3 NP-completeness dichotomy for Kopczyński's trivial-automaton Problem 4.2 appeared in any result.

## 5. Disclosed Residuals

1. `OpenAlex` held off until `~2026-12-24T04:40Z`.
2. `Groz (2012)` PhD thesis PDF (*XML Security Views: Queries, Updates, and Schemas*) not downloaded/grepped (check in G3 via HAL if public).
3. `DBLP` skipped (Anubis PoW); `arXiv API` not retried after earlier `429`.
4. Note for G3: confirm the exact `"trivial automaton"` phrase in `TARGET.md` (`|Σ|=1, |Q|=1, |δ|=1`) matches `CSL 2011` p. 370/378–379, and check whether depth-2 bipartite matching with arbitrary regexes/NFAs handles `ε`-disjointness and non-empty offset `w_p ∈ L(p_0, p) \ {ε}` cleanly.
