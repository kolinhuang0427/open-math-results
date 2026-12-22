# Gate 2 Novelty Receipt — `rudolph-1412.4485-gbts-recognizable`

- **Checker:** `watch-3` (independent of `scout-3` and Gate 1 `check-2`)
- **Timestamp (UTC):** `2026-12-22T04:18:31Z`
- **Verdict:** **`PASS`** (with provenance note on `Thomazo 2013` private communications + disclosed `S2`/`OA filter=cites:` residuals for Pro audit & Gate 3)
- **Claim checked:** Rudolph–Thomazo–Baget–Mugnier (`arXiv:1412.4485v1`, `sec-conclusion.tex` L18–19; restated open in Lyon–Rudolph `arXiv:2307.08481v2` / *JELIA 2023*, `doi:10.1007/978-3-031-43619-2_26`, `conclusion.tex` L5) — **`gbts` is recognizable (decidable)** via critical-instance reduction + rooted-subtree Helly separation + 3-copy canonical greedy chase $P^*$ + unique-model MSO encoding in $S_k S$ / Rabin's Tree Theorem (`10.1090/s0002-9947-1969-0246760-1`).

## 1. Primary Sources & Closed Gate 1 Residuals (`Thomazo 2013` PhD Thesis + `OA`)

- **Closed G1 `Thomazo 2013` PhD thesis PDF (`https://theses.hal.science/tel-00925722/document`, `200 OK`, `1,173,218 B`, 130 pp., scanned via Swift PDFKit):**
  - On p. 83 (PDF p. 92), §3.4 states: *"Second, we have not presented the complexity of the recognizability problem. It happens to be exactly as hard as the query answering problem. Both membership `[Baget, 2012]` and hardness `[Rudolph, 2012]` are shown by a reduction to (or from) query answering with gbts rules."*
  - Bibliography pp. 125 & 128 confirm **both are unpublished**: `J.-F. Baget: Private communication, 2012` and `S. Rudolph: Private communication, 2012`. The same authors subsequently declared recognizability **open** in `arXiv:1412.4485v1` (2014, `sec-conclusion.tex` L18–26, omitting even Rudolph's reduction) and Lyon–Rudolph `arXiv:2307.08481v2` (*JELIA 2023*: *"widely conjectured, but never formally established"*). *(Good provenance note to mention in `PROOF.md`/`TARGET.md`!)*
- **Verified `1412.4485.src` (`sec-conclusion.tex` L18–26), `2307.08481.src` (`conclusion.tex`), and `2611.27461.src` (Ostropolski-Nalewaja & Thomazo, Nov. 20, 2026):** `2611.27461` disproves finite controllability of pieceful/`gbts`/`bts` only (`0` recognizability results).
- **Closed G1 `OpenAlex` single-work (`6/6` `200 OK`):**
  - `arXiv:1412.4485` → **`OA:W2130899738`**, `yr=2014`, **`c=3`** (`2021:1, 2020:1, 2016:1` — **0 post-2021 citers!**).
  - `arXiv:2307.08481` / `10.1007/978-3-031-43619-2_26` (*JELIA 2023*) → **`OA:W4386987067`**, `yr=2023`, **`c=1`** (`2025:1`).
  - `10.1007/978-3-642-32689-9_2` (*TBMR 2012*) → `OA:W40269333` (`c=6`, `2026:1`).
  - `10.1090/s0002-9947-1969-0246760-1` (Rabin 1969) → `OA:W2162583406` (`c=1,420`).
  - `arXiv:2611.27461` → `OA:W7238808077` (`c=0`).
  - *(Recommend adding `OA:W2130899738` & `OA:W4386987067` to `TARGET.md` `identifiers:` and queueing `filter=cites:` post-reset `~04:40Z`!)*

## 2. Registries, Repos & Local Tools

- **`OCv2` (`4/4` `200 OK`):** `1412.4485` (`0`), `2307.08481` (`1`: self `JELIA'23`), `JELIA'23` (`0`), `TBMR'12` (`2`: `10.14778/2994509.2994532`, `10.1145/3466933.3466953`, unrelated).
- **`DataCite` (`7/7` `200 OK`):** `"1412.4485"` (`0`), `"2307.08481"` (`0`), `"gbts" AND "recognizable"` (`0`), `"greedy" AND "bounded-treewidth" AND "recognizable"` (`0`), `"greedy bounded-treewidth"` (`2`: self + `2307.08481`), `"gbts" AND "decidable"` (`1`: `2307.08481`), `"gbts" AND "existential rules"` (`3`: self + `2307.08481` + `2611.27461`).
- **`Zenodo` (`5/5` `200 OK`):** all `0`. **`Figshare` (`2/2` `200 OK`):** all `0`.
- **`HAL` (`5/5` `200 OK`):** `lirmm-01097137v1` (self `1412.4485`) and 2011–2013 LIRMM papers only (`"gbts" recognizable` → `0`).
- **`HexagonMath` (`4/4` `200 OK`):** all `total: 0`.
- **`Palomar` CC0 API (bare URL `data.palomar-registry.org/api/v1/results`):** `200`, `rev=3705`, `25` entries, `0` hits.
- **`GitHub` REST API (`10/10` `200 OK`, quoted + unquoted):** `"1412.4485"`/`1412.4485`/`2307.08481` (`0`), `greedy bounded-treewidth` (`59`, unrelated incl. `janus-meta-registry#346`), `gbts existential rules` (`1`, unrelated `hcoona/three#1552`), `1337isnot1337/solved-conjectures` (`0`), `LuminaBench/solved-conjectures` (`0`), `org:lean4human` (`0`), `org:the-omega-institute` (`0`), `repositories` (`0`).
- **`tools/novelty_grep.py`:** `0` relevant hits across `402` files (`gbts`/`1412.4485`/`2307.08481`/`Thomazo`/`Baget`).
- **`tools/isitsolved_watch.py query --no-fail`:** `0` hits on `1412.4485`/`2307.08481`/`gbts`/`greedy bounded-treewidth`; `Rudolph` (`1`: own `IIS-C-6182` `linMQ`); `bounded-treewidth set` (unrelated).
- **`tools/arxiv_fetch.py`:** `(all:"gbts" OR all:"greedy bounded-treewidth") AND (all:"rule" OR all:"TGD" OR all:"chase")` (`1412.4485`, `2307.08481`, `2611.27461`) & author sweep (`Thomazo`/`Ostropolski-Nalewaja`/`Baget`/`Mugnier`) — zero recognizability proofs.
- **`search_web` & `WRS`:** checked `gbts` recognizability, `Buron` *pieceful* rulesets, `Rabin`/`MSO`/`S2S`, `IJCAI 2011`, `Thomazo 2013` thesis, `WRS` — zero prior published proof found.

## 3. Disclosed Residuals (Check at Pro Audit / Gate 3)

1. **`S2 /citations` `HTTP 429`:** `ARXIV:1412.4485`, `ARXIV:2307.08481`, `10.1007/978-3-031-43619-2_26`, `10.1007/978-3-642-32689-9_2`.
2. **`OA filter=cites:` `HTTP 429`:** cooldown until `~2026-12-22T04:40Z` (`W2130899738` `c=3 [2021:1,2020:1,2016:1]`, `W4386987067` `c=1 [2025:1]`, `W40269333` `c=6 [2026:1]`).
3. **Paywalled VoR (not bypassed):** *JELIA 2023* (`10.1007/978-3-031-43619-2_26`, `arXiv:2307.08481v2` read verbatim); `DBLP` Anubis PoW `202`.
