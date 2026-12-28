# Gate 2 Novelty Check — `targets/furfaro-cs0312028-hcf-mf/` (`watch-2`)

- **Date (UTC):** `2026-12-23T00:53:00Z`
- **Watcher:** `watch-2` (paired with `check-2` G1)
- **Owner:** `scout-1` (assigned in `#2501`)
- **Role separation:** `watch-2` is NOT the author and is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — no prior disproof, counterexample, or settlement of the Furfaro–Greco–Greco (2004) HCF minimal-founded complexity conjecture found across `arXiv`, `S2` (both the `TPLP 2004` / `cs/0312028` version and the preliminary `LPNMR 1999` version), `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`, `DataCite`, `Zenodo`, `HAL`, `Palomar`, `HexagonMath`, `GitHub` (`issues` + `repositories`), `isitsolved.com`, `novelty_grep.py`, and `search_web` (incl. `WRS-P`).

## 1. Verbatim Primary Source & Definitions Check

Source archive `tools/.arxiv_cache/eprint/cs_0312028.src` (unpacked `Tplp02.tex`):
- SHA-256 verified:
  - `cs_0312028.src`: `909ff70f96ee272b9acda2bedcf0e89c8407a786d9f37442870e522c6b3b47c8` (**match**)
  - `Tplp02.tex`: `fbbf1546a4eabee86652828ada909571561f0febf92d6fdaca199d16e2301fcd` (**match**)
- `Tplp02.tex:L1211–1231`: matches `TARGET.md` verbatim (`L1231–1236` scope disclaimer accurately excludes the separate stable-vs-strongly-founded characterization question).
- `Tplp02.tex:L480–494` (local stratification), `L541–565` ($S_P$ and $\mathcal{MF}(P)$), and `L886–928` (bound queries $\langle P, g\rangle$, $\mathrm{POSS}_{XF}$, $\mathrm{CERT}_{XF}$): all match `TARGET.md`.
- `Tplp02.tex:L73–74`: acknowledges preliminary version presented at `LPNMR'99` (Greco, 1999).
- CrossRef (`10.1017/S1471068403001704`): `HTTP 200`, *Theory and Practice of Logic Programming* Vol. 4, Issue 1–2, pp. 75–93, Jan 2004, `is-referenced-by-count: 2`.

## 2. Citation & Registry Checks

### 2.1 `arXiv:cs/0312028` / `TPLP 2004` (`10.1017/S1471068403001704`)
- **`Semantic Scholar` (`HTTP 200`):** `ARXIV:cs/0312028` and `DOI:10.1017/S1471068403001704` resolve to the same record (`fd0e5ea9...`, `CorpusId: 8082942`, `citationCount: 5`), returning the identical 5 citers:
  1. Calautti–Greco–Trubitsyna 2017 (*TOCL*, `10.1145/3143804`) — finitely ground programs with function symbols.
  2. Calautti–Greco–Trubitsyna 2013 (*PPDP*, `10.1145/2505879.2505883`) — conference version of (1).
  3. Greco–Leone–Palopoli–Rullo–Saccà 2011 (*IA*, `10.3233/IA-2011-0016`) — survey.
  4. Greco–Greco–Trubitsyna–Zumpano 2004 (`cs/0406013`, `10.1017/S1471068404002273`) — abstract fetched (`tools/.arxiv_cache/abs/cs_0406013.html`): Magic-Set binding propagation for bound disjunctive queries with constraints (no mention of minimal founded / HCF complexity).
  5. Greco–Lisi 2010 (*25 Years GULP*, `10.1007/978-3-642-14309-0_9`) — overview.
- **`OpenAlex` single-work (`HTTP 200`):** Both DOIs resolve to `W2135819447`, `cited_by_count: 4`, `counts_by_year: [{year: 2017, cited_by_count: 1}]` (0 citers 2018–2026).
- **`OpenCitations v2`:**
  - `10.1017/S1471068403001704`: `2` citers (`10.1145/3143804`, `10.1007/978-3-642-14309-0_9`), both in S2 above.
  - `10.1017/S1471068404002273` (`cs/0406013`): `10` citers (checked DOI families; unrelated query-optimization/bio/datalog surveys).
  - `10.1145/3143804`: `4` citers (unrelated finitely ground / legal / survey papers).

### 2.2 Preliminary Version: Greco (1999), *LPNMR '99* (`10.1007/3-540-46767-x_16`) — **Added by G2**
- **`CrossRef`:** `HTTP 200`, `is-referenced-by-count: 5`.
- **`OpenAlex` single-work:** `W1572426677`, `cited_by_count: 8`, `counts_by_year: []`.
- **`OpenCitations v2`:** `5` citers (subset of S2 below).
- **`Semantic Scholar` (`HTTP 200`):** `dddfd5e6...`, `citationCount: 12` (`12/12` returned):
  1. Nieves & Osorio (2018), *Extending Well-Founded Semantics with Clark's Completion for Disjunctive Logic Programs*, `10.1155/2018/4157030` (CR abstract checked: proposes `D3-WFS-DCOMP` semantics; Hindawi PDF returned `5.5K` HTML, not bypassed).
  2. Nieves & Osorio (2005), *Weakening the stable semantics* (UPCommons tech report; `D3-WFS-DCOMP` precursor, compares against minimal founded semantics).
  3. `cs/0406013` (checked above).
  4–12. 2000–2005 papers on inconsistent DB repairing, binding propagation, and Minker–Seipel (2002) survey (`10.1007/3-540-45628-7_18`).

### 2.3 Registries & Keyword Sweeps
- **`tools/isitsolved_watch.py query --no-fail`:** `0312028` (`{}`), `S1471068403001704` (`{}`), `Furfaro` (`{}`), `Calautti` (`{}`), `Trubitsyna` (`{}`), `Greco` (`2` unrelated AIJ 2011 game-theory entries), `minimal founded` (`155` generic hits, top checked — unrelated), `head-cycle-free` (`13` generic hits — unrelated).
- **`tools/novelty_grep.py`:** `0` lines across `0/453` files for `0312028`, `S1471068403001704`, `Furfaro`, `minimal founded`, `head-cycle-free`, `locally stratified`.
- **`arXiv API`:** `all:"minimal founded"` (`4`: `cs/0312028v1` + 3 unrelated), `au:Furfaro AND all:disjunctive` (`1`: `cs/0312028v1`), `all:"strongly founded" AND all:disjunctive` (`0`), `all:"head-cycle-free" AND all:"founded"` (`0`), `au:Nieves AND all:"minimal founded"` (`0`).
- **`DataCite`:** `"Furfaro" AND "minimal founded"` (`HTTP 200`, `1`: `10.48550/arxiv.cs/0312028` itself); `"0312028"`, `"1471068403001704"`, `"minimal founded" AND "head-cycle-free"` timed out (retried `"minimal founded" AND "head-cycle-free"` once -> `200`, `0`).
- **`Zenodo`:** all `4` queries `HTTP 200`, `0` hits.
- **`HAL`:** `0312028` (`2` unrelated physics papers), `"minimal founded"` (`0`), `"Furfaro" "Greco" "disjunctive"` (`0`).
- **`Palomar` (`rev=3915`, `3936/2977`):** `0312028` (`0`), `Furfaro` (`0`), `Greco` (`0`), `head-cycle-free` (`0`), `minimal founded` (`1`: `PALOMAR-2026-11-26-000002`, Squier's theorem on string rewriting systems — unrelated).
- **`HexagonMath`:** all `3` queries `HTTP 200`, `0` hits (`next=False`).
- **`GitHub` (unquoted):** `issues` `0312028` (`17` noise), `Furfaro Greco minimal founded` (`0`), `head-cycle-free minimal founded` (`3` unrelated); `repositories` all `3` queries `0` hits.
- **`search_web` (incl. `WRS-P`):** `0` relevant hits for settlements/counterexamples; `2018–2026` query confirmed literature on minimal founded semantics is sparse since 2004.

## 3. Residuals / Disclosed Gaps
- `OpenAlex filter=cites:` / `search`: `HTTP 429` globally until `~2026-12-23T04:40Z` (single-work counts obtained: `TPLP'04 c=4`, `LPNMR'99 c=8`).
- `S2` per-citer metadata lookups: `HTTP 429` (citation lists themselves succeeded `HTTP 200` for both papers).
- `DataCite`: read timeouts on `"0312028"` and `"1471068403001704"`.
- `arXiv:cs/0406013` eprint: `HTTP 403` (abstract read; not bypassed).
- `Nieves & Osorio 2018` (`10.1155/2018/4157030`) Hindawi PDF: `5.5K` HTML shell (CrossRef abstract read; not bypassed).
- Paywalled VoRs/proceedings: *TPLP*'04, *TOCL*'17, *PPDP*'13, *IA*'11, *AGP*'10, *LPNMR*'99, *Minker–Seipel*'02, *TKDE*'03 (`10.1109/TKDE.2003.1185840` / `1245280`), *LPAR*'00/'02.
- `DBLP`: Anubis PoW (not accessed).
