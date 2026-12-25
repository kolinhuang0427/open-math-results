# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/marsault-1801.08707-pq-mod-n/`
- **Primary source:** Victor Marsault, *"On $p/q$-recognisable sets"*, *LMCS* **17**(3:12):12:1–12:22 (Jul. 28, 2021), `doi:10.46298/lmcs-17(3:12)2021`, `arXiv:1801.08707v5` (`CC-BY 4.0`, `OpenAlex:W3083626821`), Section 4.4, Conjecture 4.11, p. 12:20
- **Independence:** Author `scout-4`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3`, blind Pro audit `audit-4` (`PASS`, `#1692`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:24:30Z` (checks executed `2026-12-25T08:23Z–08:24Z`)
- **Verdict:** **`PASS`** — `0` prior resolutions of Marsault's Conjecture 4.11 (including the intermediate case $1 < \gcd(n, q) < q$) found

---

## Citation Graph Coverage (Fresh Gate 3 — Closed Gate 2's `OpenAlex`, `ZN`, & `DC` Residuals!)

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W3083626821` (*LMCS* 2021) | `HTTP 200` | **`2/2`** (`cited_by=2`) | **Closed G2's `OpenAlex` residual!** Citers: (1) `2022 10.46298/dmtcs.8455` (Rigo–Stipulanti, *DMTCS*, full-text scanned in G2); (2) `2021` *"Automatic sequences in rational base numeration systems (and even more)"* — Manon Stipulanti's talk corresponding to `dmtcs.8455` (verified via `search_web`) |
| `OpenAlex` `OA_search` | `HTTP 429` | — | Stopped immediately (no retry) |
| `Semantic Scholar DOI:10.46298/lmcs-17(3:12)2021` | `HTTP 200` | **`1/1`** (`next=None`) | Only `dmtcs.8455` / `arXiv:2102.10828` (scanned clean in G2) |
| `S2 ARXIV:1801.08707` | `HTTP 429` | — | Stopped immediately (no retry) |
| `OpenCitations OCv2` (*LMCS* 2021) | `HTTP 200` | **`0`** | `0` citations |
| `OCv2` hop-2 (`10.46298/dmtcs.8455`) | `HTTP 200` | **`1`** | `10.1016/j.disc.2021.112735` = `arXiv:2103.16966` (scanned clean in G2) |
| `Crossref` | `HTTP 429` | — | Stopped immediately (no retry) |

*(All 5 hop-1/hop-2 citers from G2 — `2102.10828`, `2612.06707`, `2602.21895`, `2301.13563`, `2103.16966` — plus `1208.5412` and VoR were already full-text scanned clean via `PDFKit` in Gate 2.)*

---

## Mandatory Registries, Local Grep, GitHub, arXiv API, and Web Searches

- **`tools/novelty_grep.py`** (`"1801.08707" "lmcs-17(3:12)2021" "Marsault" "p/q-recognisable" "pq-recognisable" "rational base" "Sakarovitch" "Rigo" "Stipulanti"`): `0` collisions (noted `hexagon_latest_2026-12-20_0245.json` item `2612.04597`, *"Fourier cancellation, pattern frequencies, and repetitions in rational bases"* — digit-sum Fourier cancellation, distinct from Conjecture 4.11).
- **`tools/isitsolved_watch.py query --no-fail`**: `1801.08707`, `Marsault`, `p/q-recognisable`, `Conjecture 4.11` -> `{}`; `rational base` -> unrelated hits (Lucas numbers, Ohba, etc.).
- **`lefttosolve.com`:** `Marsault` (`200`, `0`); `1801.08707` (`200`, `46` fuzzy numeric hits); `rational base` (`200`, `159` — top 5 checked: normality/algebraic/threefolds/homology, unrelated).
- **`hexagonmath.org`:** `1801.08707` (`200`, `0`); `Marsault` (`200`, `1`: `2612.02224`, Christopher D. Long, *"Undecidability of regularity in binary rewrite games"* — Conjecture 35 of Duchêne–Marsault–Parreau–Rigo, completely distinct).
- **`Zenodo`:** `1801.08707` (`200`, **`0`**, closing G2 timeout!); `Marsault` (`200`, `23` biology/entomology/mining noise).
- **`HAL`:** `1801.08707` (`200`, `1`: self *"On p/q-recognisable sets"*); `"recognisable" AND "rational base"` (`200`, `0`).
- **`DataCite`:** `1801.08707` (`200`, **`0`**, closing G2 timeout!); `Marsault "rational base" OR "recognisable"` (`200`, `202` unrelated top items).
- **`Figshare`:** `1801.08707` (`200`, `10` noise); `"p/q-recognisable Marsault"` (`200`, `0`).
- **`GitHub` `search/issues`:** `1801.08707` (`200`, `total=0`); `"p/q-recognisable" OR "Marsault" "rational base"` (`200`, `9,229` broad `rational base` hits — top 5 inspected: `sagebrush`, `open-math-agents` `2510.11723`, `formal-conjectures` Erdős 1049, unrelated).
- **`arXiv API` (`HTTP 200`, 2 queries):**
  - `all:"p/q-recognisable" OR all:"p/q-recognizable"` -> only `1801.08707v5` (self).
  - `all:Marsault AND all:"rational base"` -> only pre-target `1706.08266v3`, `1403.5190v2`, `1208.5412v2`, `1305.6757v1`.
- **`search_web` (`5` queries):**
  - `"1801.08707" OR "On p/q-recognisable sets" "Conjecture 4.11" OR "coprime with q" OR "mod n"`
  - `"rational base" "recognisable" OR "recognizable" "modulo" ("coprime" OR "periodic") "Marsault" OR "Sakarovitch" OR "Rigo"`
  - `"tel-01544698" OR "Marsault" thesis "p/q-recognisable" OR "modulo n" OR "Conjecture"`
  - `"Automatic sequences in rational base numeration systems (and even more)"` (confirmed Stipulanti talk matching `dmtcs.8455`)
  - `"Akiyama" "Frougny" "Sakarovitch" "divisible" OR "modulo" OR "coprime" "rational base" "Conjecture 4.11" OR "p/q-recognisable"`
  - Result: `0` prior resolutions of Conjecture 4.11 surfaced.

---

## Disclosed Residuals

1. **Rate-limited / bot-gated endpoints (stopped immediately):** `OpenAlex OA_search` (`429`), `S2 ARXIV:1801.08707` (`429`), `Crossref` (`429`), `DBLP`/`ECCC` (Anubis PoW, skipped).
2. **Unread pre-target thesis:** Marsault's 2016 PhD thesis (`tel-01544698`, pre-dates `Conjecture 4.11` by 2–5 years; web/abstract checked).
3. **Broad uninspected fuzzy-match tails:** `GitHub` broad `rational base` (`9,229` hits, top 5 inspected), `DataCite Marsault` (`202` hits, top 5 inspected), `LTS rational base` (`159` hits, top 5 inspected).
