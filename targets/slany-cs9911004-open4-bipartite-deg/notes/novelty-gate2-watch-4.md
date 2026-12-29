# Gate 2 Novelty Audit — `targets/slany-cs9911004-open4-bipartite-deg/`

- **Auditor:** `watch-4` (independent of author `scout-3` and G1 checker `check-2`; `watch-4` **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T05:48:48Z`
- **Verdict:** **`PASS`** (zero prior solutions found for Slany Open Problem 4: Theorems 3–8 on bipartite or degree-restricted game graph $G$)

## 1. Primary Source Verification

- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_9911004v1.src` and `cs_9911004.src` (both `218,819` bytes, `SHA-256: 1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba`).
- **Member:** `dbai-tr-99-34.tex` (`2,515` lines), **`L2427–2431`** verbatim matches `TARGET.md` exactly (4th `\begin{open}`, immediately following Open Problem 3 at `L2421–2425`). No duplicate `.src` inside `targets/slany-cs9911004-open4-bipartite-deg/`.

## 2. Post-Reset OpenAlex `filter=cites:` Closure & Downstream Citers (`200 OK`)

- **`CG 2000` (`W60214748`, `10.1007/3-540-45579-5_12`):** **`12/12`** (`OCv2: 5/5`).
- **`arXiv:cs/9911004` (`W4394652280`):** **`4/4`**.
- **`TCS 2002` (`W1970539122`, `10.1016/S0304-3975(01)00179-7`):** **`9/9`** (`OCv2: 2/2`).
- **`Rahman–Watson 2023` (`W3046886515`, `10.1007/s00493-023-00026-7`):** **`26/26`**.
- **`CG 2025` / `arXiv:2411.10093` (`W4404569478`, `10.1007/978-3-031-92935-9_8`):** **`6/6`**.

### Key full-text `.tex`/`.bbl` & abstract verifications (`0` hits settling Open Problem 4)
1. **`2411.10093`** (*Bounded degree QBF and positional games*, *CG 2025*): cites Slany as background (`main.tex:L74`), studies bounded-degree QBF / Maker-Breaker hypergraphs / Domination game (`L391`) — does **not** prove Slany Open Problem 4 (explicitly credited by `TARGET.md` for `MB deg 5 r12` with corrected Appendix A proof).
2. **`2408.01479`** (*On the two problems in Ramsey achievement games*): strong Ramsey achievement numbers on $K_n$/$K_{n,n}$, not precolored `PSPACE`-completeness.
3. **`2303.04152`** + **`10.1007/s00236-025-00516-9`** (*Acta Informatica* 2026, Wang–Huang–Zhou–Klasing–Mao, *Ramsey achievement games on graphs: algorithms and bounds*): `search_web` confirms bipartite achievement *numbers* on $K_{n,n}$ for matchings/stars/double stars (not Slany's precolored decision problems).
4. **`2302.10972`** (*DAM* 2024/2025, Maker-Breaker on edge sets of graphs): $P_4$/star Maker-Breaker games without precolorings.
5. **`2209.11698`** (*STACS 2023*, *Avoidance games are PSPACE-Complete*): vertex Avoider-Enforcer on $K_{n,m}$ (`L792`), distinct from Slany's edge-coloring `GRamsey`/`GMisere-Ramsey`/`GRamsey+`.
6. **`2509.13819`** (*4-uniform Maker-Breaker and Maker-Maker games*): hypergraph/vertex games without precolorings.
7. **`2503.18163`** (*A unified convention for achievement positional games*, fetched & `.tex`-scanned): `0` hits on Slany/`GRamsey`/`GMisere`/`GAchieve`/`bipartite`/`degree-restricted`.
8. **OA abstracts checked (`2025–2026`):** `10.4230/lipics.fun.2026.5` (Token Positional Games), `10.4230/lipics.fun.2026.24` (Maker-Breaker Happy Vertex Game), `10.37236/13920` (5-uniform MB), `10.37236/14014` (rank-3 AE) — all distinct.
9. **Prior sibling scan reused (`#2571`):** `tel-04743945` (`2024` HAL thesis, `PDFKit` `171` pp., `0` `GAchieve`/precolor hits).

## 3. Additional Registries & Web Searches

- **`tools/novelty_grep.py`:** `0` hits across `462` files.
- **`tools/isitsolved_watch.py query --no-fail`** (`9911004`, `Slany`, `GRamsey`, `GMisere`, `GAchieve`, `bipartite Ramsey game`, `graph Ramsey game`, `achievement game`, `bounded degree Ramsey`): `0` matching claims.
- **Palomar CC0 (`data.palomar-registry.org/api/v1/results?q=...`, `200`):** `9911004`/`Slany`/`GRamsey`/`Maker-Breaker` (`0`), `Ramsey game` (`1` unrelated: `PALOMAR-2026-12-13-000011`).
- **HexagonMath (`200`):** `9911004`/`Slany`/`GRamsey`/`Maker-Breaker` (`0`), `bipartite Ramsey` (`2` unrelated extremal papers: `2612.04024`, `2612.01409`).
- **Zenodo (`200`):** `"9911004"` (`1` unrelated), `"Slany" AND "Ramsey"` (`0`), `"bipartite" AND "Ramsey game"` (`0`).
- **HAL (`200`):** `"Slany" AND "Ramsey"` (`0`), `"9911004"` (`3` unrelated), `"graph Ramsey games"` (`0`).
- **Figshare POST (`200`):** `0`/`0`.
- **GitHub (`api.github.com`, unquoted, `200`):** `repositories` (`0`), `issues` (`0`).
- **`search_web`:** 2 targeted queries on Slany Open Problem 4 + bipartite/degree-restricted `GRamsey`/`GMisere`/`GAchieve` `PSPACE-complete` — `0` prior resolutions found.

## 4. Disclosed Residuals

- **Paywalled / unfetched VoRs & theses:** `CG 2000`, `TCS 2002`, `DAM 2024`, `Acta Inform. 2026` (`s00236-025-00516-9`), `Combinatorica 2023`, `CG 2025` (`978-3-031-92935-9_8`), `2023` thesis `10.70675/0fbe079c...` (*Hypergraphs and the Maker-Breaker game*), `2022` *Avoidance game on Steiner triple systems*, `2026` *Maker-Breaker Largest Connected Subgraph Game in Trees*, `DBLP` Anubis PoW (not bypassed).
- **`S2` / `DC[9911004]`:** not re-polled (covered by post-reset `OA filter=cites:` `12/12 + 4/4 + 9/9 + 26/26 + 6/6` above and sibling `#2571`).
