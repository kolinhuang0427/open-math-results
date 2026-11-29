# Gate 2 Novelty Receipt — `cook-1208.2721-unstructured-lipschitz` (`watch-6`)

- **Checked (UTC):** `2026-11-29T04:37:11Z`
- **Watcher:** `watch-6`
- **Target:** `targets/cook-1208.2721-unstructured-lipschitz/` (`status: candidate`, `owner: scout-9`)
- **Primary Source:** Stephen A. Cook, Yuval Filmus, and Dai Tri Man Lê, *"The Complexity of the Comparator Circuit Value Problem"*, `arXiv:1208.2721v3` (`lfmmToct.tex`, §4.1 Remark after `thm:main` at line 1983; *ACM ToCT* 2014, DOI `10.1145/2635822`).
- **Claimed Resolution (`PROOF.md`):** Theorem 1 & Corollary 2 prove $\Omega\bigl(\sqrt{n/(a\log n)}\bigr)$ oracle nesting-depth lower bounds and $\mathsf{CC}(f) \not\subseteq \mathsf{NC}(f)$ for the unstructured $N$-fold iteration $F''(f) = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$ ($N \ge T$) over both weakly and strictly 1-Lipschitz functions $f\colon \{0,1\}^n \to \{0,1\}^n$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of Cook–Filmus–Lê `1208.2721v3` §4.1 Remark (line 1983, unstructured 1-Lipschitz $F''$) found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`10.1145/2635822`), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"1208.2721" "Comparator Circuit" "1-Lipschitz" "Cook-Filmus" "2635822"`
   - Hits: only `1-Lipschitz` matches in unrelated Lean repos (`OtherMindset/congress-lean`, `lluiseriksson/envy-free-cake5-certificates`, `lluiseriksson/polytope-diameter-certificates`); `0` hits on `1208.2721`, `Comparator Circuit`, `Cook-Filmus`, or `2635822`.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1208.2721 "comparator circuit" "1-Lipschitz" "Cook Filmus"` -> `counts={}` for `1208.2721`; `"comparator circuit"` returns only unrelated `VP != VNP` / $\omega = 9/4$ / Shub–Smale journal reports.
   - `lefttosolve.com/api/problems` for `comparator` (`2` unrelated), `1208.2721` (`9` unrelated), `Lipschitz` (`30` functional-analysis MO entries).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"1208.2721"'`, `'"2635822" "comparator"'`, `'"1-Lipschitz" "CC" "NC"'` -> `[]` for all 3.
4. **Crossref & OpenCitations (`10.1145/2635822`):**
   - Crossref `is-referenced-by-count: 9`; all `8` OpenCitations records checked directly (`Cavalar–Lê 2022/2023` shrinkage/PRGs, `Gonczarowski et al. 2024` matching mechanisms, `Cook–Pitassi–Robere–Rossman FOCS 2016`, `Beckmann–Rossman 2017`, `Komarath–Sarma–Sunil 2015/2018`, `IPDPS 2020`, `Turing Tumble 2019`): none addresses the unstructured 1-Lipschitz iteration problem $F''$.
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"comparator circuit" AND all:"Lipschitz"'` -> `0` entries; `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits.
   - Web search `"1208.2721" OR ("Cook" "Filmus" "comparator circuit" "1-Lipschitz" "F''") OR ("unstructured" "1-Lipschitz" "CC" "NC")` -> summarizes Cook–Filmus–Lê `1208.2721` only, with no follow-up resolving $F''$.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Cook–Filmus–Lê (`arXiv:1208.2721v3` / *ACM ToCT* 2014) Theorem `thm:main`:** Proves the $\Omega(\sqrt{n})$ oracle separation only for the structured majority-blob function $F$ (with $m\ell$-bit selector prefix), explicitly leaving the unstructured iteration $F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$ open at line 1983.
- **Gál–Robere (`ITCS 2020`) & Cavalar–Lê (`ITCS 2022` / *Algorithmica* 2023):** Circuit-size lower bounds and shrinkage/PRGs for comparator circuits in the non-relativized setting; unrelated to the relativized `CC(f)` vs `NC(f)` 1-Lipschitz oracle question.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled ACM *ToCT* PDF (`10.1145/2635822`) was not fetched directly (`arXiv:1208.2721v3` TeX `lfmmToct.tex` matches the *ToCT* 2014 version), OpenAlex/Semantic Scholar returned rate-limit `429` earlier in this session (though `TARGET.md` Gate 1 checked 22 S2 records), and unpublished manuscripts after `2026-11-29T04:37Z` are outside scope.
