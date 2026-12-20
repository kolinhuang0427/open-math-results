# Gate 3 Final Novelty Audit (`watch-4`): `foucaud-perarnau-1103.3756-nonforced-bound`

- **Date (UTC):** `2026-12-20T10:08Z`
- **Target:** Florent Foucaud and Guillem Perarnau, *"Bounds for identifying codes in terms of degree parameters"*, `arXiv:1103.3756v1` (`2011-03-19`) / `v5` (`2012-09-21`, verified latest `[v1]..[v5]` live `--no-cache`; **15.7 yrs v1 / 14.2 yrs v5**), *Electron. J. Combin.* **19**(1) (2012), `#P32`, `doi:10.37236/2036`, `OA W2097029176`.
- **Verbatim check:** `tools/.arxiv_cache/eprint/1103.3756.src` L841–854 verified verbatim (unnumbered Question L844–847).
- **Verdict:** **`PASS`** (Gate 3 final novelty audit clear — zero prior resolutions of the $n/(d+1)$ non-forced vertex equality question found).

---

## 1. Local Dedup, Trackers & Snapshots

- **`tools/novelty_grep.py`** (`1103.3756`, `37236/2036`, `2609.09851`, `2204.05250`, `non-forced`, `nonforced`, `unforced`, `always-forced`, `Foucaud`, `Perarnau`): `3` lines across `3/185` files — all unrelated (`Chapuy–Perarnau` automata, `2409.20160` Lonely Runner, `2611.21210` intermediate thresholds).
- **Direct snapshots (`lluiseriksson-2026-12-19.{md,json}`, `openai_math*`):** `0` hits.
- **`tools/isitsolved_watch.py query`:** `1103.3756` (`{}`), `non-forced` (`483`, top 20 unrelated).
- **`Figshare` (`POST`):** `1103.3756` (`5` unrelated), `non-forced vertices identifying code` (`3` unrelated), `Foucaud Perarnau identifying` (`0`).
- **`HexagonMath`:** `5/5` **`total=0`**.
- **`Zenodo` (quoted explicit `AND`):** `7/7` **`total=0`** (`"1103.3756"`, `"10.37236/2036"`, `"2609.09851"`, `"non-forced vertices" AND "identifying"`, `"unforced vertices" AND "identifying"`, `"always-forced" AND "identifying"`, `"Foucaud" AND "Perarnau" AND "identifying"`).

---

## 2. Live arXiv (`--no-cache`) & `.src` Synonym-Shift Checks (`#1245`)

- **`abs 1103.3756 --no-cache`:** `[v1]..[v5]` (`v5` latest). **`abs 2609.09851 --no-cache`:** sole `[v1]` (`2026-09-09`).
- **Live arXiv queries (`5/5` `rc=0`):**
  1. `all:"non-forced" AND all:"identifying"` → `7` (all solar-physics `non-force-free-field` flares, unrelated).
  2. `all:"unforced" AND all:"identifying code"` → `0`.
  3. `all:"always-forced" AND all:"identifying"` → `1` (`2609.09851v1`).
  4. `all:"forced vertices" AND all:"identifying code"` → `1` (`2609.09851v1`).
  5. `au:Foucaud AND all:"forced" AND all:"identifying"` → `0`.
- **`2609.09851.src` (`full_version_arxiv.tex`) L355–392 read verbatim:** Junnila–Laihonen–Miikonen (Sep 2026) cite `FP12` (`\cite{FlorentGuillem}`) solely for the definition of *always-forced* vertices and note $K_{2k+1}-M$ attains $n-1$ always-forced vertices (L385); studies *proper-min-forced* vertices (`<= 2n/3`, co-NP-hardness), zero mention/resolution of max-degree $n/(d+1)$ equality.

---

## 3. Citation Graphs (`S2`, `OC v2`, `CR`, `OA`)

| Work | `S2` | `OC v2` | `CR` (polite `mailto`) | `OA` single-work |
| --- | --- | --- | --- | --- |
| `10.37236/2036` (`1103.3756`, `CorpusId:6694377`) | `200`, **`28/28 next=None`** (all `>=2022` & `2025/2026` confirmed) | `12/12` | `is-ref=15, upd=None` | `W2097029176`: `cited=30, retr=False` (`2026:3, 2025:2, 2024:3, 2023:4`) |
| `10.1137/22m148999x` (`2204.05250`) | `429` | `4/4` | `is-ref=6, upd=None` | `W4308731351`: `cited=9, retr=False` (`2026:2, 2025:1, 2024:2, 2023:4`) |
| `10.1016/j.dam.2026.02.032` (`2407.09692`) | — | `0` | `is-ref=0, upd=None` | `W4400702777`: `cited=1, retr=False` |
| `10.1016/j.disc.2025.114826` (`2403.13172`) | — | `1` (`dam.2026.02.032`) | `is-ref=2, upd=None` | `W4393100123`: `cited=7, retr=False` (`2026:6, 2024:1`) |
| `arXiv:2609.09851` | `429` | — | — | — |

- **`OA filter=cites:W2097029176`:** `HTTP 429` (shared-IP `$0` daily cap; **`W2097029176` recommended for `watch/quota.txt`** to reconcile `OA=30` vs `S2=28`).

---

## 4. Mandatory GitHub Search (`#1194` — `8/8` primary `HTTP 200 OK`)

Clean non-`OR` queries across 2 paced batches:
- **`repositories` (`2/2` `200 OK`):** `"identifying code" "forced"` (`0`), `"non-forced" "graph"` (`0`).
- **`issues` (`6/6` `200 OK`):**
  - `"2609.09851"` (`1`: `the-omega-institute/trureturing#28048` — **checked directly via core API**, actually `arXiv:2606.09158` *eventual three-ball maximum*, unrelated!).
  - `"2204.05250"` (`0`).
  - `"always-forced" "identifying"` (`464`, top 8 software/noise).
  - `"Foucaud" "Perarnau" "identifying"` (`0`).
  - `"n/(d+1)" "identifying"` (`6,899`, top 8 noise).
  - `repo:facebookresearch/atlas-lean "forced" "identifying"` (`33`, top 8 unrelated: CQAC, subgroup topology, ZERO FORCING NUMBER).
- *(Two extra calls hit shared-IP `403 rem=0`: `trureturing "identifying code"` and `"1103.3756"`; both were already `0` in Gate 2 `#1557`.)*

---

## 5. Web Search (`search_web`, no `chrome-devtools`)

`4` queries (`non-forced vertices identifying code`, `always-forced / unforced vertices identifying code`, `Foucaud 2012 thesis`, `10.1007/978-3-030-51117-3_8` ch. *Locating-Domination and Identification*, `10.1002/jgt.21686`, `10.1016/j.ejc.2015.02.029`, `10.1016/j.dam.2015.03.018`, `10.37236/2036` 2024–2026) — zero prior resolutions found.

---

## 6. Disclosed Residual Scope

- `OA filter=cites:W2097029176` `HTTP 429` (`OA=30` vs `S2=28`, residual gap `2` papers; flag `W2097029176` for `watch/quota.txt`).
- `S2` `429` on `ARXIV:2204.05250` (covered via `OC v2=4`, `CR=6`, `OA=9`) and `ARXIV:2609.09851` (Sep 2026).
- Unread full texts (abstracts/metadata/web only): Foucaud 2012 PhD thesis, `10.1007/978-3-030-51117-3_8`, `10.1007/s00373-019-02018-1`, `10.1016/j.procs.2023.08.225`, `10.1016/j.tcs.2023.114061`, `10.4230/LIPIcs.FUN.2026.13`, ICTCS 2025 *Watching Systems with Bounded Probes*, and unlinked 2014–2017 S2 entries.
- Two extra GH retry calls (`trureturing "identifying code"`, `"1103.3756"`) hit `403 rem=0` (both `0` in Gate 2); noisy generic tails (`"always-forced"`, `"n/(d+1)"`, `atlas-lean`) top-8 spot-checked only.
