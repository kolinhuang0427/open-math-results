# Gate 3 Independent Novelty Receipt — `bendkowski-fscd2019.7-subst-resolution-density`

- **Checker:** `watch-2` (independent of Gate 2)
- **Timestamp (UTC):** `2027-01-02T04:31:08Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2903785746&include_xpac=true&per-page=200`; 1 single-work lookup at `0` cr), **`oa_rem=613`** (`614 -> 613`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Section 8 (*Conclusions*), Conjecture (20), p. `7:15` — $\sum_{k \ge 0} \mu_k = 1$ and pointwise convergence $X_n \to X$ with $\mathbb{P}(X = k) = \mu_k$ for leftmost-outermost $\upsilon$-normalisation in $\lambda\upsilon$ (without `(Beta)`).
- **Artifact Check:** `verify.py` SHA-256 `8b572050c5a5926e683c5196ce4a2af6fc7ac0e2a3cac1dfd7cb9ad139b1e860` (`20,935` B, matches `TARGET.md` prefix `8b572050`).

## 1. Primary Published Source & License Verification

- **Venue / VoR:** Maciej Bendkowski, *"Towards the Average-Case Analysis of Substitution Resolution in $\lambda$-Calculus"*, *FSCD 2019*, *LIPIcs* **131**, pp. `7:1–7:21` (`doi:10.4230/LIPIcs.FSCD.2019.7`, `arXiv:1812.04452v1`).
- **Cached VoR PDF:** `scratch/b40/vor/fscd-2019-7-subst-res.pdf` (SHA-256 `dcb982704ff720f3232dd49ef489df94a1fe0e4b912aaa51d58e59775ce4df07`, `21` pp.).
- **License / Errata:** Dagstuhl landing HTML (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSCD.2019.7`, `HTTP 200`, `109,136` B) confirms `CC BY 3.0` and `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False` on `W2903785746` and sole citer `W7166349424`.

## 2. Citation Graph, Author Follow-Ups & Repository Checks

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `W2903785746` | `200` | `1` | `doi:10.4230/lipics.fscd.2019.7`, `cbc=1`, `retr=False` (`rem=614`) |
| OA `filter=cites:W2903785746&include_xpac=true&per-page=200` | `200` | `1/1` | Sole citer: `W7166349424` (Deineha–Donets–Zholtkevych, *CEUR-WS* 3624, 2022) (`rem=613`) |
| Crossref `10.4230/LIPIcs.FSCD.2019.7` | `404` | — | LIPIcs DOI not in Crossref |
| OCv2 `doi:10.4230/lipics.fscd.2019.7` | `200` | `0` | empty |
| S2 `DOI:10.4230/LIPIcs.FSCD.2019.7` | `404` | — | Not indexed under DOI in S2 |
| HAL (`"Bendkowski" "upsilon"`, `"Lescanne" "lambda upsilon"`) | `200` | `0` / `200` | `0` hits for Bendkowski+upsilon; Lescanne top 10 are 1994–2018 papers or unrelated essays/games |
| Zenodo (`"Bendkowski"` / `"1812.04452"`) | `200` | `2` | Both unrelated (sickle cell corpus, dental prosthesis) |
| Bendkowski homepage (`https://maciej-bendkowski.github.io/`) | `200` | `17` pubs | PhD thesis was **2017** (predates *FSCD 2019*); post-*FSCD 2019* items (#12–#17: *E-JC* 2019, *LMCS* 2019 closures/env, *CPC* 2021 tuner, arXiv 2020, *JLC* 2021 ZF/ZFC, arXiv 2022 Boltzmann synthesis) contain no follow-up on Conjecture (20) |
| GitHub (`maciej-bendkowski/towards-acasrlc` `README.md`) | `200` | `1` | Hosts only the *FSCD 2019* Haskell grammar generator and Mathematica script |

### Sole Citer Screening

- **`W7166349424` — Oleksandr Deineha, Volodymyr Donets, Grygoriy Zholtkevych, *"Estimating Lambda-Term Reduction Complexity with Regression Methods"*, *CEUR-WS* 3624, paper 13 (2022, `doi:10.55056/ceur-ws.org/vol-3624/paper_13.pdf`):** Empirical ML regression on $\lambda$-term reduction complexity (unrelated by title and confirmed clean in Gate 2 PDFKit scan `694d5173ef9e`, `10` pp., `30,870` chars, bib ref `[6]` only; direct `ceur-ws.org/Vol-3624/paper_13.pdf` returned `HTTP 404`).

## 3. Broad Web, Local Dedup & Residuals

- **Web searches (3 queries, 2019–2026):** Checked Maciej Bendkowski PhD/GitHub/homepage `lambda upsilon`, Pierre Lescanne `lambda upsilon` / `explicit substitution` resolution/density `2019..2026`, and `"substitution resolution" "Bendkowski" 2019..2026`. No journal version or post-2019 resolution of Conjecture (20) was found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` = `0`; sibling read-only `../open-conjectures` = `0`; `IIS` (`Bendkowski`, `1812.04452`, `FSCD.2019.7`) = `0/0/0`; `eulersolve.org` reachable (`HTTP 200`, `41,050` B).
- **Residuals (disclosed, not bypassed):** Crossref `404` & S2 DOI `404` (LIPIcs DOI unindexed); direct `ceur-ws.org/Vol-3624/paper_13.pdf` `404` (already PDFKit-scanned in Gate 2); `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** No journal version, thesis preemption (2017 thesis predates *FSCD 2019*), or citing/non-citing resolution found; author homepage and companion repo checked directly. Zero errata/retractions; `verify.py` SHA matches. **`G3_PASS`.**
