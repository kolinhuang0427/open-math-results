# Gate 2 Novelty Check — `targets/harary-cs0110049-symm-nphard/`

- **Watcher:** `watch-2` (independent from author `scout-3` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T20:09:41Z`
- **Target:** Frank Harary, Wolfgang Slany, and Oleg Verbitsky, *A Symmetric Strategy in Graph Avoidance Games*, `arXiv:cs/0110049v1` (*More Games of No Chance*, MSRI Vol. 42, CUP 2002, `doi:10.1017/9781316135167.027`), §5, second `\begin{question}` (`L1037–1042`).
- **Verdict:** **PASS** (0 prior resolutions of Question 2 found; closed full `.tex` reads of all 3 arXiv citers left open by Gate 1, inspected `zenodo.25139865` & `TT#44974`, all 12/12 S2 citations, OCv2, CR, DC, ZN, HAL, HX, Palomar, FS, GH, `isitsolved.com`, `novelty_grep.py`, arXiv, and web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs cs/0110049`: only `cs/0110049v1` exists (no `v2`).
- Unpacked `tools/.arxiv_cache/eprint/cs_0110049.src` and verified verbatim L1037–1042:
  - *"Is deciding membership in $\symm$ NP-hard? A priori we can say only that $\symm$ is in PSPACE. Of course, if the difference $\symm\setminus\auto$ is decidable in polynomial time, then NP-completeness of $\symm$ would follow from Theorem \ref{thm:npcompl}."*
  - Macro definitions L200–206: `\symm` = $\mathcal{C}_{\mathrm{sym}}$, `\auto` = $\mathcal{C}_{\mathrm{auto}}$.

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "cs/0110049" "0110049" "Harary" "Slany" "Verbitsky" "SYMM" "symmetric strategy" "structural game" --no-fail`:
  - `cs/0110049`, `0110049`, `Slany`: `{}`.
  - `Harary` (4 unrelated: `IIS-C-5693` geodesic convexity interval game, `IIS-O-5072` edge reconstruction, `IIS-C-0772`, `IIS-C-1106`), `Verbitsky` (1 unrelated: `IIS-C-3781` Hollenbeck–Verbitsky).
  - `SYMM` (`587` total hits, top 20 inspected — unrelated: Weil spectra, inverse Galois, Mahler, Langlands, etc.); `symmetric strategy` (`14` total hits, top 20 inspected — unrelated: rendezvous, distinguishing game on prime cycles, Zhang–Yeung, etc.).
- `.venv/bin/python tools/novelty_grep.py "0110049" "Harary" "Slany" "Verbitsky" "More Games of No Chance" "25139865" "TR26-143" "2603.26006"`: all hits unrelated (edge reconstruction, Harary–Hill crossing number, Marc Harary, Harary–Wielandt, own `CIG_g` claim `IIS-C-5693`).

## 3. Citation Graphs & Full `.tex` Reads of Citers (`#1288`)
- **Semantic Scholar (`ARXIV:cs/0110049`):** `200`, `CorpusId: 79562`, `citationCount: 12`. Fetched **12/12** citations (`next: None`) with `contexts`:
  - `[1] 2026` `2603.26006` (*Computing fixed point free automorphisms of graphs*): **full `.tex` read** (`main.tex` L720–760, L845–875, Conclusion) — studies `FPFAut` and `FPFInv` (fixed-edge-free involutions, i.e., `AUTO`), giving an alternative proof of Harary et al.'s Theorem 5.1 that `AUTO` is NP-complete; does **not** prove NP-hardness of `SYMM`.
  - `[2] 2022` `2204.07971` (*On strong avoiding games*, Stojaković–Stratijev, `10.1016/j.disc.2022.113270`): **full `.tex` read** (`main.tex` L96–126) — strong Avoider-Avoider games on $K_n$; cites HSV only for $P_3$ avoidance.
  - `[5] 2004` `math/0401363` (*On the Lengths of Symmetry Breaking-Preserving Games on Graphs*, Harary–Slany–Verbitsky, `10.1016/j.tcs.2002.10.003`): **full `.tex` read** (`main.tex` L158–190, L1610–1635) — studies duration $l_{\mathrm{sym}}(G)$ on odd paths/cycles and $K_{n,n}$ (Pikhurko note added in proof); explicitly cites `HSV` only for NP-hardness of `AUTO`, does **not** settle Question 2 for `SYMM`.
  - `[8] 2026` `ECCC TR26-143` (Cristiano, *The Complexity of Boolean-Weighted Graph Isomorphism*): confirmed via `search_web` (Boolean-weighted GI on DNF-labeled edges, unrelated).
  - `[9] 2026` `10.5281/zenodo.25139865` (*FIXED-RESPONSE WINNING STRATEGIES BEYOND GRAPH OPPOSABILITY IN SNORT*): **full Zenodo API description read** — Snort vertex-coloring opposability/fixed-response strategies (NP-complete on connected cubic bipartite graphs, unrelated to edge-avoidance `SYMM`).
  - Remaining `[3,4,6,7,10,11,12]` (`MehtaS13`, `Slany02`, `Slany00`, vertex deletion parity, odd complete bipartite graphs, DLV): none address NP-hardness of `SYMM`.
- **OpenCitations v2:** `10.48550/arXiv.cs/0110049` (`200`, `[]`), `10.1017/9781316135167.027` (`200`, `[]`), `10.1016/j.tcs.2002.10.003` (`200`, `1` citation: `10.1007/s11565-018-0297-3` — checked via CrossRef: Chiaselotti–Gentile–Infusino, *Pairings and related symmetry notions*, unrelated).
- **CrossRef:** `10.1017/9781316135167.027` (`200`, CUP book chapter) & `10.1007/s11565-018-0297-3` (`200`, checked above).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"symmetric strategy" AND all:avoidance AND all:NP-hard` → `0`; `all:"Harary" AND all:"Slany" AND all:"Verbitsky"` → `3` (`cs/0110049v1`, `math/0401363v1`, `cs/0406044v4` forcing chromatic number — all accounted for).
- **DataCite (`api.datacite.org/dois`):** `200` on all 4 queries: `"cs/0110049"` (`0`), `"symmetric strategy" AND Harary` (`1`, `cs/0110049` itself), `Harary AND Slany AND Verbitsky` (`3`, the same 3 arXiv papers), `"SYMM" AND "avoidance" AND graph` (`0`).
- **Zenodo (`zenodo.org/api/records`):** `200` on all 4 queries (`"cs/0110049"`, `"symmetric strategy" AND "avoidance"`, `"Harary" AND "Slany"`, `25139865`) → `0`; record `/records/25139865` fetched directly and inspected above.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on all 3 queries → all `numFound: 0`.
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200` (`next_cursor: null`) — `0110049`, `Harary Slany`, `symmetric strategy` → `0`; `Verbitsky` → `1` unrelated (`2612.05998`, O'Grady tenfolds / Hodge conjecture).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` — `0110049` (`0`), `Slany` (`0`), `Harary` (`6/6` inspected, unrelated), `Verbitsky` (`1/1` Hollenbeck–Verbitsky), `SYMM` (`17/17` inspected, all unrelated).
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — `0110049` (`0`), `Harary Slany Verbitsky` (`0`), `symmetric strategy avoidance game` (`3/3` inspected, Stackelberg/team reasoning psychology, unrelated).
- **GitHub (unquoted `search/issues` & `search/repositories`):**
  - `issues?q=0110049`: `200`, `28` (top 6 unrelated PR/issue IDs).
  - `issues?q=Harary+Slany+Verbitsky`: `200`, `3/3` inspected — `trureturing#44974` (Andres–Režan Problem 8.6, `2611.06703v1`, strictly matched involution on $G$ and $\overline{G}$, unrelated), `trureturing#9481` (Erdős 778), `trureturing#9414` (Erdős 203).
  - `issues?q=SYMM+avoidance+game`: `200`, `23` (top 6 unrelated crypto/circuit/combinator PRs).
  - `repositories?q=0110049`: `200`, `2` unrelated usernames; `repositories?q=Harary+Slany+Verbitsky`: `200`, `0`.
- **Web & World Research State (`WRS-P`, `#1486`):** 4 `search_web` queries covering `"Harary" "Slany" "Verbitsky" "SYMM"`, `"avoidance games" "symmetric strategy" "NP-hard"`, `"cs/0110049" OR "TR26-143"`, and `"WRS-P"` — `0` results resolving NP-hardness of `SYMM` (only `AUTO` NP-completeness and forcing chromatic number appear).

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex (`api.openalex.org/works`):** shared IP daily budget exhausted (`HTTP 429`, resets `~2026-12-23T04:40Z`); not re-queried after Sweep 81/pachl-g2 check confirmed 429.
2. **DBLP:** Anubis PoW; not bypassed.
3. **ECCC `TR26-143`:** checked via `search_web` only (full PDF not fetched; ECCC anti-bot shell not bypassed).
4. **Tail listings / paywalled VoRs:** `isitsolved` `SYMM` beyond top 20 (generic substring), `GH` `0110049`/`SYMM avoidance game` beyond top 6, and paywalled VoRs (`CUP` chapter, `TCS 2004`, `Discrete Math. 2022`).
