# Gate 3 Final Novelty Receipt — `say-yakaryilmaz-1105.0165-l1-complement`

- **Checked UTC:** `2026-12-12T02:21:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior proofs that $\overline{L_1}$ is context-free or that $L_1$ admits a negative one-sided error $\frac{3}{4}$ `rtP1CA` across all checked sources)
- **Exact Statement:** A. C. Cem Say & Abuzer Yakaryılmaz, *Quantum counter automata*, `arXiv:1105.0165v2` (`2011-09-09`; *Int. J. Found. Comput. Sci.* 23(5):1099–1114, 2012, `doi:10.1142/S012905411250013X`), §3 Open Problem 1: affirmative resolution via $\overline{L_1} = L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$ into 4 simple `rtD1CA` languages (hence CFL), giving an explicit 18-state simple `rtP1CA` recognizing $L_1$ with negative one-sided error bound $\frac{3}{4}$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files across `watch/snapshots/`):**
   - Targeted terms: `"1105.0165" "1250013X" "rtP1CA" "rtD1CA" "quantum counter automata" "Yakaryılmaz" "Yakaryilmaz"` -> **`0` lines across `0/454` files**. **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1105.0165" "1250013X" "Yakaryilmaz" "quantum counter automata" "rtP1CA"` -> four empty `{}`; `quantum counter automata` returns only `IIS-C-4002` (`cs/0110005`) and `IIS-C-1604`. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `1105\.0165|yakaryilmaz|yakaryılmaz|rtp1ca|rtd1ca|quantum counter` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`) & `1105.0165` Version:**
   - `'all:"quantum counter" OR all:"rtP1CA" OR (all:"Yakaryilmaz" AND all:"counter")'` -> `26` hits (top recent unrelated: `2409.01924v1` post-quantum DoS, `2312.09388v1` Grover dominating set).
   - `1105.0165` cached abs + Google confirm `v2` (`2011-09-09`).
5. **Citation Tracking — Closed ALL `10/10` S2 Citers (`== OA c=10`, `CR=6`, `OC=6`):**
   - **Full HTML scans (all 6 returned `complement=0, L_?1=0, rtP1CA|rtD1CA=0`):**
     - `arXiv:1204.0833` (*Petersen 2012*, `10.1007/978-3-642-31623-4_21`, `len=43,730`) — **closed Gate 2 gap!**
     - `arXiv:1207.3880` (*Yakaryılmaz 2013*, `10.1007/978-3-642-38536-0_32`, `len=69,224`) — **closed Gate 2 gap!**
     - `arXiv:1311.0849` (*Biasi–Yakaryılmaz 2013*, `len=51,518`)
     - `arXiv:1402.3449` (*Nakanishi 2014/2018*, `10.1007/978-3-662-46078-8_29`, `len=81,232`; `BFK01=1` only as ref/intro)
     - `arXiv:1703.04281` (*Nakanishi–Khadiev–Prusis–Vihrovs–Yakaryılmaz*, `IJFCS 2022`, `len=59,829`)
     - `arXiv:1810.12095` (*Quantum Queue Automata in Real-time*, `len=60,064`)
   - Combined with Gate 2's full PDF scan of `arXiv:1412.6761` (*Nakanishi–Yakaryılmaz–Gainutdinova, DMTCS 2019*) and our local `1102.3093` (*Yakaryılmaz, NCMA 2011*), **8/10** citers are verified in full text; `10.1142/s0129054118500132` is the journal version of `1402.3449` (`9/10`!).
   - Remaining `1/10`: `10.1007/978-3-319-22360-5_19` (*Nakanishi–Yakaryılmaz, CIAA 2015*, promise problems — empty OA abstract, orthogonal ResearchGate excerpt).
6. **Live GitHub Search (`gh search code`):**
   - `'"1105.0165" "context-free"'`, `'"1250013X"'` -> `0` hits.
7. **Web Search (`google_search`, 3 queries):**
   - `"Bonner" "Freivalds" "Kravtsev" "L_1" OR "rtP1CA" OR "one-counter"`
   - `"Nakanishi" "Yakaryilmaz" "Classical and Quantum Counter Automata" "L_1" OR "complement" OR "context-free"`
   - `"Say" "Yakaryilmaz" "1105.0165" OR "Quantum counter automata" "Open Problem 1" OR "L_2"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- Paywalled `Nakanishi–Yakaryılmaz (2015)` (`10.1007/978-3-319-22360-5_19`, promise problems; empty OA abstract) was not read in full; `OA cites:W1668520055` returned HTTP `429` (covered instead by `S2=10/10 == OA c=10`).
- Scope notes: negative one-sided error `1/4`, `rtP1CA` status of `L_2`, and the 3 Conclusion open problems of `1105.0165` remain unclaimed.
- Note `AUDIT.md` PASS (`0` blocking, `2` tiny editorial notes: `Theta = {0, ±}` note and trim `"wait —"` on l. 74).
