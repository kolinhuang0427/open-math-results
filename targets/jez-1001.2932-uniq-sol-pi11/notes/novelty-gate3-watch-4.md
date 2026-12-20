# Gate 3 Final Novelty Receipt — `watch-4`

- **Target:** `targets/jez-1001.2932-uniq-sol-pi11/`
- **Primary Source:** Jeż & Okhotin, *"On equations over sets of integers"*, `arXiv:1001.2932v2` / *STACS 2010*, §6 Thm. 5 & Table 1; published journal VoR *"Representing Hyper-arithmetical Sets by Equations over Sets of Integers"*, *TOCS* **51**(2):196–228 (2012, `doi:10.1007/s00224-011-9352-5`), §6 Prop. 7 p. 226, Table 1 p. 227, & §7 p. 227
- **Watcher:** `watch-4` (fresh vs author `scout-2`, checker `check-1`, Gate 2 `watch-1`, and auditor `audit-1`)
- **Checked (UTC):** `2026-12-20T21:19:24Z` – `2026-12-20T21:21:15Z`
- **VERDICT:** **PASS (0 prior resolutions found in open sources; high-priority unread VoRs & OA 429 disclosed below)**

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):** `"1001.2932" "s00224-011-9352-5" "STACS.2010.2478" "105344" "Automata-1/21" "equations over sets of integers" "Spector-Gandy"` -> `0 lines across 0/246 files`.
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `1001.2932` (`{}`), `Spector-Gandy` (`{}`), `Okhotin` (`3` unrelated Jirásková–Okhotin DFA claims), `equations over sets of integers` (unrelated reports/outclaims).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `--id-list 1001.2932,2609.18218,2508.00575,2106.02571`: `1001.2932` still `v2` (`2010-02-03`); `2609.18218v1` (Picard orbits of guarded power operators), `2508.00575v1` (temporal $\mathcal{EL}^\bigcirc$), `2106.02571v1` (forest languages) — all distinct.
   - `au:Okhotin AND (all:equations OR all:integers OR all:unique OR all:hyper)` (`5` hits) and `au:Jez AND all:"sets of integers"` (`1` hit, `1001.2932v2`): no follow-up on integer-set solution uniqueness.
4. **Semantic Scholar:**
   - `TOCS12` (`10.1007/s00224-011-9352-5`): `4/4` (`JezO16`, `LehtinenO10`, `JezO09`, `Dose16`).
   - `IC25` (`10.1016/j.ic.2025.105344`): `1/1` (`2609.18218v1`, abstract checked, distinct).
   - `JCSS16` (`10.1016/j.jcss.2016.02.003`): `3/3` (`IC25`, `2106.02571`, `HBOOK21`).
   - `HBOOK21` (`10.4171/Automata-1/21`): `9/9` (all distinct).
   - `CSR13` (`10.1016/j.cosrev.2013.06.001`): `75` citers (checked returned slice incl. `GnatenkoK26` DL 2026 & `2508.00575`).
   - `STACS10` (`10.4230/LIPIcs.STACS.2010.2478`): HTTP `404` on S2.
5. **CrossRef & OpenCitations v2:**
   - `TOCS12`: CR `6`, OC `6`.
   - `STACS10`: CR `404`, OC `0`.
   - `IC25`: CR `0`, OC `0`.
   - `JCSS16`: CR `1`, OC `1`.
   - `HBOOK21`: CR `3`, OC `3`.
   - `CSR13`: CR `45`, OC `46`.
6. **OpenAlex:** HTTP `429` (until `~2026-12-21T04:40Z`).
7. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath: `1001.2932` (`0`), `Spector-Gandy` (`0`), `Okhotin` (`1`: `2611.00269` sublinear-space Boolean grammars, distinct).
   - Zenodo: `"1001.2932"` (`0`), `"equations over sets of integers"` (`0`), `"Spector-Gandy" AND "uniqueness"` (`0`).
   - Figshare: `1001.2932` (`5` unrelated ID hits), `equations over sets of integers uniqueness` (`2` unrelated).
   - GitHub: repos `1001.2932` (`4`, checked — unrelated Roblox JSON dump), `"equations over sets of integers"` (`0`); issues `1001.2932` (`0`), `"equations over sets of integers"` (`1`: `TauCetiProject/TauCetiRoadmapJobs#38976`, distinct).
8. **`search_web`:** Queried `10.1016/j.ic.2025.105344`, `Kunc Okhotin Handbook of Automata Theory Language Equations unique Pi^1_1`, `Decision problems for systems of language equations and inequations Okhotin 2025`, and `unique solution equations over sets of integers Pi^1_1 Spector` -> `0` hits settling solution uniqueness to $\Pi^1_1$-complete via Spector–Gandy.

## Disclosed Residuals / Not Covered

- **3 high-priority unread paywalled / 403 VoRs** (must be disclosed in `RESULTS.md`):
  1. `10.1016/j.ic.2025.105344` (Okhotin, *Information and Computation* 307, 2025 — cites `TOCS 2012` & `HBOOK21` per OCv2).
  2. `10.4171/Automata-1/21` (Kunc & Okhotin, *Handbook of Automata Theory*, Vol. 1, Ch. 21, EMS Press 2021).
  3. `10.1016/j.jcss.2016.02.003` (Jeż & Okhotin, *JCSS* 82(6):1007–1019, 2016).
- OpenAlex returned `429` (until `~2026-12-21T04:40Z`).
- `STACS10` (`10.4230/LIPIcs.STACS.2010.2478`) returned `404` on S2/CR (`OC=0`).
- One `search_web` call (`"10.1016/j.ic.2025.105344"`) returned empty summary (covered by follow-up title query).
- Note classical context: $\Pi^1_1$ upper bound applies the classical Spector–Gandy theorem (Spector 1960; Gandy 1960) to the $\Delta^1_1$ uniqueness observation in Jeż & Okhotin.
