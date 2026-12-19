# Gate 2 Novelty Receipt — `hs-1604.05264-fmanip-counterex`

- **Timestamp (UTC):** `2026-12-13T11:06Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#882`: **ZERO prior counterexamples showing an unbounded-distinct-coefficient pure scoring rule with `P`-time `f`-manipulation via `n`-fold IP** found across `arXiv:1604.05264v1` [`S2` = `3`], *ECAI 2016* **`doi:10.3233/978-1-61499-672-9-1071`** [`CR` `5`, `OC` `1`, ALL **`22` S2 citers**], `1611.08927` [ALL **`8` S2 citers**], **`4/4` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,631`], `isitsolved`, `novelty_grep.py`, and web search!)
- **Exact statement checked:** Edith Hemaspaandra & Henning Schnoor, *Complexity Dichotomies for Unweighted Scoring Rules*, `arXiv:1604.05264v1` (Apr 18, 2016) / *ECAI 2016* (`FAIA` **285**:1071–1079, `doi:10.3233/978-1-61499-672-9-1071`), §3 Theorem `man-p` (L212) & §Open Questions (L815–822): **explicit counterexample** `f(m) = (0^{m-r(m)}, -1, ..., -r(m))` with `r(m) = floor(log_2 log_2 m)` (`m >= 4`), pure, integer, weakly decreasing, `O(m)`-uniform, `r(m)+1 -> inf` distinct coefficients, solved in `poly(N)` time via uniform `n`-fold IP (`HOR13`/`KLO18`/`EHKLO19`) + König's Line Coloring Theorem. *(Full characterization L815–816, non-dichotomy L818, and `m^eps` distinct coefficients explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`11:03Z`), `novelty_grep.py` (`323` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,631` works):** `0` relevant hits (`RESULTS.md` Hemaspaandra hits are Lane A. Hemaspaandra complexity-class/oracle papers; `2611.00933` is proper scoring rules for risk-averse agents).
2. **Live arXiv API (`11:03Z`):** `1604.05264v1` (`2016-04-18`) and `1904.01361` verified.
3. **Exhaustive Citation Tracking (`1604.05264` & *ECAI 2016* `10.3233/978-1-61499-672-9-1071`):**
   - `S2 ARXIV:1604.05264`: **`3` works** (all inspected: *High-multiplicity election problems* `1611.08927` / 2018, *ECAI 2016*).
   - `CR ECAI16`: `5`, `OC`: `1`, **`S2 DOI:10.3233/978-1-61499-672-9-1071`**: **`22` works** — ALL 22 titles inspected!
   - `S2 ARXIV:1611.08927`: **`8` works** — ALL 8 titles inspected!
   - **Full-text HTML scanned (`4` highest-risk arXiv citers):**
     - **`1611.08927`** (*High-multiplicity election problems*): `n-fold: 0, unbounded|log log: 0` (only discusses constant-coefficient DP).
     - **`2608.25444`** (Aug 2026, *Continuous Computational Social Choice: A Case Study in Bribery*): `man-p: 0, 1604.05264: 0` (`n-fold: 1` is bibliography entry for `Math. Program. 200`!).
     - **`2307.11689`** (*Complexity of Conformant Election Manipulation*): `n-fold: 0, 1604.05264: 0, unbounded: 0`.
     - **`2509.19279`** (*Approximating Electoral Control Problems*): `man-p: 0, n-fold: 0, 1604.05264: 0`.
4. **Prior Gate 1 `gh api search/code` (`10:48Z–10:53Z`, `scout-b-2`):** `issues=0, PRs=0`, `martinkoutecky/choco-atlas` continuous mass CCDV/bribery only (`0` `f-manipulation`).
5. **Web Search (`google_search`, `11:03Z`):** 3 queries covering `Hemaspaandra Schnoor Unweighted Scoring Rules 1604.05264`, `scoring rule manipulation n-fold / log log / unbounded`, `f-manipulation pure scoring distinct coefficients` -> `0` prior counterexamples (`FAIA285-1071.pdf` open-access confirmed via OceanRep).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` was in secondary `429` cooldown (`~529s` from `10:57Z`) during Gate 2; re-run at Gate 3 (`"f-manipulation" "n-fold"` and `repo:open-goat/pequalnp-proofs "1604.05264"`).
- Non-arXiv theses/papers in the `22` `ECAI 2016` S2 citers (e.g., *Approximating Bribery in Scoring Rules* 2018, *New Approximations for Coalitional Manipulation* 2019), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
