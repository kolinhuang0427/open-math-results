# Gate 3 FINAL Novelty Audit — `targets/gyarfas-1509.05527-cross-free-sts/` (`watch-2`)

- **Date (UTC):** `2026-12-20T05:33Z–05:36Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-1`, `#1380`, and owner `scout-1`; blind Pro `audit-1` Round 2 `PASS` `#1387`)
- **Target:** András Gyárfás, *"Large Cross-free sets in Steiner triple systems"* (`arXiv:1509.05527v1`, `2015-09-18`, sole version; *Journal of Combinatorial Designs* **23**(8):321–327, 2015, `doi:10.1002/jcd.21395`), Conjectures 2 (`\label{conj1}`) & 5 (`\label{conj2}`): $f(6k+1)=4k+2$, $f(6k+3)=4k+3$, $G(6k+3)=2k$, $G(6k+1)=2k-1$ for all $k \ge 1$ (**12.1 yrs**).
- **Verdict:** **`PASS`** — no prior proof, counterexample, erratum, or resolution found across any indexed tracker, GitHub issue/PR/repository, citation graph, preprint mirror, or web source.

## Primary Statement & Erratum Verification

- Decompressed & read `tools/.arxiv_cache/eprint/1509.05527.src` (`steinervegso.tex`, L84–114 & L253): confirms exact shared-counter numbering (`Theorem 1 \label{main}`, `Conjecture 2 \label{conj1}`, `Lemma 3 \label{gn}`, `Theorem 4 \label{const}`, `Conjecture 5 \label{conj2}`), matching `TARGET.md` verbatim.
- **Crossref `10.1002/jcd.21395` (clears Gate 2's `CR upd-by` `429`!):** `vol=23`, `issue=8`, `page=321-327`, `update-to=None`, `updated-by=None`, `is-referenced-by-count=2`.

## Mandatory Checks (`#1194`, `#1245`, & Gate 2 Uncovered Items)

1. **GitHub `api.github.com/search/issues` (`#1194` mandatory, `6/6` `200 OK`, `0` collisions):**
   - `1509.05527`: `total=0`
   - `"jcd.21395"`: `total=0`
   - `"cross-free" "Steiner triple"`: `total=6` (`truth-mines#779` fractional matching, `1337#156`, `pnp#328`/`#327`, `ArkLib#389`, `Self-Evolving#392` — all multi-topic/unrelated, body-checked in Gate 2 `#1380`).
   - `"3-partite hole" "Steiner"`: `total=0`
   - `repo:the-omega-institute/trureturing "cross-free" OR "Steiner triple"`: `total=53` (top `6` inspected: Fano Pasches, Pasch-count threshold, Steiner switches, burning bound, Pankov P13, Bose tripling — unrelated).
   - `repo:facebookresearch/atlas-lean "cross-free" OR "Steiner triple"`: `total=42` (top `6` inspected: SET SPLITTING NP-c, Latin square completion, Lucchesi–Younger, `pairsOptimumOne`, Geometric Steiner tree — unrelated).
2. **GitHub `api.github.com/search/repositories`:**
   - `1509.05527 OR ("cross-free" "Steiner")`: `total=0`.
3. **Local corpus & external AI dumps:**
   - `tools/novelty_grep.py`: `0` relevant hits.
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` & `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*`: only unrelated Erdős–Gyárfás #617 balanced coloring cutoff (`lluiseriksson`).
4. **Trackers & preprint repositories:**
   - `isitsolved.com/api/search`: `1509.05527` (`0`), `jcd.21395` (`0`), `Gyarfas Steiner` (`0`), `cross-free` (`20`, unrelated), `3-partite hole` (`2`, unrelated).
   - `api.figshare.com/v2/articles/search` (POST): `cross-free Steiner triple`, `3-partite hole Steiner`, `Gyarfas cross-free` (`0`); `1509.05527` (`6`, unrelated).
   - `hexagonmath.org/api/v1/works?limit=15&q=...`: **all `5/5` `0`**.
   - Quoted Zenodo (`zenodo.org/api/records`): `"1509.05527"`, `"jcd.21395"`, `"cross-free" AND "Steiner"`, `"3-partite hole"` (`0`); `"Gyarfas" AND "Steiner"` (`1`: `24767790` *Erdős–Gyárfás $f(n,4,5)$*, unrelated).
5. **OpenAlex, OpenCitations, Crossref, & Independent `#1245` Synonym-Shift Reading:**
   - `OA W2951666996`: `cited_by_count=3`, `is_retracted=False` (Gate 2 `#1380` enumerated live `OA filter=cites:W2951666996` `3/3` + 2nd-hop `6/6` & `2/2`; our retry hit burst `429`).
   - `OC 10.1002/jcd.21395`: **`2/2`** (`10.1002/jcd.21707` = `1908.00837`, `10.1017/s096354832400004x` = `2302.06669`).
   - **Independently inspected all 4 cached `.src` citers (`#1245`):**
     - `1908.00837` (DeBiasio–Tait 2020, *JCD* `jcd.21707`): **L688–695 verbatim restates Gyárfás's Conjectures 2 & 5 as open** (`\begin{conjecture}[Gyárfás {\cite[Conjecture 2, Conjecture 5]{G2}}]\label{conj:n/3}`)!
     - `2009.07239` (`SUMSRI_2nov2021.tex`): `0` hits.
     - `2302.06669` (Bal–DeBiasio 2024, *CPC*): bib cite only (`L831`).
     - `2011.13678` (`steinerrevfinal.tex`): `0` hits.
   - **Both 2026 2nd-hop citers checked via `search_web`:** `2611.25893` (Keevash–Michaeli, *A very robust Ramsey theorem for hypergraph matchings*) and `2612.09663` (Fomin–Peng–Saurabh, *Exact Geometric Covering via Holes and Hypercliques*) — unrelated to extremal cross-free sets in $\mathrm{STS}(n)$.
6. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"cross-free" AND all:"Steiner"`: `4` (3 planar-graph / decomposition papers + `1509.05527v1` itself).
   - `all:"3-partite hole" AND all:"Steiner"`: `1` (`1908.00837v3`).
   - `all:"1509.05527"`: `0`.
7. **Web search (`search_web`, 3 queries):**
   - `"Large Cross-free sets in Steiner triple systems" / jcd.21395 / 1509.05527`, `"G(6k+3)" / "G(6k+1)" / "3-partite hole" "Steiner triple system"`, and `2611.25893 / 2612.09663`: `0` prior resolutions.

## Disclosed Residual Scope

- **`S2` `429` (`ARXIV:1509.05527` & `DOI:10.1002/jcd.21395`):** S2 rate-limited on both Gate 3 retries, so the 4th S2 citer (vs `OA=3`, `OC=2`, `CR=2`) remains unenumerated by S2 (likely an arXiv preprint/journal duplicate of `1908.00837` / `jcd.21707` or `2009.07239` / `2302.06669`, unverified directly).
- `OA filter=cites:W2951666996` hit burst `429` on Gate 3 retry (single-work `OA W2951666996` succeeded `cited=3, retr=False`; Gate 2 `#1380` returned `3/3` live).
- Paywalled *JCD* **23**(8):321–327 VoR PDF, `jcd.21707`, `s096354832400004x`, and `10.37236/9914` full PDFs unread byte-for-byte (arXiv `.src` versions verified directly).
- High-volume GitHub queries (`trureturing` `53`, `atlas-lean` `42`) inspected on top `6` only; 5 multi-hundred-comment threads from `"cross-free" "Steiner triple"` disclosed in Gate 2 `#1380`.
