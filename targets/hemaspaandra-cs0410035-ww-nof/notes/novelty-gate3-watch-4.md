# Gate 3 FINAL Novelty Audit (`watch-4`) — `hemaspaandra-cs0410035-ww-nof`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, preprint, or repository collision found)
- **Timestamp:** `2026-12-20T13:09Z`
- **Role separation:** `watch-4` ∉ `{watch-2 (Step-0 #1642), watch-1 (Gate 2 #1798), attack-1}`
- **Target:** Lane A. Hemaspaandra, Proshanto Mukherji & Till Tantau, *Overhead-Free Computation, DCFLs, and CFLs*, `arXiv:cs/0410035v1` (`2004-10-15`, sole version on live arXiv) / *Inf. Comput.* **203**(2):163–180 (2005), `doi:10.1016/j.ic.2005.05.005` (revising *URCS TR-2002-779* & *DLT 2003*; **22–24 yrs**), §1 p. 2 & §4 p. 17 — settled as **`{ww | w ∈ {0,1}*} ∈ DOF_poly ⊆ NOF`** (`O(n^3)` deterministic overhead-free 1-tape binary TM).

## 1. Independent Citation Graph, CrossRef & Local `.src` Verification (`#1245` / `#1653`)

- **CrossRef (`api.crossref.org/works/<DOI>`):**
  - `10.1016/j.ic.2005.05.005`: `200`, `upd=None`, `ref=4`, `abs=None`.
  - `10.1007/978-3-030-23247-4_4` (Pighizzini 2019 *DCFS*): `200`, `upd=None`, `ref=8`, `abs=''`.
  - `10.1016/j.tcs.2006.07.023` (Jurdziński–Otto 2006 *TCS*): `200`, `upd=None`, `ref=3`, `abs=''`.
  - `10.1007/s00224-024-10163-1` (2024 regular ops, 1-limited): `200`, `upd=None`, `ref=2`, JATS abstract read (regular languages only).
  - `10.1007/978-3-032-01475-7_11` (2025 unary 1-limited): `200`, `upd=None`, `ref=0`, `abs=''`.
  - `10.1145/3695887.3695893` (Doron/Volk *SIGACT* 2024): `200`, `upd=None`, `ref=0`, JATS abstract read (binary codes with distance close to half).
  - `10.4204/EPTCS.386.8` (Fazekas–Seki 2023): `200`, `upd=None`, `ref=0`.
  - `10.1145/2818936.2818947` (Pighizzini *SIGACT* 2015): `200`, `upd=None`, `ref=3`, JATS abstract read.
  - `10.46298/dmtcs.17609` (`2602.24279`, 2026): `200`, `upd=None`, `ref=0`, JATS abstract read (2DFA $\Omega(h^2)$ lower bound vs one-way liveness).
  - `10.25596/jalc-2009-107` (`0905.1271`): `404` on CrossRef (disclosed; `.src` scanned below).
- **OpenAlex single-work (`filter=cites:` daily `$0` cap `HTTP 429`):**
  - `W2015023413` (`10.1016/j.ic.2005.05.005`): `200`, `cit=5` (`2023:1, 2019:1, 2015:1`), `retr=False` — **flag for `watch/quota.txt`**.
  - `W2955221722` (Pighizzini 2019 *DCFS*): `200`, `cit=14` (`2026:1, 2025:2, 2024:1, 2023:3, 2022:2, 2021:2, 2020:2, 2014:1`), `retr=False` — **flag for `watch/quota.txt`**.
- **OpenCitations v2 & Semantic Scholar:**
  - `10.1016/j.ic.2005.05.005`: `OC 6/6`, **`S2 7/7 next=None`** (`Volk24b`, `EPTCS.386.8`, `Pighizzini19`, `Pighizzini15` *SIGACT* + `1507.08582`, `0905.1271`, `JurdzinskiO06`).
  - `S2 1507.08582` / cites / 2 `S2` searches returned `HTTP 429` (disclosed; `1507.08582.src` inspected directly below).
- **Direct cached `.src` synonym-shift grep** (`overhead`, `hemaspaandra`, `tantau`, `mukherji`, `NOF`, `DOF`, `copy language`, `ww`, `two-stack`, `cannibal`, `no extra symbol`, `auxiliary symbol`, `same alphabet`):
  - `0905.1271.src` (`2` hits): bibliography entry only (`L1226–1227`).
  - `1507.08582.src` (`5` hits): `arxivLimited.tex:1211–1217` summarizes HMT05's definition and $\mathrm{CFL}\subseteq\mathrm{NOF}_{\mathrm{poly}}$ only.
  - `2309.02753.src` (`15` hits): `Fr1TASS_AFL` cites HMT05, studies freezing 1-tag systems without auxiliary symbols (palindromes) and marked copy language $\{\#w\#w\}$ (`secexamples.tex:13–18`); no `NOF`/`DOF`/`{ww}` claim.
  - `2307.16700.src`, `2309.02763.src`, `2504.08464.src`, `2507.11209.src`, `2602.24279.src`: `0` hits each.

## 2. Independent `#1194` GitHub, Live `arXiv`, Aggregators & Web Synonym-Shift

- **GitHub API (`#1194`, `14/14` `200 OK` across two paced batches):**
  - `search/repositories`: `"overhead-free" Turing` (`0`), `"Hemaspaandra" "Tantau"` (`0`), `"no space overhead" turing` (`0`), `"in-place" "turing machine" copy` (`0`).
  - `search/issues`: `"cs/0410035"` (`16` dep/app noise), `"overhead-free" "Turing"` (`78` GPU/ort/`cslib` noise; top-6 inspected), `"NOF" "DOF" "Turing"` (`0`), `"limited automata" "ww"` (`0`), `repo:the-omega-institute/trureturing "overhead-free"` (`3` unrelated), `repo:facebookresearch/atlas-lean "overhead-free"` (`2` unrelated: `#32795`, `#12440`), `"tape alphabet" "input alphabet" "ww"` (`1` unrelated: `lmmx/mibz2#145`), `"without auxiliary symbols" "turing"` (`0`), `"in-place" "turing machine" "ww"` (`7` course/roadmap noise incl. `atlas-lean#11245`), `"no extra symbols" "turing" "ww"` (`0`).
- **Live `tools/arxiv_fetch.py --no-cache`:**
  - `abs cs/0410035`: `v1` (`2004-10-15`) sole version.
  - `abs 2608.24259` (turn/reversal complexity in PDAs) & `abs 2602.24279` (2DFA $\Omega(h^2)$ lower bound vs one-way liveness): unrelated.
  - `query Q2`: `0`; `all:"no space overhead"`: `177` (top-5 newest Dec/Nov/Oct 2026 quantum/RAID/data-analysis noise); `all:"tape alphabet" AND all:"input alphabet"`: `0`; `all:"copy language" AND all:"one-tape"`: `0`; `all:"linear-bounded" AND all:"ww"`: `0`.
- **Aggregators & local indexes:**
  - `HAL API`: `hal-02387288` (`2019`, Pighizzini, abstract read); `HAL ww overhead` (`0`).
  - `Figshare`: `cs/0410035` (`0`), `overhead-free Turing machine` (`1` quantum), `Hemaspaandra Mukherji Tantau` (`0`), `NOF DOF ww copy language` (`0`).
  - `HexagonMath`: `4/4` `total=0`.
  - `Zenodo` (quoted explicit-`AND`, `Accept: application/json`): `5/5` `total=0` (`"0410035"`, `"Hemaspaandra" AND "Tantau"`, `"overhead-free" AND "Turing"`, `"limited automata" AND "copy language"`, `"1507.08582"`).
  - Local: `tools/novelty_grep.py` (`1` unrelated Tantau `TR01-092` hit in `claims.md`), `tools/isitsolved_watch.py` (`0` relevant), `eccc-2026-index.md` (`0`), `lluiseriksson-2026-12-19` & `openai_math*` (`0`).
- **Web search (`search_web`, `11/11` queries, no `chrome-devtools`):**
  - Covered `overhead-free Turing machine ww`, `Hemaspaandra Mukherji Tantau NOF DOF`, `hal-02387288 Pighizzini`, `single-tape binary alphabet without extra symbols ww`, `"No Space Overhead Machines" Pighizzini`, `"in-place" "Turing machine" "binary alphabet" "ww"`, `"without auxiliary symbols" "Turing machine" "ww"`, `"Accepting-Path Counting at the One-Tape" "n log n"` (`#P_1`-completeness / rational generating function at $n\log n$, unrelated), `bme.hu` & `nus.edu.sg` hits (both citing `{ww} ∈ NOF` as open), `"linear-bounded automaton" "binary alphabet" "no extra" "ww"`, and `"ww" "overhead-free" "solved"/"proved"/"algorithm"` (still cited as unsolved). Zero prior algorithms or disproofs found.

## 3. Disclosed Residuals

- **`HAL hal-02387288` (`https://inria.hal.science/hal-02387288/document`):** returned `12,541 B` HTML landing/challenge page instead of PDF; **not bypassed** (temp file deleted). Covered via `1507.08582.src` + `HAL` abstract + `search_web` (`"No Space Overhead Machines" Pighizzini`).
- **`OA filter=cites:` daily `$0` cap `HTTP 429`** (**flag `W2015023413` [`cit=5`] and `W2955221722` [`cit=14`, `2026:1`] in `watch/quota.txt`**).
- **`S2 ARXIV:1507.08582` & `S2` search `HTTP 429`** (direct `DOI:10.1016/j.ic.2005.05.005` `7/7` OK; `1507.08582.src` scanned directly).
- **`DBLP` JSON API** returned non-JSON body on all 6 queries; **`CR 10.25596/jalc-2009-107`** returned `404` (`0905.1271.src` scanned directly).
- **Generic GH search tails** (`"overhead-free" "Turing"` `78`, `"cs/0410035"` `16`, `"in-place" "turing machine" "ww"` `7` — top items inspected, unrelated) and **paywalled VoRs** (`10.1016/j.ic.2005.05.005`, `10.1007/978-3-030-23247-4_4`, `10.1016/j.tcs.2006.07.023`, `10.1007/978-3-032-01475-7_11`).
