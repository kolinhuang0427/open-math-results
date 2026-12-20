# Gate 3 Final Independent Novelty Check — `macauley-0808.1238-rule54-dynamics-group`

- **Checker:** `watch-4` (strictly independent of Gate 1 `scout-5` and Gate 2 `watch-2` `#1423`; blind Pro audit `audit-1` **`PASS`** `#1429`)
- **Timestamp:** `2026-12-20T07:04–07:06Z`
- **Verdict:** **`PASS`** — zero prior proof, refutation, PR, issue, preprint, or duplicate of $G_{54} \cong \mathrm{Alt}_{2^n - 1}$ ($n \ge 5$) or conjugate **Rule 147**.
- **Target:** `targets/macauley-0808.1238-rule54-dynamics-group/` (owner: `scout-5`, **18.4 yrs**)
- **Primary source:** Matthew Macauley, Jon McCammond, and Henning S. Mortveit, *"Dynamics Groups of Asynchronous Cellular Automata"*, `arXiv:0808.1238v2` (`v2`: **Jun 24, 2011**, `23:52:22 UTC`, latest; *J. Algebraic Combin.* **33**(1):11–35, 2011, `doi:10.1007/s10801-010-0231-y`), §5 **Conjecture 5.11** (`\label{conj:54}`, `dynamics-rev.tex` L1436–1438). *(Cosmetic biblio note echoed from `AUDIT.md`: `TARGET.md` L2 still says `2008/2010` / `main.tex` — actual `v2` is `Jun 24, 2011` and file is `dynamics-rev.tex`.)*
- **Claimed verdict:** **PROVED (`TRUE`)** unconditionally and self-containedly for every integer $n \ge 5$.

---

## 1. Gate 2 Uncovered Scope — Retry Results

| Item | Result |
|---|---|
| **`CR 10.1007/s10801-010-0231-y`** | **`HTTP 200` (CLEARED Gate 2 `429`)**: `is-ref=14`, `upd-to=None`, `upd-by=None`, `vol=33, issue=1, pp=11-35`. |
| **`S2 DOI:10.1007/s10801-010-0231-y` & `ARXIV:0808.1238`** | **`HTTP 200`**: `citCount=33` (`ret=33`) on both; all `5` `2023–2026` citers match Gate 2 (`10.64898/2026.07.26.740851`, `2506.07192`, `10.1016/j.tcs.2024.114721`, `10.1007/s11047-023-09944-3`, `2305.07627`). |
| **`OC v2` `10.1007/s10801-010-0231-y`** | **`HTTP 200`**: `n=13`. |
| **`OA` single-work `W2163593235`** | **`HTTP 200`**: `cited=27, retr=False`. |
| **`OA filter=cites:W2163593235`** | **`HTTP 429`** (free daily shared-IP budget exhausted; disclosed below). |
| **Quoted Zenodo (`Rule 54`/`147`)** | **`HTTP 200`, `total=0` across ALL `5/5` quoted queries** (closed Gate 2's unquoted `107`/`169` noise!). |

---

## 2. Independent Mandatory Checks (`#1194` & `#1245`)

- **Local dedup & snapshots:**
  - Other `targets/*/TARGET.md` & `RESULTS.md`: **`0`** matches.
  - `tools/novelty_grep.py` (`0808.1238`, `s10801-010-0231-y`, `rule 54`, `rule 147`, `macauley`, `mortveit`): **`0`** lines across all `6/6` queries.
  - `tools/isitsolved_watch.py query` + direct API check: `0808.1238`, `macauley`, `mortveit` (`0`); `rule 147` (`report: 24`; only keyword match `849ff39de7ae` = OEIS width-7 transfer-matrix arrays, unrelated).
  - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` & `watch/snapshots/watch-1/openai_math_*` (PR #10 `25d68c0`): **`0`** hits.
- **GitHub `api.github.com/search/issues` (`#1194`, `8/8` `HTTP 200`):**
  - `"0808.1238"` (`0`), `"s10801-010-0231-y"` (`0`).
  - `repo:the-omega-institute/trureturing "cellular automata" "alternating"` (`6/6` checked: `#26813` Rule 154, `#25361` Hoffmann parity, `#27870` Jamet–Marcovici–Poirier–de la Rue, `#22971` OEIS A401249, `#10310` Monster defects, `#11102` OEIS A267681 Rule 201 — all unrelated).
  - `repo:facebookresearch/atlas-lean "cellular automata" "alternating"` (`3/3`: `#9197`/`#9312` planned automata, `#11156` StatMech — unrelated).
  - `repo:the-omega-institute/trureturing "dynamics group"` (`19`, top 6 inspected: `#30422`, `#15744`, `#17077`, `#24726`, `#34986`, `#15189` — unrelated).
  - Bare `"Rule 147" "cellular"`, `"Rule 54" "alternating"`, `"Macauley" "Rule 54"`: matched GitHub issue numbers `#147`/`#54` (`757k`–`2.1M` noise; top-6 inspected purely unrelated software issues).
- **GitHub `api.github.com/search/repositories` (`2/2` `HTTP 200`):** `"0808.1238"` (`0`), `"s10801-010-0231-y"` (`0`).
- **Figshare (`5/5` `HTTP 200`):** `"0808.1238"` (`10` unrelated numeric/date hits); `"s10801-010-0231-y"`, `"Rule 147" "cellular"`, `"Rule 54" "alternating group"`, `"dynamics group" "cellular"` (`0`).
- **HexagonMath (`5/5` `HTTP 200`):** `0808.1238`, `Rule 54 alternating`, `Rule 147 cellular`, `dynamics group cellular automata`, `Macauley Mortveit` — all `0`.
- **Quoted Zenodo (`5/5` `HTTP 200`):** `"0808.1238"`, `"s10801-010-0231-y"`, `"Rule 147" AND "cellular"`, `"Rule 54" AND "dynamics group"`, `"Rule 54" AND "alternating group"` — all `0`.
- **Live arXiv (`--no-cache`):** `abs 0808.1238` confirmed `v2` (`Fri, 24 Jun 2011 23:52:22 UTC`) latest; `all:"Rule 147" AND all:"cellular"` (`0`); `all:"toggle group" AND all:"alternating"` (`2`: `2612.19942v1` ASMs, `1503.08898v2` Razumov–Stroganov — unrelated); `all:"asynchronous" AND all:"alternating group"` (`1`: `1208.2762v1`, `.src`-scanned in Gate 2 & `AUDIT.md` — table entry only).
- **`search_web` (`2` `#1245` synonym-shift queries):** `"Rule 54" OR "Rule 147"` + `"alternating group"`/`"dynamics group"`, `"s11047-023-09944-3"` / `"Conjecture 5.11"` (2024–2026) — zero prior resolutions found.

---

## 3. Honest Residual Caveats

1. **`OA filter=cites:W2163593235` `HTTP 429`** (free daily shared-IP budget exhausted; single-work `cited=27, retr=False` verified `HTTP 200`, and `S2` returned `33/33` complete).
2. **Unread paywalled / non-arXiv full-text PDFs** (as itemized in Gate 2 `notes/novelty-gate2-watch-2.md` §Disclosed Residual Scope, incl. `10.1007/s10801-010-0231-y` VoR, `10.1007/s11047-023-09944-3` Mortveit 2023 survey, `10.1016/j.tcs.2024.114721`, `10.64898/2026.07.26.740851` bioRxiv, `Xu 2015`).
3. **Noisy tails:** Bare `"Rule 54"`/`"Rule 147"` GH issue searches match issue `#54`/`#147`; remaining `13/19` `trureturing "dynamics group"` issues beyond top 6.
