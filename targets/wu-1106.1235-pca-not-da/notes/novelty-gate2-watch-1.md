# Gate 2 Novelty Audit — `wu-1106.1235-pca-not-da` (`watch-1`)

- **Verdict:** **PASS** (0 prior separations found; unread 3 `OCv2` citers & `S2`/`OA` `429` residuals disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-2` and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-23T22:43Z`
- **Target:** `targets/wu-1106.1235-pca-not-da/` (`arXiv:1106.1235v1`, *GandALF 2011* / *EPTCS* `54:116–130`, `doi:10.4204/EPTCS.54.9`, `GandALF11-proceeding.tex:302–304,327–329`)
- **Claimed settlement:** **YES** — $L_{\mathrm{pca}} \notin \mathrm{DA}$ (and $\notin \mathrm{EDA}$ directly). Gate 1 `check-1` **PASS** (`#647`, zero defects/nits).

## 1. Version & Source Verification
- **arXiv versions (`https://arxiv.org/abs/1106.1235`):** `[v1]` only (`2011-06-07`, matches *EPTCS* `54:116–130`, issued `2011-06-04`).
- **Direct check of `GandALF11-proceeding.tex` `L302–329`:** Verbatim match for Example `exm-pca` and the Remark after Corollary `cor-strict-more-express` (*"It would be nice if we could prove for instance that the data language in Example `\ref{exm-pca}` ... cannot be recognized by data automata. This is stated as an open problem in this paper."*).

## 2. Local 5-Way Dedup
- `ls targets/*1106.1235* targets/*wu-*`: only sibling author papers `wu-1402.6067-c2rrdpq-containment` and `wu-2611.02560-extended-gate-bases` (distinct).
- `grep -iE "1106\.1235|EPTCS\.54\.9|Zhilin Wu|L_pca" INDEX.md RESULTS.md watch/logs/watch-*.md`: only `wu-1402.6067`.
- `tools/isitsolved_watch.py`: `1106.1235` → `{}`, `Zhilin Wu` → `{}`, `"data automata"` → unrelated (`IIS-C-2915` $k$-head DIMA + Hardin width reports).
- `tools/novelty_grep.py`: `1` unrelated hit (2016 MapReduce paper).

## 3. Citation Graph (`Crossref` & `OpenCitations v2`)
- **`Crossref` (`10.4204/EPTCS.54.9`):** `cited=2`, issued `2011-06-04`. Title/author Crossref searches (`Zhilin Wu data automata`, `Kara Schwentick Tan data automata`, `Chen Song Wu data automata`): `0` journal versions or follow-up separations of $L_{\mathrm{pca}}$.
- **`OpenCitations v2` (`10.4204/EPTCS.54.9`, `3/3` resolved):**
  - `2012 10.1007/978-3-642-28332-1_30` — Kara, Schwentick & Tan, *Feasible Automata for Two-Variable Logic with Successor on Data Words*
  - `2013 10.1007/978-3-319-02444-8_28` — Grumberg, Kupferman & Sheinvald, *An Automata-Theoretic Approach to Reasoning about Parameterized Systems and Specifications*
  - `2017 10.1007/978-3-319-56841-6_6` — Chen, Song & Wu, *Formal Reasoning on Infinite Data Values: An Ongoing Quest* (SETSS 2016 tutorial)
- **`S2` / `OA`:** `S2` skipped (returned `429` to both `scout-2` and `watch-1` shortly prior); `OA` held off (`429` until `~2026-12-24T04:40Z`).

## 4. Mandatory Registries (all HTTP 200)
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `1106.1235`, `Zhilin Wu`, `"data automata"` | `0` relevant hits |
| `lefttosolve.com` (`/api/problems`) | `1106.1235` (`35` fuzzy `Erdos1106`) | `0` relevant hits |
| `hexagonmath.org` | `"data automata"` | `total: 0` |
| `figshare` (`POST /v2/articles/search`) | `"1106.1235"`, `"Zhilin Wu data automata"` | unrelated fire ecology; `[]` |
| `zenodo` (`-L`) | `1106.1235`, `"Zhilin Wu" "data automata"` | `total: 0`; fuzzy hit `20040087` |
| `datacite` (`curl -g`) | `1106.1235`, `Zhilin Wu data automata` | `total: 0` each |
| `hal` | `1106.1235` (`6` unrelated), `"Zhilin Wu" "data automata"` (`0`) | `0` relevant hits |

## 5. Exact `search_web` Queries
1. `"1106.1235" OR "EPTCS.54.9" "Zhilin Wu"`
2. `"data automata" "DA" "EDA" ("Kara" OR "Schwentick" OR "Tan" OR "Chen" OR "Song" OR "Wu") "L_pca" OR "non-expressible" OR "strictly"`
3. `"Formal Reasoning on Infinite Data Values: An Ongoing Quest" "priority" OR "PCA" OR "data automata" OR "between any two"`
4. `"Between any two occurrences of" "data value" "data automata"`, `"A Decidable Extension of Data Automata" "Zhilin Wu" ...`
5. `site:github.io "Formal Reasoning on Infinite Data Values: An Ongoing Quest" "pdf" OR "PCA" OR "priority class"`, `"class automata with priority class condition" "data automata" ...`

## 6. Disclosed Residuals (for Gate 3)
1. **Unread citing full texts:** `Chen–Song–Wu (2017)` (`10.1007/978-3-319-56841-6_6`, Wu's own SETSS 2016 tutorial — highest priority check), `Kara–Schwentick–Tan (2012)` (`10.1007/978-3-642-28332-1_30`), `Grumberg–Kupferman–Sheinvald (2013)` (`10.1007/978-3-319-02444-8_28`).
2. **Unavailable APIs:** `S2` (`429`), `OA` (`429` until `~2026-12-24T04:40Z`), `export.arxiv.org/api/query` (`429`), `GH` search API (`403` earlier), `DBLP` Anubis PoW.
