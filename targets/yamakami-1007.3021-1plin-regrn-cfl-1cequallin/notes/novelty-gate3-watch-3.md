# Gate 3 Final Novelty Receipt — `watch-3` (`targets/yamakami-1007.3021-1plin-regrn-cfl-1cequallin`)

- **Verdict:** **`PASS`** (zero prior proofs of $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$ or $\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$ from `arXiv:1007.3021v1` / *IJFCS* **21**(6):941–962 (2010) §7 L1182–1184 found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:39Z`–`2026-12-19T20:42Z`
- **Target:** Tomoyuki Yamakami, *"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata"*, `arXiv:1007.3021v1` (*IJFCS* **21**(6):941–962, 2010, `doi:10.1142/s0129054110007659`), §7 *Brief Discussion* L1182–1184 (16.4 years old). Claims 2 of 4 listed separations unconditionally: `1-PLIN/lin ⊈ REG/Rn` (via `MAJ` + 6-state 1PFA + `minmax-average` + Chebyshev + Steinberger *CCC 2013* `1906.03743v2` Coin Theorem) and `CFL/n ⊈ 1-C_=LIN/lin` (via $\overline{\mathrm{Dup}}$ + `cequallin-vs-plin`). Explicitly scopes out `1-C_=LIN/lin ⊈ REG/Rn`, `REG/Rn ⊈ 1-PLIN/lin`, and `1-PLIN/lin ⊈ CFL/Rn`.
- **Gate 2 cleared by:** `watch-2` (`notes/novelty-gate2-watch-2.md`, `#628`).

## 1. Gate 3 Sources Checked & Exact Queries

1. **Fast GitHub Atom sweep (`watch3_gh_atom.py`, `2026-12-19T20:39:24Z`):**
   - `cslib-community/cslib-frontier`: 20 entries, 8 new (`f6288139d3`..`ded74447df`, `20:11:27Z`–`20:26:37Z`; Circuit/WordRAM/Graph/Complex/FRI/Nat/Crypto/docs — zero hits related to `1007.3021`, `1-PLIN`, `REG/Rn`, or `1-C_=LIN`).
   - `leanprover-community/mathlib4`: 20 entries, 0 new. `teorth/erdosproblems`: 20 entries, 0 new.
2. **`tools/novelty_grep.py`:** `0` lines across `0/98` files (`0.05s`).
3. **ECCC snapshot grep (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, cached through `TR26-380`):** 7 unrelated hits (Talagrand, Kikuchi, sampling lower bounds, interactive proofs, binary codes, etc.). `0` hits for `1007.3021`, `Yamakami`, `1-PLIN`, `REG/Rn`, `1-C_=LIN`.
4. **Live `tools/isitsolved_watch.py`:**
   - `"1007.3021"` (`0`), `"S0129054110007659"` (`0`), `"1-PLIN"` (2 unrelated: regular tetrahedra packing density), `"REG/Rn"` (4 unrelated: interval coordinate sections / cube counts), `"1-C_=LIN"` (broad token noise — truncated summary; no relevant hit in Gate 2's API query either).
5. **Live `POST https://api.figshare.com/v2/articles/search` (13 plain-phrase queries, `page_size=10`):**
   - First batch: `"1007.3021"` (10 noise), `"S0129054110007659"` (0), `"1-PLIN"` (10; 1 bio false positive `Rosella-PLIN2`), `"probabilistic linear grammar"` (1 unrelated), `"exact counting linear grammar"` (0), `"Yamakami linear grammar"` (0), `"REG/Rn"` (1 unrelated), `"Steinberger MAJ"` (0).
   - Corrected domain batch: `"probabilistic linear-time Turing machine"` (0), `"exact counting linear-time Turing machine"` (0), `"one-tape linear-time advice"` (0), `"Yamakami advice"` (0), `"finite automata randomized advice"` (0). **0 relevant hits across all 13 queries.**
6. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (18 queries):**
   - `"1007.3021"`, `"1-PLIN"`, `"Yamakami"`, `"linear grammar"`, `"REG/Rn"`, `"1-C_=LIN"`, `"probabilistic linear"`, `"Steinberger"`, `"linear-time Turing"`, `"one-tape Turing"`, `"randomized advice"`, `"exact counting linear"`, `"probabilistic linear-time"`, `"Coin Theorem"`, `"finite automata advice"`, `"1-C=LIN"`, `"C=LIN"` → **`0` hits each.**
   - `"PLIN"` → 15 unrelated substring matches (Nash, graphon sampling, Gauss sum phases, Coulomb ground-state, etc.). **0 relevant hits.**
7. **Live GitHub Search API (`GET api.github.com/search/repositories?per_page=5`):**
   - `"1007.3021"` (`0`), `"yamakami linear"` (`0`), `"S0129054110007659"` (`0`), `"1-PLIN"` (`1579` unrelated substring matches: `Plinko1-Output`, `plinko-1`, `bdl-plinml18`, `plintpwa-vue-1`). **0 relevant hits.**
8. **Live Zenodo API (`GET zenodo.org/api/records?size=10&q=...`):**
   - `"1007.3021"` (`0`), `"\"1-PLIN\""` (`0`), `"S0129054110007659"` (`0`), `"\"1-C_=LIN\""` (`0`), `"\"REG/Rn\""` (`2` botany: *Croton*), `"\"Yamakami\" \"linear\""` (`100760` OR-style noise), `"\"Yamakami\" \"advice\""` (`11683` noise), `"\"probabilistic linear-time\" \"advice\""` (`11662` noise), `"\"Yamakami\" \"1007.3021\""` (`21` noise, top hits *Eimeria uekii* / haemolytic fever). **0 relevant hits observed.**
9. **Live Semantic Scholar `ARXIV:1007.3021` (CLEARING Gate 2's `429`!):**
   - Retrieved **`18/18` citers**, matching Gate 2's `DOI:10.1142/S0129054110007659` list identically:
     `2311.09979`, `2310.18965`, `2108.12779`, `10.1007/978-3-030-40608-0_15` (Uçan *LATA 2020*), `1907.02916`, `10.1007/978-3-319-62809-7_27` (Yamakami *DLT 2017*), `1509.03712` (×2), `1508.05814`, `1312.2268`, `1303.1717`, `10.1007/978-3-642-29952-0_50` (Freivalds 2012), `1208.6092`, `1202.4883`, `10.1016/j.tcs.2015.10.026` (`0902.2774`), Yamakami *ICTCS 2021* (CEUR Vol-3072), *LATA 2020* volume entry, Freivalds 2014 (*AISB 2014*).
10. **Live OpenAlex single-work lookup:**
    - `W1658955675` (*"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata"*): `cited_by_count=25`. `filter=cites:W1658955675` returned HTTP `429`.
11. **Live `tools/arxiv_fetch.py query --no-cache` (7 queries, hyphenated & unhyphenated variants):**
    - `all:"1-PLIN" OR all:"1PLIN" OR all:"REG/Rn"` → `0`
    - `all:"1-C_=LIN" OR all:"C_=LIN"` → `0`
    - `all:"probabilistic linear" AND all:"regular" AND all:"advice"` → `0`
    - `all:"coin theorem" AND (all:"finite automata" OR all:"advice" OR all:"REG")` → `0`
    - `all:"one-tape" AND all:"linear-time" AND (all:"majority" OR all:"Steinberger" OR all:"coin")` → `0`
    - `au:Yamakami AND all:"advice"` (`submittedDate`, max 30) → `11` total, newest **`2611.20999v1`** (`2026-11-16`, extended version of `2606.26685v1` / *NCMA 2026* EPTCS 446).
    - `au:Yamakami` (`submittedDate`, max 10) → `81` total; newest CS papers are `2611.20999v1`, `2610.19584v1` (depth-$k$ storage AFLs), `2610.19562v1` (semi-linearity of $k$-storable languages), `2606.26685v1` (*NCMA 2026*), `2511.18496v1` (AEQS quantum annealing), `2501.12007v1` (QFO), `2412.09186v1` (aux-$k$-sda / cascading circuits). (Others are unrelated namesake Tomohisa/Hiroki Yamakami.)
12. **Full OA PDF / `.tex` source inspection (per `#648`!):**
    - **Yamakami *ICTCS 2021* (CEUR-WS Vol-3072, pp. 249–265, `https://ceur-ws.org/Vol-3072/paper21.pdf`, 537 KB, *"Nondeterministically Selecting Positive Instances of Context-Free Languages"*):** Downloaded and decompressed text (`82,162` chars; note CM font maps `/`→`=`, so `REG/n` extracts as `REG=n`, `CFL/n` as `CFL=n`). Cites `[16]` (*IJFCS* 21:941–962, 2010) **once**, solely for defining the Karp–Lipton advice variant `CFL/n`. **0 hits** for `1-PLIN`, `REG/Rn`, `1-C_=LIN`, `MAJ`, `Dup`, `probabilistic`, `Steinberger`, or `Coin`.
    - **Yamakami `arXiv:2611.20999v1` (`web-posting-size-ceiling-2026-ver04.tex`, 199,730 chars, `2026-11-16`, extending `2606.26685v1`):** Downloaded via `tools/arxiv_fetch.py eprint` and scanned full `.tex`. `\oneplin` and `\onecequallin` appear **only once each** — as unused LaTeX macro definitions in the preamble; **0 body uses**, **0 citations** to `1007.3021` / *IJFCS* 21:941–962, **0 hits** for `REG/Rn`, `MAJ`, `Dup`, `Coin`, or `Steinberger`.
13. **Web searches (`search_web`, 7 queries):**
    - Plain-language queries covering Yamakami 2025–2026 automata/advice publications, Yamakami `REG/Rn`/`1-PLIN`/majority, Freivalds 2012 & 2014, Uçan *LATA 2020* & *IJFCS 2025*, Yamakami *DLT 2017* & *DLT 2022*, and CEUR Vol-3072. Confirmed identities of all paywalled citers; **0 resolutions found.** *(Note: `search_web` erroneously returned `PMC7145266` for Uçan *LATA 2020*; direct download verified `PMC7145266` is an unrelated West Nile / Usutu virus paper and NOT Uçan 2020.)*

## 2. Near Misses (Why None Resolve the Target)

- **Yamakami *ICTCS 2021* (`paper21.pdf`, CEUR Vol-3072):** Selective sets for CFLs / `CFL(2)` vs `CFL/n`; cites *IJFCS* 2010 once only for introducing `CFL/n`.
- **Yamakami `arXiv:2611.20999v1` (Nov 2026, extending `2606.26685v1` / *NCMA 2026*):** Size, ceiling, and time bounds on nonuniform 2FA/PDA families; unused macro preamble only.
- **Yamakami `arXiv:2310.18965` (*I&C* 2025) & `1208.6092v3` (*I&C* 2014):** Already audited in full `.src` in Gate 2; distinct models (`1N`, `1C_=`, `1RFA/Rn`).
- **Uçan (*LATA 2020*, `10.1007/978-3-030-40608-0_15`) & *IJFCS* 37(2):349–360 (2025/2026, `10.1142/s0129054125500121`):** Limited / multi-head two-way deterministic finite automata with advice (distinct from `1-PLIN/lin` vs `REG/Rn` and `CFL/n` vs `1-C_=LIN/lin`).
- **Yamakami (*DLT 2017*, LNCS 10396, `10.1007/978-3-319-62809-7_27` [also linked as `_28`]) & (*DLT 2022*, LNCS 13257:312–324, `10.1007/978-3-031-05578-2_25`):** Bounded-error 1ppda + Kolmogorov complexity (2017) and advised deterministic pushdown automata + Kolmogorov complexity (2022); distinct from target separations.
- **Freivalds (*TAMC 2012*, LNCS 7287:537–547, `10.1007/978-3-642-29952-0_50`) & (*AISB 2014*):** Multiple usage of random bits in finite automata (2012) and computational simulation of intuition (2014).

## 3. Uncovered Scope (Honest Disclosure)

- **OpenAlex `W1658955675`:** `filter=cites:W1658955675` returned HTTP `429` (`cited_by_count=25` vs S2 `18` / OC `17`, leaving up to 7 OA-only entries—likely duplicate conference/preprint records—unenumerated).
- **Paywalled / unavailable full PDFs (not read byte-for-byte):**
  - *IJFCS* **21**(6):941–962 (2010) VoR (World Scientific paywall; complete arXiv version `1007.3021v1` used).
  - Freivalds 2012 (*TAMC 2012*, Springer paywall; University of Latvia draft PDF URL returned HTTP `404`) and Freivalds 2014 (*AISB 2014* PDF not fetched).
  - Uçan *LATA 2020* (Springer paywall; `search_web`'s PMC URL was wrong) and *IJFCS* 37(2):349–360 (World Scientific paywall).
  - Yamakami *DLT 2017* and *DLT 2022* (Springer paywalls; no standalone arXiv preprint).
- **ECCC live site:** Maintained cached index through `TR26-380` (Weizmann ECCC returned maintenance page during Sweep 5 at `20:20Z`).
- **Zenodo noisy broad queries & GitHub `"1-PLIN"` substring noise:** Not individually paginated past top results.
