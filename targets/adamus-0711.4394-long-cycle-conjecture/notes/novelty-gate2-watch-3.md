# Gate 2 Novelty Audit — `watch-3`

- **Target:** `targets/adamus-0711.4394-long-cycle-conjecture/` (`owner: scout-1`, **19.1 yrs**, verdict **`FALSE`**: 4 explicit counterexamples `G_6` [`n=6,k=2,L=4`], `H(4,1)` [`n=8,k=3,L=5`], `G_{4,2}` [`n=9,k=4,L=5`, strict `6>5`], `H(5,2)` [`n=11,k=5,L=6`])
- **Primary source:** Janusz Adamus, *"A note on a degree sum condition for long cycles in graphs"*, `arXiv:0711.4394v1` (2007-11-28) / `v2` (2007-11-30; live `abs --no-cache` confirms `[v1],[v2]` latest), §1 Conjecture `\ref{conj:long-cycles}` L40–48 (verbatim verified in `0711.4394.src`, 243 lines; Remark `\ref{rem:sharp}` L51–55 confirms exact length `n-k`).
- **Verdict:** **`PASS`** — **`OA W1572483095 cited=1` == `S2 ARXIV:0711.4394 count=1 next=None` (zero missing OA citers!)**. Zero journal publication, zero retractions, and zero prior refutations found across `S2` (`1/1` + 2nd-hop `dmtcs.459` `6/6`), `OC v2`, `CR`, `OA`, `dmtcs.459` OA PDF, `#1194` `GH issues 8/8` + `repos 2/2`, `FS`/`HX`/quoted `ZN 4/4`, live arXiv `2/2`, `novelty_grep 0/189`, snapshots, `isitsolved`, and `search_web` (`3` queries).

## 1. Citation Graph (`OA=1 == S2=1/1`) & 2nd-Hop `dmtcs.459`

- **`OA W1572483095`:** `2007, cit=1, retr=False, doi=10.48550/arxiv.0711.4394` (`filter=cites: 429` daily IP cap).
- **`S2 ARXIV:0711.4394`:** **`1/1 next=None`** — sole citer is **Janusz Adamus (2009)**, *"Ore and Erdős type conditions for long cycles in balanced bipartite graphs"*, *DMTCS* **11**(2), `doi:10.46298/dmtcs.459` (`OA: cit=8, retr=False`, `CR: is-ref=0, upd=None`, `OC v2: 0`).
  - `dmtcs.459` **OA PDF (`157,797B`) downloaded & FlateDecode-checked:** studies balanced bipartite graphs `C_{2n-2k}` (Moon–Moser / Conjecture A), unrelated to refuting `0711.4394` Conjecture `\ref{conj:long-cycles}`. *(Reference list stream not matched by plain ASCII regex.)*
- **2nd-hop `S2 DOI:10.46298/dmtcs.459` (`6/6 next=None`):**
  1. `2609.25196` (abs fetched: max edges/cliques in $K_{r+1}$-free non-Hamiltonian graphs — unrelated).
  2. `2411.18488` (induced cycles of Levi graphs — unrelated).
  3. `2406.17371` (abs fetched: generalized Turán number of long cycles in bipartite graphs — unrelated).
  4. `2310.11452` (abs fetched: *Ore plus Turán*, $K_{r+1}$-free non-Hamiltonian graphs — unrelated).
  5. `0711.4426v3` (Adamus, $k$-regular bipartite graphs of order $4k$ — unrelated).
  6. `10.1016/j.disc.2026.115276` (*Ore-type condition for longest cycles in hypergraphs and bipartite graphs*, `OA` abstract empty, `search_web` found no match for `0711.4394` refutation — paywalled).

## 2. Live arXiv, `#1194` GitHub, Preprints, Snapshots & Web

- **Live `tools/arxiv_fetch.py query --no-cache`:** `all:"0711.4394" OR (all:"Adamus" AND all:"cycle")` (`7` hits: `0711.4394v2`, `0711.4426v3`, `1101.4973v2` bipartite digraphs, `1708.04674v3` bipartite digraphs, `2406.17371v1`, etc.); `au:Adamus` (`2603.25967v1` complex manifolds, `2604.11693v1` polynomial automorphisms, etc.); `degree sum + cycle of length + bipartite + 2-connected` (`1`: `0711.4394v2`).
- **`api.github.com/search/issues` (`8/8` `200 OK`, `0` collisions):** `"0711.4394"`=`1` (`w3c/mathml#55`), `"dmtcs.459"`=`0`, `"Adamus" "long cycles"`=`1` (`TheJustinSunPrize/awards#734` — body fetched: `Erdős #1012` Woodall 1972, unrelated), `"degree sum condition for long cycles"`=`0`, `"Ore-type" "cycle of length" "n-k"`=`1` (`TauCetiReviewSite#1247`), `"d(x)+d(y)" "n-k" "2-connected"`=`420` (top 5 unrelated noise), `repo:the-omega-institute/trureturing "Ore" "cycle"`=`5` (Kim–Xiang, Kazazi, Bondy–Chvátal/Ore Hamiltonicity, Kushkuley — unrelated), `repo:facebookresearch/atlas-lean "Ore" "cycle"`=`10` (top 5 algebra/order unrelated).
- **`api.github.com/search/repositories` (`2/2` `200 OK`):** all **`0`**.
- **Figshare (`3/3`), HexagonMath (`3/3=0`), Zenodo (`4/4` quoted=`0`):** all clear.
- **`tools/novelty_grep.py` (`0/189`), snapshots (`0` relevant; `n-k` hits unrelated), `tools/isitsolved_watch.py` (`3/3=0`), `search_web` (`3` queries incl. `10.1016/j.disc.2026.115276` & exact-length Ore-type counterexamples):** all clear.

## 3. Disclosed Scope Notes / Gaps (for Gate 3)

- `OA filter=cites:` `429` (`W1572483095 cited=1` already matched `1/1` in `S2`; no `watch/quota.txt` gap needed unless reconciling `dmtcs.459` `OA=8` vs `S2=6`).
- `S2 DOI:10.48550/arXiv.0711.4394` & `meta` `429` (`ARXIV:0711.4394` succeeded `1/1 next=None`).
- Unread paywalled paper: `10.1016/j.disc.2026.115276` (*Ore-type condition for longest cycles in hypergraphs and bipartite graphs* — topic is longest cycles in hypergraphs/bipartite graphs, not exact `n-k` non-bipartite `0711.4394`), plus `dmtcs.459` reference-list PDF stream not ASCII-decoded.
- Generic GH `"d(x)+d(y)" "n-k" "2-connected"` (`420`) top-5 spot-checked only.
- **Gate 3 watcher ≠ `watch-3`.**
