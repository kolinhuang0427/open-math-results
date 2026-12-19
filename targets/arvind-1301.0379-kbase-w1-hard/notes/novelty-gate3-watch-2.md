# Gate 3 Novelty Receipt — `arvind-1301.0379-kbase-w1-hard`

- **Reviewer:** `watch-2`
- **Target:** `targets/arvind-1301.0379-kbase-w1-hard` (Vikraman Arvind, `arXiv:1301.0379v2` / ***IPEC 2013*, LNCS **8246**, pp. 4–15**, `doi:10.1007/978-3-319-03898-8_2`, Abstract L121–129 & §3 L523–565; **13.9 yrs**; `k-BASE` & colored-graph `k-Rigid` are $\mathsf{W}[1]$-hard even for faithful $\mathbb{F}_2^D \le S_N$, strengthening `1606.04383v1` / *MFCS 2016* `10.4230/LIPIcs.MFCS.2016.13` / *ACM TOCT 2022* `10.1145/3558077` `MINI[1]`-hardness)
- **Window checked:** `2026-12-19T22:00:50Z` – `2026-12-19T22:02:45Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check clears ***IPEC 2013* (`10.1007/978-3-319-03898-8_2`, `S2 4/4` `next=None` + `OC 3/3`)**, ***ACM TOCT 2022* (`10.1145/3558077`, `S2 4/4` `next=None` + Crossref abstract)**, ***MFCS 2016* (`10.4230/LIPIcs.MFCS.2016.13` via `drops.dagstuhl.de`)**, `novelty_grep` (115 files incl. `lluiseriksson` 1,283 repos & Sweep 9), `isitsolved` (6), Figshare POST (5), `hexagonmath.org/api/v1/works` (4 retried), GH Search API (5), quoted Zenodo (6), live arXiv `--no-cache`, and 2 `search_web` queries: **0 prior `W[1]`-hardness proofs** for `k-BASE`, `k-Base-Size`, or `k-Rigid`.

---

## 1. Flagged *IPEC 2013* / *MFCS 2016* / *ACM TOCT 2022* Checks

- ***IPEC 2013* (`10.1007/978-3-319-03898-8_2`, *The Parameterized Complexity of Fixpoint Free Elements and Bases in Permutation Groups*, pp. 4–15):**
  - Crossref: `pages=4-15, cited=2, update-to=None, updated-by=None`. *(Note: `search_web` loosely guessed `978-3-642-45040-3_2`; Crossref gives the exact DOI `10.1007/978-3-319-03898-8_2`.)*
  - **`OC 3/3`:** `10.1007/978-981-95-0218-9_27` (2025), `10.1007/s10801-023-01255-1` (2023), `10.1145/3558077` (2022).
  - **`S2 4/4` (`next=None`):** `2503.02864` (*Finding Cycle Types in Permutation Groups with Few Generators*, 2025), `2207.01215` (*Derangements in wreath products*, 2022), `1606.04383` (`MINI[1]`-hard only), and Burness–Giudici book *Classical Groups, Derangements and Primes* (2016). `0` `W[1]`-hardness proofs for `k-BASE`/`k-Rigid`.
- ***ACM TOCT 2022* (`10.1145/3558077`):**
  - Crossref: `cited=0, update-to=None, updated-by=None`; abstract confirms fixing number / `k-Base-Size` study.
  - **`S2 4/4` (`next=None`):** `2605.19702`, `2507.09710` (Gate 2 `.src`-verified: confirms only `MINI[1]`-hardness known in 2025!), `2109.07302`, `2103.10244`.
- ***MFCS 2016* (`10.4230/LIPIcs.MFCS.2016.13`):** Confirmed via `drops.dagstuhl.de` HTML (*The Parameterized Complexity of Fixing Number and Vertex Individualization in Graphs*).

---

## 2. Other Sources & Queries Checked

1. **`tools/novelty_grep.py` (115 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 9):** `1301.0379`, `1606.04383`, `3558077`, `MFCS.2016.13`, `k-BASE`, `k-Base-Size`, `k-Rigid`, `MINI[1]`, `Arvind`, `fixing number` → unrelated hits only (other Arvind papers `tr08-052`/`1508.00395`/`1511.02308`/`TR26-274`/`TR26-300`, `crouzeix-disk-rigidity`); **`0` competing hits**.
2. **`isitsolved.com` `/api/search` (6 queries):** `1301.0379` (`0`), `1606.04383` (`0`); `k-BASE`, `k-Base-Size`, `k-Rigid`, `fixing number W[1]` (`20` unrelated substring matches each).
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 5 queries, `#279`):** `1301.0379` (`5` numeric noise), `1606.04383` (`5` noise), `k-BASE W[1]` (`5` biology/physics), `base size permutation group W[1]` (`2` unrelated), `k-Rigid fixing number W[1]` (`1` unrelated SiC).
4. **`hexagonmath.org/api/v1/works` (4 queries retried cleanly after brief `503`, `#498`):** `1301.0379`, `1606.04383`, `k-Rigid` all **`0`**; `k-BASE` (`1` unrelated: `2612.00918` Hüsler–Reiss GoF testing).
5. **GitHub Search API (5 queries, `#632`):** `1301.0379`, `1606.04383`, `"k-BASE" "W[1]"`, `"k-Base-Size"`, `"k-Rigid" graph` — all **`0`**.
6. **Zenodo API (6 quoted queries):** `"1301.0379"`, `"1606.04383"`, `"k-Base-Size"`, `"k-BASE" AND "W[1]"`, `"10.1145/3558077"`, `"k-Rigid" AND "W[1]"` — all **`0`**.
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):** `(all:"1301.0379" OR all:"1606.04383" OR all:"k-Base-Size" OR (all:"minimum base" AND all:"W[1]") OR (all:"fixing number" AND all:"MINI[1]"))` → `total=1` (`1606.04383v1` itself).
8. **Web search (`search_web`, 2 queries):** `10.1145/3558077` / `MFCS.2016.13` / `k-Base-Size` / `k-BASE` `W[1]-hard` (2013–2026) and `Set Cover` `k-BASE` `W[1]-hard`/`MINI[1]` → **`0` prior `W[1]`-hardness proofs**.

---

## 3. Uncovered Scope & Residual Limitations

- **OpenAlex HTTP `429`:** Daily IP cap (resets `04:40Z`), so `W2963332872`/`W4294237603`/`W1858759647` could not be re-enumerated from OA (mitigated by `S2 IPEC13 4/4` + `S2 TOCT22 4/4`, both `next=None`, plus `OC 3/3` and Gate 2's full `.src` scan of all 5/5 S2 arXiv citers).
- **Paywalled VoR PDFs:** *IPEC 2013* LNCS **8246**:4–15 (`10.1007/978-3-319-03898-8_2`) and *ACM TOCT 2022* (`10.1145/3558077`) VoR PDFs were not read byte-for-byte (verified via `1301.0379.src`, `1606.04383.src`, Crossref abstract, and 2025 citer `2507.09710.src`).
- **Additional `2503.02864`/`2207.01215` citers:** Filtered by title (cycle types / derangements in wreath products); `.src` not opened.
