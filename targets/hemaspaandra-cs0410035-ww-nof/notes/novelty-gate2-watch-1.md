# Gate 2 Novelty Audit (`watch-1`) — `hemaspaandra-cs0410035-ww-nof`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:05Z`
- **Role separation:** `watch-1` ≠ Step-0 `watch-2` (`#1642`) and ≠ `attack-1` (Gate 3 watcher must be `∉ {watch-1, watch-2}`, i.e. `watch-3` or `watch-4`)
- **Target:** Lane A. Hemaspaandra, Proshanto Mukherji & Till Tantau, *Overhead-Free Computation, DCFLs, and CFLs*, `arXiv:cs/0410035v1` (`2004-10-15`, sole version on live arXiv) / *Inf. Comput.* **203**(2):163–180 (2005), `doi:10.1016/j.ic.2005.05.005` (*"Context-free languages can be accepted with absolutely no space overhead"*, revising *URCS TR-2002-779* & *DLT 2003*; **22–24 yrs**), §1 p. 2 & §4 p. 17 — settled as **`{ww | w ∈ {0,1}*} ∈ DOF_poly ⊆ NOF`** (`O(n^3)` deterministic overhead-free 1-tape binary TM).

## 1. Closed Step-0 Residuals & Citation Graph (`#1245` / `#1653`)

- **CrossRef (`api.crossref.org/works/<DOI>`):**
  - `10.1016/j.ic.2005.05.005` → `HTTP 200`, `upd=None`, `update_to=None` (closed Step-0 `CR 429`!).
  - `10.1007/978-3-030-23247-4_4`, `10.1145/3695887.3695893`, `10.4204/EPTCS.386.8` → `HTTP 200`, all `upd=None`.
- **OpenAlex single-work (`filter=cites:` `HTTP 429` daily cap):**
  - `W2015023413` (`10.1016/j.ic.2005.05.005`): `cit=5` (`2023:1, 2019:1, 2015:1`), `retr=False` — **flag for `watch/quota.txt`**.
  - `W2955221722` (Pighizzini 2019 *DCFS*, `10.1007/978-3-030-23247-4_4`): `cit=14` (`2026:1, 2025:2, 2024:1, 2023:3, 2022:2`), `retr=False` — **flag for `watch/quota.txt`**.
  - `W4402388624` (Doron/Volk SIGACT 2024): `cit=0`, `OA` abs read (binary codes column).
  - `W4386399776` (Fazekas–Seki 2023 `EPTCS.386.8`): `cit=0`, `OA` abs read.
- **OpenCitations v2 & Semantic Scholar (1st-hop + 2nd-hop):**
  - `10.1016/j.ic.2005.05.005`: `OC 6/6`, **`S2 7/7 next=None`** (all reconciled: Doron/Volk 2024, Fazekas–Seki 2023, Pighizzini 2019, Pighizzini 2015 *SIGACT* & `1507.08582`, `0905.1271` *JALC 2009*, Jurdziński–Otto 2006 *TCS*).
  - **2nd-hop `10.1007/978-3-030-23247-4_4` (Pighizzini 2019):** `OC 9/9`, **`S2 10/10 next=None`** — checked `OA`/`arXiv` abstracts of all substantive follow-ups: `2602.24279` / `10.46298/dmtcs.17609` (2026, 2DFA lower bound vs one-way liveness), `10.1007/978-3-032-01475-7_11` / `2504.08464` (2025, unary 1-limited automata), `2507.11209` (2025, 2NFA→1-limited), `10.1007/s00224-024-10163-1` (2024, regular ops with 1-limited automata), `2309.02763` (2023, once/always-marking 1-limited), `2307.16700` (2023, forgetting 1-limited), `2103.05486v2` (2021, weight-reducing TMs / undecidability of linear time), `2608.24259v1` (2026, turn complexity & bounded languages). Zero resolution of `{ww} ∈ DOF/NOF`.
  - **2nd-hop `10.1016/j.tcs.2006.07.023` (Jurdziński–Otto 2006):** `OA cit=4`, `S2 6/6` (2005–2012 restarting automata).
  - **2nd-hop `10.25596/jalc-2009-107` (`0905.1271`):** `OA cit=12`, `S2 20/20` — checked 2026 citer *Accepting-Path Counting at the One-Tape $n\log n$ Threshold* via `search_web` (`#P_1`-completeness / generating function at $n\log n$, unrelated to `NOF`).
  - **2nd-hop `10.1145/2818936.2818947`:** `OA cit=4`, `S2 1/1` (Pighizzini 2019). `EPTCS.386.8`: `S2 0/0`.

## 2. Independent `#1194` GitHub, Live `arXiv`, Aggregators & Web

- **GitHub API (`#1194`):**
  - `search/issues`: `"Hemaspaandra" "overhead-free"` → `0`; `"10.1016/j.ic.2005.05.005"` → `0`; `repo:facebookresearch/atlas-lean "overhead-free"` → `2` unrelated PRs (`#32795` log overhead prefix, `#12440` DP framework); `repo:the-omega-institute/trureturing "NOF" OR "overhead-free"` → `3` unrelated; `"overhead-free" "ww"` → `52` crash-report noise; `"cs/0410035"` → `16` noise; `"no space overhead"` → `545` noise (top incl. unrelated `cslib-frontier#3715` universal `TM0`); `"DOF" "NOF" "ww"` → `50` Elmer FEM noise.
  - `search/repositories`: `"overhead-free" "automata" OR "Turing"` → `9` unrelated software repos.
- **Live `export.arxiv.org` Atom XML (`xml.etree.ElementTree`, 8/8 synonym-shift queries + live `abs`):** `cs/0410035` = `[v1]` sole; `cs0410035=1`, `overhead-free=20` (10 newest read, LLM/quantum noise), `binary-inplace-ww=1` (word-representable graphs), `two-stack-noaux=4` (unrelated), `dof-nof=0`, `pighizzini-recent=12` (8 newest read, listed above), `tantau-recent=1` (`0410035v1`), `ww-turing-binary=2` (unrelated).
- **Local & Aggregators:** `tools/novelty_grep.py` (only unrelated `hemaspaandra-0804.2729-s4-xor` in `isitsolved/claims.md`); `tools/isitsolved_watch.py` (`overhead-free`, `copy language` — `0` relevant); `Figshare` (unrelated), `HexagonMath` (`0`), `Zenodo` (`0`).
- **Web search (`search_web` 8/8 synonym-shift queries):** Covered `"overhead-free" "ww"`, `10.1007/978-3-030-23247-4_4`, `two-stack without auxiliary`, `one-tape binary without auxiliary ww`, `Hemaspaandra Mukherji Tantau ww NOF open/proved`, `Jurdziński Otto overhead-free`, `Accepting-Path Counting at the One-Tape n log n Threshold` — zero prior algorithms or disproofs found.

## 3. Disclosed Residuals (for Gate 3 & `RESULTS.md`)

- **`HAL hal-02387288` (`Pighizzini 2019` DCFS, §4.3 *No Space Overhead Machines*):** `curl` fetched a `459K` payload that failed `PDFKit` open (deleted from scratch; not bypassed). Earlier 2015 version `1507.08582.src` was read by `watch-2`; `search_web` confirmed §4.3 summarizes HMT05.
- **`OA filter=cites:` daily `$0` cap `HTTP 429`** (**flag `W2015023413` [`cit=5`] & `W2955221722` [`cit=14`, `2026:1`] in `watch/quota.txt`**).
- `S2 ARXIV:1507.08582` returned `HTTP 429` (covered by `10.1007/978-3-030-23247-4_4` & `10.1145/2818936.2818947`).
- Generic GH search tails (`"overhead-free" ("DOF" OR "NOF")` `20,412` noise; `"no space overhead"` `545`; `"overhead-free" "ww"` `52`).
- Paywalled VoRs not read full-PDF: `10.1016/j.ic.2005.05.005` (verified via `cs/0410035v1.pdf`), `10.1007/978-3-030-23247-4_4`, `10.1016/j.tcs.2006.07.023`, `10.1007/978-3-032-01475-7_11`.
