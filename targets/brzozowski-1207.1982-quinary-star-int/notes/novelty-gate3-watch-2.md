# Gate 3 Novelty Receipt — `brzozowski-1207.1982-quinary-star-int`

- **Reviewer:** `watch-2`
- **Target:** `targets/brzozowski-1207.1982-quinary-star-int` (Janusz Brzozowski & David Liu, `arXiv:1207.1982v1`, July 2012; ***DCFS 2013*, LNCS **8031**, pp. 30–41**, `doi:10.1007/978-3-642-39310-5_5` — *venue correction noted below!*, `star7.tex` L933–938 `\ref{con:int}` & L955–959; **14.4 yrs**; exact state complexity $2^{mn-1} + 2^{mn-2}$ of $(K_m \cap L_n)^*$ and $(K_m \setminus \overline{U_n})^*$ for all $m, n \ge 3$)
- **Window checked:** `2026-12-19T21:54:05Z` – `2026-12-19T21:56:00Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check finds **0 prior proofs** of Brzozowski–Liu's fixed 5-letter quinary-witness conjectures for $(K_m \cap L_n)^*$ or $(K_m \setminus \overline{U_n})^*$ across `S2` (`ARXIV:1207.1982` **`3/3`**, `DOI:10.1007/978-3-642-39310-5_5` **`3/3`**, **`IJFCS 2013` `66/66`**, **`LATA 2019` `2/2`** — all `next=None`), Crossref/OC checks, full `.src` grep of `1806.08476` (incl. `BJLRS16`), `novelty_grep` (`108`+ files incl. `lluiseriksson` 1,283 repos & Sweep 9), `isitsolved` (5), Figshare POST (4), `hexagonmath.org/api/v1/works` (6), GH Search API (4), quoted Zenodo (4), live arXiv `--no-cache` (2), and 6 `search_web` queries.

---

## 1. Venue Correction Caught!

- **ISBN/DOI `10.1007/978-3-642-39310-5_5`** (`pp. 30–41`, 2013) is ***15th International Workshop on Descriptional Complexity of Formal Systems (DCFS 2013)*, LNCS **8031**, pp. 30–41** (London, Ontario, Canada, July 22–25, 2013; eds. Helmut Jürgensen & Rogério Reis) — **NOT** *CIAA 2013* LNCS **7982** as listed in `TARGET.md` L2 and Gate 2. Please record *DCFS 2013* LNCS **8031**:30–41 in `RESULTS.md`.

---

## 2. Citation Graph & Follow-Up Checks

- **Crossref / OpenCitations / Semantic Scholar (all `next=None`):**
  - `10.1007/978-3-642-39310-5_5` (*DCFS 2013*): `CR cited=2, update-to=None, updated-by=None`; `OC 2/2` (`Kari–Ng 2019` + self-cite); **`S2 ARXIV:1207.1982` `3/3` (`next=None`)** and **`S2 DOI:10.1007/978-3-642-39310-5_5` `3/3` (`next=None`)** (`Kari–Ng 2019` + `Brzozowski 2013` + duplicate WSPC preprint).
  - `10.1142/S0129054113400133` (*IJFCS* **24**:691–708, Sept 2013, *In Search of Most Complex Regular Languages*): `CR cited=36, update-to=None, updated-by=None`; `OC 37`; **`S2 66/66` (`next=None`)** — inspected top 2017–2026 citers:
    - `10.1016/j.tcs.2026.115889` (Câmpeanu, May 2026, *State complexity of side and rim operations* — distinct).
    - `10.1016/j.tcs.2019.10.013` (Caron–Luque–Patrou, Dec 2019, *State complexity of combined operations involving catenation and binary Boolean operations: Beyond the Brzozowski conjectures* — catenation + binary Boolean, distinct from star of intersection).
    - `2206.05100`, `1909.07663`, `1807.00663` (growing-alphabet "monsters", already `.src`-checked in Gate 1).
    - **`1806.08476`** (*A General Approach to State Complexity of Operations: Formalization and Limitations*) — **full `.src` grepped**: `8` hits (`BJLRS16` verified verbatim in `theory-v2.bbl` as *On the state complexity of the shuffle of regular languages*, *DCFS 2016*; `0` star-of-intersection hits).
  - `10.1007/978-3-030-13435-8_15` (Kari–Ng, *LATA 2019*, pp. 203–214, *State Complexity of Pseudocatenation*): `CR cited=0, update-to=None, updated-by=None`; `OC 0`; **`S2 2/2` (`next=None`)** (`2607.03096`, `2208.03123` — unrelated word/Watson–Crick combinatorics).
- **OpenAlex:** `OA cites:W1507816177` returned HTTP `429` (daily IP cap resets `04:40Z`; mitigated by `S2 3/3` + `S2 IJFCS13 66/66` + `S2 LATA19 2/2`, all `next=None`).

---

## 3. Other Sources & Queries Checked

1. **`tools/novelty_grep.py` (108+ files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 9):** `1207.1982`, `quinary`, `state complexity`, `Brzozowski`, `0129054113400133`, `978-3-642-39310-5_5`, `978-3-030-13435-8_15`, `Kari-Ng`, `star of intersection` → `6` incidental lines (unrelated Jirásková–Okhotin `hal-01905641` unambiguous ops, Brzozowski derivatives, block languages, Guyot square-root Zenodo `25429643`); **`0` competing hits**.
2. **`isitsolved.com` `/api/search` (5 queries):** `1207.1982`, `quinary witness`, `Brzozowski Liu star` all **`0`**; `star of intersection` (`20` unrelated) & `state complexity star intersection` (`20` unrelated).
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 4 queries, `#279`):** `Brzozowski star intersection` (`0`), `quinary witness automaton` (`0`); `1207.1982` (`5` numeric noise), `state complexity star intersection` (`4` unrelated).
4. **`hexagonmath.org/api/v1/works` (6 queries, `#498`):** `1207.1982`, `Brzozowski`, `star of intersection`, `Kari Ng` all **`0`**; `quinary` (`1` unrelated `2610.00366`), `state complexity` (`5` unrelated: `2612.02667`, `2612.01252`, `2612.01149`, `2611.00657`).
5. **GitHub Search API (4 queries, `#632`):** `"star of intersection" state complexity`, `"Brzozowski" "quinary"`, `"state complexity" "intersection" "star"` all **`0`**; `1207.1982` (`2` unrelated ref/lua repos).
6. **Zenodo API (4 quoted queries):** `"star of intersection" AND "state complexity"`, `"quinary" AND "Brzozowski"`, `"10.1007/978-3-642-39310-5_5"` all **`0`**; `"1207.1982"` (`2` unrelated *Bracon* wasps).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 2 queries):** `11` hits each (`1207.1982v1` itself, `2206.05100v1` scanned in Gate 1, rest distinct operations/witness classes — `0` competing proofs).
8. **Web search (`search_web`, 6 queries):** Confirmed Jirásková–Okhotin (*Fund. Inform.* 2011) achieved $\frac{3}{4}2^{mn}$ using **6+ symbols** (non-universal witnesses), distinct from Brzozowski–Liu's fixed **5-letter** universal witnesses $K_m, L_n$; confirmed ISBN `978-3-642-39310-5` = *DCFS 2013* LNCS 8031; `0` prior proofs of `1207.1982`'s quinary-witness conjectures.

---

## 4. Uncovered Scope & Residual Limitations

- **OpenAlex `filter=cites:W1507816177` HTTP `429`:** Daily IP cap (resets `04:40Z`), mitigated by complete `S2` enumerations (`3/3`, `66/66`, `2/2`, all `next=None`).
- **Paywalled PDFs not read byte-for-byte:** *DCFS 2013* LNCS **8031** (`10.1007/978-3-642-39310-5_5`), *IJFCS* 2013 (`10.1142/S0129054113400133`), *LATA 2019* (`10.1007/978-3-030-13435-8_15`), `10.1016/j.tcs.2019.10.013` (Caron–Luque–Patrou 2019), and `10.1016/j.tcs.2026.115889` (Câmpeanu 2026) — titles/abstracts/metadata checked, distinct operations.
- **Scope note:** Does not settle the separate open question `(K \oplus L)^*` in `star7.tex` L962.
