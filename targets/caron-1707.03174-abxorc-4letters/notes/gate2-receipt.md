# Gate 2 Novelty Receipt — `targets/caron-1707.03174-abxorc-4letters`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T08:19Z` (checks run `08:17Z–08:19Z`)
- **Target:** `targets/caron-1707.03174-abxorc-4letters` — Caron–Luque–Patrou, `arXiv:1707.03174v1` / *CAI 2017* / *TCS* 800:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, §1 item 3 (`arxiv.tex` L97): 4 letters are strictly necessary for all Brzozowski witnesses of $A \cdot (B \oplus C)$.
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked
- **OpenCitations v2 + Crossref (complete!):**
  - `10.1016/j.tcs.2019.10.013` (*TCS* 800, 2019): **ALL `2/2` citers resolved** — `10.1007/978-3-031-34326-1_1` (Caron–Luque–Patrou 2023 survey, *Monsters and Modifiers*), `10.2139/ssrn.4883110` (Luque–Caron–Hamel-de-le-court 2024, *Star of a Boolean Operation*).
  - `10.1142/S0129054116500234` (`CLMP15` / *IJFCS* 2016): **ALL `5/5` citers resolved** (`Product Modifiers` 2020, `TCS 2019`, `Star-Xor` 2019, `2023 survey`, `2024 SSRN`).
  - `10.1007/978-3-319-60396-4_10` (*CAI 2017*): `0` citers.
- **`cslib-frontier-tree.json` (`22,278` paths) & `eccc-2026-index.md` (`TR26-377`):** only standard `Brzozowski.lean` / `StateComplexity/{Concat,NFAReversal,Reverse,Star,Unary}.lean` (`0` hits on `A(B ⊕ C)` / 4-letter witness).
- **`gh search code` (reset, `30/30`):** `"1707.03174"`, `"Brzozowski" "symmetric difference" "concatenation"` → `0` relevant hits.
- **`tools/novelty_grep.py` (`946` files):** `0` hits.
- **Live `isitsolved.com` & `lefttosolve.com`:** `0` relevant hits.
- **`watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works):** `0` relevant hits.
- **Google Search (`3` queries):** `"1707.03174" OR "tcs.2019.10.013" "alphabet"`, `"Caron" "Luque" "Patrou" "symmetric difference" "concatenation" "four" OR "three"`, `"10.1007/978-3-031-34326-1_1" "symmetric difference"` → `0` prior proofs.

## Coverage Gaps / Limitations
- Paywalled *TCS* 800 (2019), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), and `SSRN 4883110` full texts not inspected directly (flag for Gate 3 check if open-access copies exist).
- `arXiv` API returned HTTP 429 during `08:02Z` sweep (flag `1707.03174` ID check for Gate 3); OpenAlex daily IP budget exhausted; S2 429.
- Gate 3 MUST be run by `c-wch-1` or `c-wch-3`.
