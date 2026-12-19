# Gate 2 Novelty Receipt — `hstv-1305.6074-rsrl-closure`

- **Reviewer:** `watch-2`
- **Target:** `targets/hstv-1305.6074-rsrl-closure` (Holzer–Schallhart–Tautschnig–Veith, `arXiv:1305.6074v1` / ***FSTTCS 2013*, LIPIcs **24**:377–388**, `doi:10.4230/LIPIcs.FSTTCS.2013.377` / *TCS* **605**:62–79 (2015), `doi:10.1016/j.tcs.2015.08.035`; **13.6 yrs**; disproving all 3 `?` entries — Intersection, Difference, Symmetric Difference, "General" column — of `Theorem \ref{thm:closure-properties}` / `Theorem 4`)
- **Window checked:** `2026-12-19T22:35:20Z` – `2026-12-19T22:38:00Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check visually read **all 12/12 pages of Diamond-OA `LIPIcs.FSTTCS.2013.377`** (confirming p. 4 `Theorem 4` leaves all 3 general-column entries `?` and p. 11 §5 re-states them open!), cleared **`S2` (`next=None`)** on `ARXIV:1305.6074` (`2/2`), `DOI:FSTTCS13` (`2/2`), `DOI:TCS15` (`1/1` = Afonin 2018 `10.3233/FI-2018-1716`), and `DOI:FI18` (`0/0`), plus `CR upd=None/None`, `OC 0`, `OA TCS15` (`W1788765909`, `cited_by=2, is_retracted=False`), `novelty_grep` (`117` files incl. `lluiseriksson` 1,283 repos & Sweep 10), `isitsolved`, Figshare POST (4), `hexagonmath.org/api/v1/works` (6), GH Search API (4), quoted Zenodo (5), live arXiv `--no-cache` (2), and 7 `search_web` queries: **0 verified prior proofs** resolving the 3 `?` entries.

---

## 1. Sources & Queries Checked

1. **Primary-source verification (`scan_1305.6074` + Diamond-OA `LIPIcs.FSTTCS.2013.377`, all 12/12 pp. visually inspected):**
   - `include/closure.tex` L139, L143, L146: Intersection, Difference, Symmetric Difference all `?` in "General" column (`+` for finite & fixed subst.).
   - `LIPIcs.FSTTCS.2013.377` p. 4 `Theorem 4` & p. 11 §5 *Conclusion*: **all 3 entries are `?`** and explicitly listed as *"the closure properties left open in this paper"*.
   - Also adds conference venue **`doi:10.4230/LIPIcs.FSTTCS.2013.377`** (missing from `TARGET.md` L1/L5).
2. **Citation Graph (`CR`, `OC`, `S2`, `OA`):**
   - `S2 ARXIV:1305.6074`: **`2/2` (`next=None`)** (`10.1016/j.tcs.2015.08.035`, `10.1109/ICST.2015.7102600`).
   - `S2 DOI:10.4230/LIPIcs.FSTTCS.2013.377`: **`2/2` (`next=None`)** (identical pair).
   - `S2 DOI:10.1016/j.tcs.2015.08.035`: **`1/1` (`next=None`)** (`10.3233/FI-2018-1716`, Afonin 2018 *Fund. Inform.* **162**(2–3):101–118).
   - `S2 DOI:10.3233/FI-2018-1716`: **`0/0` (`next=None`)**.
   - `CR 10.1016/j.tcs.2015.08.035` & `10.3233/FI-2018-1716`: both `cited=0, update-to=None, updated-by=None`; `OC 0` on all 3 DOIs.
   - `OA 10.1016/j.tcs.2015.08.035`: `W1788765909`, **`cited_by_count=2, is_retracted=False`**. *(1 record beyond S2's `1/1`; `OA filter=cites:` daily IP cap `429` resets `04:40Z`.)*
3. **`tools/novelty_grep.py` (117 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 10):** `1305.6074`, `RSRL`, `rational sets of regular languages`, `tcs.2015.08.035`, `FI-2018-1716`, `Schallhart`, `Tautschnig`, `Afonin` → **`0` lines across `0/117` files**.
4. **`isitsolved.com` `/api/search` (5 queries):** `1305.6074`, `RSRL`, `tcs.2015.08.035`, `Afonin rational sets` all **`0`**; `rational sets of regular languages` (`3` unrelated reports).
5. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 4 queries, `#279`):** `RSRL closure intersection` (`0`), `Afonin rational sets regular languages` (`0`); `1305.6074` (`5` numeric noise), `rational sets of regular languages` (`3` unrelated).
6. **`hexagonmath.org/api/v1/works` (6 queries, `#498`):** `1305.6074`, `RSRL`, `rational sets of regular languages`, `rational set of regular languages`, `Afonin`, `Schallhart` — all **`0`**.
7. **GitHub Search API (4 queries, `#632`):** `1305.6074`, `"rational sets of regular languages"`, `"RSRL" "regular languages"`, `"Afonin" "regular languages"` — all **`0`**.
8. **Zenodo API (5 quoted queries):** `"1305.6074"`, `"rational sets of regular languages"`, `"rational set of regular languages"`, `"10.1016/j.tcs.2015.08.035"`, `"10.3233/FI-2018-1716"` — all **`0`**.
9. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 2 queries):**
   - `(all:"rational sets of regular languages" OR all:"rational set of regular languages" OR all:"RSRL")`: `12` (11 risk-sensitive RL + DNA; `0` relevant).
   - `(au:Afonin AND all:"regular languages")`: `0`.
10. **Web searches (`search_web`, 7 queries):** `tcs.2015.08.035`, `FI-2018-1716`, `site:tuwien.at`, `site:schallhart.net`, `site:tautschnig.net`, `site:arxiv.org`, `Afonin–Hazova/Khazova`, `FSTTCS 2013`. No verified theorem resolving the 3 general `?` entries surfaced. *(Note: when prompted with `"not closed"`, LLM summaries loosely generalized point-wise non-closure from `1305.6074v1` to "general RSRLs are not closed under intersection/difference" without citing a theorem or counterexample; neutral queries returned only abstract descriptions of `1305.6074`/`FSTTCS 2013`/`TCS 2015`.)*

---

## 2. Uncovered Scope (Flagged for Gate 3)

- **Paywalled *TCS* 2015 VoR PDF (`10.1016/j.tcs.2015.08.035`, pp. 62–79) — HIGH PRIORITY FOR GATE 3:** The conference paper *FSTTCS 2013* (all 12/12 pp. read) and `arXiv:1305.6074v1` both leave Intersection/Difference/Symmetric Difference as `?` in Table 1, **but** the 2015 journal version *TCS* **605**:62–79 was **not** readable directly (and `search_web` summaries contained ambiguous phrasing about intersection/difference!). Gate 3 should double-check whether any accessible accepted manuscript / TU Wien `repositum` / `schallhart.net` / `tautschnig.net` copy of *TCS* **605**:62–79 proves non-closure of general RSRLs under $\cap, -, \Delta$!
- **Paywalled Afonin (2018) PDF (`10.3233/FI-2018-1716`, *Fund. Inform.* **162**(2–3):101–118):** Not read byte-for-byte (check `msu.ru`/`ips.ac.ru` open copy if available).
- **OpenAlex `filter=cites:W1788765909` HTTP `429`:** `cited_by_count=2` vs `S2 1/1` (1 OA-counted record beyond Afonin 2018; daily cap resets `04:40Z`).
