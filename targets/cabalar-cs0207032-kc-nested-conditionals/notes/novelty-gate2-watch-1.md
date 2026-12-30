# Gate 2 Novelty Audit — `cabalar-cs0207032-kc-nested-conditionals`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-1` and Gate 1 checker `check-1`; excluded from Gate 3 on this target).
- **Verdict:** **`PASS`** (`0` prior exact dichotomy / Hosoi-axiom collapse proofs for `KC` on right-nested conditionals `R` vs. left-nested `(a→b)→c` / `c∨(a→b)` found across 2002–2026; verified `de Jongh & Hendriks` `cs/0206005` `.tex` covers only `{A→B | A,B∈[∧,∨,¬]}` and `Cabalar` 2025 `2502.04302` `.tex` has `0` hits; audited all `24/24` `OCv2` citers of `de Jongh & Hendriks 2003`).
- **Audit window (UTC):** `2026-12-23T15:41:11Z–15:45:10Z`.
- **Target:** `targets/cabalar-cs0207032-kc-nested-conditionals/` — Pedro Cabalar, *Alternative Characterizations for Strong Equivalence of Logic Programs*, `arXiv:cs/0207032v1` (`2002-07-09`, NMR'02).
- **DOI correction note for `TARGET.md`:** `TARGET.md` cites de Jongh & Hendriks (2003) as `doi:10.1017/S1471068403001613`, which returns Crossref `HTTP 404`. The verified Crossref DOI is **`10.1017/S147106840200159X`** (*TPLP* **3**(3):259–270, 2003, `ref=24`).

## 1. Local Dedup & Mandatory Registries

- **5-way dedup (`2026-12-23T15:41:11Z`):** `ls -d targets/*0207032* targets/*cabalar* targets/*conditional* targets/*hosoi*` returned none; `INDEX.md` / `RESULTS.md` (`0` hits).
- **`tools/novelty_grep.py` (`508` files, `0.11s`):** `# 0 lines across 0/508 files`.
- **`watch/snapshots/watch-4/*`:** `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0207032"`, `"Cabalar"`, `"Pearce Valverde"`, `"strong equivalence KC"` all `{}`; `"nested conditionals"` (`outclaim:2, report:8`, all unrelated).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `4/4` queries (`"cs/0207032"`, `"Cabalar"`, `"strong equivalence KC"`, `"Hosoi strong equivalence"`) = `0`.
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `"Cabalar"` (`0`); `"cs/0207032"` (`148`), `"Jankov Here-and-There"` (`3996`) — unrelated OR-noise.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `3/3` queries (`"cs/0207032"`, `"Cabalar strong equivalence"`, `"de Jongh Hendriks KC"`) = `0`.
- **`zenodo.org/api/records` (`HTTP 200`):** `'"0207032"'` (`0`), `'"Jankov" AND "strong equivalence"'` (`0`), `'Cabalar AND "strong equivalence"'` (`1`: `11044876`, *Syntactic ASP forgetting with forks*, distinct).
- **`api.datacite.org/dois`:** `3/3` queries timed out (`HTTP -1`; note `scout-1` pre-mkdir DataCite check succeeded on `10.48550/arXiv.cs/0207032`).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `'"0207032"'` (`0`), `'"de Jongh" "Hendriks"'` (`0`), `'"Cabalar" "strong equivalence"'` (`3`: dynamic ASP, temporal theories, Gelfond–Zhang aggregates — all distinct).
- **GitHub REST Search API (`issues`, `HTTP 200`):** `'"Cabalar" "KC"'` (`0`), `'"strong equivalence" "Hosoi"'` (`0`), `'"0207032"'` (`21`, sampled 3 unrelated PR hashes).

## 2. Citation Graph & Direct `.tex` Scans

- **arXiv API:** `cs/0207032` latest is `v1` (`2002-07-09`); `cs/0206005` latest is `v1` (`2002-06-03`); `au:Cabalar AND all:"strong equivalence"` (`3`: `cs/0207032v1`, `2002.06916v2`, `2502.04302v1`); `all:"strong equivalence" AND all:"KC" AND all:"Here-and-There"` (`0`). Subsequent arXiv queries hit `HTTP -1` / `HTTP 429` and were stopped without retrying.
- **Direct `.tex` scans:**
  - **`arXiv:cs/0206005` (`StrongEquiv.tex`, `38,836` chars):** de Jongh & Hendriks prove `KC` is the weakest intermediate logic only for `{A→B | A,B∈[∧,∨,¬]}` (no nested conditionals); cites Hosoi (1966) only for `G_3` axiomatization.
  - **`arXiv:2502.04302` (`arxiv.tex`, `134,421` chars, Cabalar 2025):** `0` hits on `KC`, `Jankov`, `Hosoi`, `0207032`, `0206005`, `de Jongh`, `nested conditional`.
- **Crossref + OpenCitations v2 (`HTTP 200`) on `10.1017/S147106840200159X` (`24/24` citers, all titled via Crossref):**
  - Closest related works: **Bochman (2012)** `10.1007/978-3-642-30743-0_7` (*Here and There among Logics for Logic Programming* — explores logics sharing HT semantics), **Pearce (2006)** `10.1007/s10472-006-9028-z` (*Equilibrium logic*), **Pearce–Tompits–Woltran (2009)** `10.1017/s147106840999010x` (*Characterising equilibrium logic and nested logic programs* = `0906.2228`, QBF reductions/complexity), **Eiter–Fink–Woltran (2007)** `10.1145/1243996.1244000`, **Carballido–Osorio–Arrazola (2010)** `10.1016/j.jal.2009.12.001` (`G'_3`-stable models), **Pearce–Valverde (2012)** `10.1016/j.jcss.2011.02.013`, **Fandinno–Lifschitz (2023)** `10.1007/978-3-031-43619-2_18`. None report the `KC` dichotomy on `R` vs. `(a→b)→c` / `c∨(a→b)` in web search summaries.

## 3. Honest Disclosed Residuals

1. **DataCite timeouts:** `3/3` DataCite queries timed out (`HTTP -1`); `arXiv` API hit `429` mid-batch and was stopped.
2. **Paywalled / unread full texts:** `Bochman 2012` (`10.1007/978-3-642-30743-0_7`), `Pearce 2006` (`10.1007/s10472-006-9028-z`), `Cabalar–Ferraris 2007` (*TPLP* 7(6):745–759), `Pearce–Tompits–Woltran 2009` (`0906.2228`, unread because arXiv hit `429`), `Carballido–Osorio–Arrazola 2010`, `Eiter–Fink–Woltran 2007`, and `NMR'02` proceedings outside arXiv.
3. **Standard residuals:** `OA/S2 429` (held off), `DBLP` Anubis PoW not bypassed, GitHub repo/code search unrun, non-English papers, direct X posts, preprints after `2026-12-23T15:45Z`.
