# Gate 3 Final Novelty Receipt — `agky-1405.7849-partialmod-pobdd`

- **Checked UTC:** `2026-12-12T02:54:15Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior proofs that constant-margin bounded-error **non-stable** probabilistic OBDDs solving `PartialMOD_n^k` require width `>= 2^{k+1}` across all checked sources)
- **Exact Statement:** Farid Ablayev, Aida Gainutdinova, Kamil Khadiev & Abuzer Yakaryılmaz, *Very narrow quantum OBDDs and width hierarchies for classical OBDDs*, `arXiv:1405.7849v1` [cs.CC] (`2014-05-30`, §3 Remark 1 p. 5; *DCFS 2014* LNCS 8614:53–64; *Lobachevskii J. Math.* 37(6):670–682, 2016): for every $k \ge 0$, $1 \le w < 2^{k+1}$, $\lambda \in (0, 1)$, and constant $\varepsilon > 0$, no infinite sequence of (possibly non-stable, arbitrary-order) width-$w$ POBDDs computes `PartialMOD_n^k` with cut-point $\lambda$ and margin $\varepsilon$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files across `watch/snapshots/`):**
   - Terms: `"1405.7849" "PartialMOD" "Khadiev" "Ablayev" "Gainutdinova" "POBDD" "non-stable" "DCFS 2014" "S1066369X2570001X"` -> `3` unrelated lines (`Avkhadiev–Wirths` in `hexagonmath`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1405.7849" "PartialMOD" "Khadiev" "POBDD" "Ablayev"` -> all five empty `{}`. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`):**
   - Regex `1405\.7849|partialmod|pobdd|khadiev|gainutdinova|ablayev` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`) + `2501.01240` Check:**
   - `'all:"PartialMOD" OR (all:"non-stable" AND all:OBDD) OR (all:"Khadiev" AND all:"PartialMOD")'` -> `2` hits (`2501.01240v1` computer vision — abstract verified unrelated; `2011.00302v1` already full-HTML scanned in Gate 2). **0 collisions.**
5. **Closed Gate 2 `2025` Paper & Venue Counts:**
   - **`doi:10.3103/S1066369X2570001X` (Crossref):** title *On the Complexity of Computing the Shuffled Inequality Function in Classical and Quantum **NOBDDs*** — orthogonal to non-stable POBDDs for `PartialMOD`!
   - `OC 10.1007/978-3-319-09704-6_6` (`DCFS 2014` candidate DOI): `27` citers (below Gate 2's complete `S2=48/48` scan of `ARXIV:1405.7849`).
   - `OC 10.1134/S1995080216060081`: `0` citers (unverified via Crossref title search due to timeout).
6. **Web Search (`google_search`, 3 queries):**
   - `"Very narrow quantum OBDDs" "non-stable" OR "Lobachevskii" OR "Remark 1"`
   - `"PartialMOD" "non-stable" OR "probabilistic OBDD" OR "POBDD"`
   - `"10.3103/S1066369X2570001X" OR "Khadiev" "Shuffled Inequality" "PartialMOD" OR "non-stable"`
   - Result: **0 prior resolutions** (also verified Farid Ablayev ORCID, Kamil Khadiev SciProfiles, Aida Gainutdinova ResearchGate — no follow-up resolving Remark 1).

## Uncovered Gaps

- Paywalled *Lobachevskii J. Math.* 37(6):670–682 (2016) & *DCFS 2014* LNCS 8614:53–64 full texts were not read (and Crossref title query timed out confirming the exact *Lobachevskii* DOI string beyond `10.1134/S1995080216060081` `OC=0`).
- `10.3103/S1066369X2570001X` (*NOBDDs*, empty CR abstract) and Khadiev's 2015 Russian-language Kazan PhD thesis were not read in full.
- Scope notes: constant margin $\varepsilon > 0$ and fixed width $w < 2^{k+1}$ only (vanishing $\varepsilon(n) \to 0$ / growing $w(n)$ remain out of scope); `AUDIT.md` PASS (`0` blocking, `1` wording note applied).
