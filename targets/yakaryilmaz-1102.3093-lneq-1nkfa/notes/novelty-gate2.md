# Gate 2 Novelty Receipt — `yakaryilmaz-1102.3093-lneq-1nkfa`

- **Checked UTC:** `2026-12-12T02:22:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs of `L_{neq(t)} not in 1NkFA` for `t >= t(k)` found across all checked sources)
- **Exact Target:** Yakaryılmaz (`arXiv:1102.3093`, *NCMA 2011* pp. 209–224, *RAIRO-ITA* 46(4):615–641, Oct 2012, **`DOI:10.1051/ita/2012018`**, §3.3 Conjecture l. 985): for every `k >= 1` and `t >= (C(k,2)+1)k(2k+1)`, no `1NkFA` recognizes `L_{neq(t)}`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files), `isitsolved` & `gh`:**
   - Snapshots: `0` relevant hits (`1` unrelated `\lneq` compact quantum group).
   - `isitsolved`: `"1102.3093"`, `"1NkFA"`, `"Yakaryilmaz"`, `"L_neq"` -> `counts={}` on all four.
   - `gh search code`: `"1102.3093"`, `"1NkFA"` -> only chemistry/dataset/StarCraft noise and `theoremkb` link.
2. **Published Version & Citation Tracking (*RAIRO-ITA 2012* `DOI:10.1051/ita/2012018`, `OA W2152666452 c=20`, `CR c=10`, **`OC n=12/12` ALL resolved**):**
   - `2022` `10.1142/s012905412241009x` & `2017` `10.4204/eptcs.252.20` (`arXiv:1703.04281`, Nakanishi–Khadiev–Prūsis, *Exact Affine Counter Automata*).
   - `2019-12` `10.1142/s0129054119500291` (Salehi–Yakaryılmaz–Say, *Vector and Homing Vector Automata*).
   - `2019-01` `10.1007/s10773-018-3983-0` (Bhatia–Kumar, *Quantum ω-Automata*).
   - `2018`/`2015` `Nakanishi` (*Quantum Pushdown Automata with Garbage Tape*).
   - `2016`/`2014` `Bednárová–Geffert–Reinhardt` & `Reinhardt–Yakaryılmaz` (*Minimum Amount of Useful Space*).
   - `2015` `Nakanishi–Yakaryılmaz` (*Counter Automata on Promise Problems*).
   - `2014/2019` `10.23638/dmtcs-21-4-12` (`arXiv:1412.6761`, Nakanishi–Yakaryılmaz–Gainutdinova, **PDF directly scanned: `neq=0, 1NkFA=0, multihead=0, k-head=0, 1102.3093=0`**).
   - `2013` `Salehi–Yakaryılmaz–Say` (*Real-Time Vector Automata*).
   - Also scanned `OC=44` of classic multihead ancestor (*Chrobak 1986*, incl. `2020-12` `Ďuriš–Královič–Pardubská`, `2021` `Gezer–Say`, `2021` `Ibarra–McQuillan`) -> `0` `L_{neq(t)}` hits.
3. **Web Search (`google_search`, 3 queries):**
   - `"1102.3093" OR "RAIRO" "Yakaryilmaz" OR "Yakaryılmaz" "neq" OR "1NkFA"`, `"L_neq" OR "neq(t)" "multihead" OR "1NkFA" OR "k-head"`, `"Yakaryilmaz" "nondeterministic" "k-head" "finite automata" "hierarchy" OR "DMTCS"` -> `0` prior proofs.

## Uncovered Gaps

- Note exact journal DOI **`10.1051/ita/2012018`** for `TARGET.md`!
- `8` non-OC citers of `W2152666452` (`OA=20` vs `OC=12`) and `S2` (HTTP `429`) not fetched individually; full text of `10.1051/ita/2012018` (check `RAIRO` wording matches `1102.3093`) and `Bednárová–Geffert–Reinhardt (2016)` not read in full — flag for Gate 3.
- X/Twitter not directly browsed (web search only).
