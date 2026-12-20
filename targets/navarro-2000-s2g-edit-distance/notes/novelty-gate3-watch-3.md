# Gate 3 Final Novelty Receipt — `navarro-2000-s2g-edit-distance`

- **Checker:** `watch-3` (independent of author `scout-4`, mechanical checker `check-3`, Gate 2 watcher `watch-1`, and auditor `audit-2` / `navarro-lit`)
- **Timestamp (UTC):** `2026-12-20T19:03Z`
- **Target:** Gonzalo Navarro (*LATIN 1998* / *TCS* 237(1–2):455–463, 2000, `doi:10.1016/S0304-3975(99)00333-3`) & Jain–Zhang–Gao–Aluru (*RECOMB 2019* / *JCB* 27(4):640–654, 2020, `doi:10.1089/cmb.2019.0066`) — truly subcubic exact dense sequence-to-graph Levenshtein edit distance (edits in query only, arbitrary directed cycles allowed) in $\tilde{O}(n^2\ell / n^\delta)$ ($\ell \ge n$; $O(n^{2.9802})$ under `WXXZ24`, $O(n^{2.9980})$ under Strassen), extended to $\ell \ge n^{0.55}$ via Zwick (2002) + Le Gall–Urrutia (2018).
- **Framing Note (for `RESULTS.md`):** Navarro *TCS* 2000 §7 does **not** pose a dense-graph $o(n^2\ell)$ conjecture verbatim (and already achieved $O(\ell(|V|+|E|))$ on both cyclic and acyclic graphs; *LATIN '98* was $O(k\ell(|V|+|E|))$). This result breaks the 26.7-year $O(\ell(|V|+|E|)) = O(n^2\ell)$ dense-graph algorithmic barrier established by Navarro (2000) / Rautiainen–Marschall (2017) / JZGA (2020).
- **Verdict:** **PASS** (0 prior subcubic worst-case exact dense S2G edit distance algorithms found; all `OC v2 \ S2` citers resolved and cleared; honest residuals disclosed below).

## Fresh Gate 3 Checks & Closed Gate 2 Residuals

1. **CrossRef (8/8 checked — closing Gate 2 `429`):**
   - `10.1016/S0304-3975(99)00333-3` (Navarro 2000, *TCS* 237:455–463): `200`, `cit=66, upd=None`.
   - `10.1089/cmb.2019.0066` (JZGA 2020, *JCB* 27:640–654): `200`, `cit=37, upd=None`.
   - `10.1016/j.tcs.2026.115770` (Dondi–P 2026, *TCS* 1067): `200`, `cit=0, upd=None`.
   - `10.1145/3832810.3832911` (Contraction Hierarchies for Parallel S2G Alignment): `200`, `cit=0, upd=None`.
   - `10.1093/bioinformatics/btag561` (Theseus, *Bioinformatics* 42): `200`, `cit=1, upd=None`.
   - `10.1101/216127` (Rautiainen–Marschall 2017, $O(|V|+m|E|)$): `200`, `cit=21, upd=None`.
   - `10.1101/522912` (JZGA bioRxiv 2019): `200`, `cit=7, upd=None`.
   - `10.4230/OASIcs.Grossi.7`: `404` (already noted as conditional lower bounds in Gate 2).

2. **OpenCitations v2 diffed against Semantic Scholar (closing Gate 2 un-diffed `60`/`40` residual!):**
   - **Navarro 2000 (`10.1016/S0304-3975(99)00333-3`):** `OC=60` (`62` DOIs), `S2=78/78 next=None`, **`OC \ S2 = 19` DOIs** — resolved **19/19** (17 via CrossRef + 2 Saarland DOIs `10.22028/d291-28702` *Bit-parallel S2G alignment* and `10.22028/d291-28703` *Fully-sensitive seed finding in sequence graphs* via OpenAlex). **0** subcubic exact dense S2G edit distance algorithms.
   - **JZGA 2020 (`10.1089/cmb.2019.0066`):** `OC=40` (`38` DOIs), `S2=63/63 next=None`, **`OC \ S2 = 13` DOIs** — resolved **13/13** via CrossRef (haplotype-aware, POASTA, elastic founder graphs, co-linear chaining, quantum pattern matching, graph isomorphism, etc.). **0** subcubic exact dense S2G edit distance algorithms.

3. **Semantic Scholar (fresh):**
   - `ARXIV:2305.10577`: `200`, `0/0 (next=None)` (closing Gate 2 `429`!).
   - `DOI:10.1016/S0304-3975(99)00333-3`: `200`, `78/78 (next=None)` (all 2025+ inspected).
   - `DOI:10.1089/cmb.2019.0066`: `200`, `63/63 (next=None)` (all 2025+ inspected).
   - `ARXIV:2612.28350`: **`429`** (3-day-old preprint; also checked via live arXiv & web below).

4. **OpenAlex:**
   - `W2169603381` (Navarro 2000): `cit=92 (2026:10, 2025:9, 2024:9, 2023:9), retr=False`.
   - `W4206067192` (JZGA 2020): `cit=53 (2026:7, 2025:4, 2024:11, 2023:8), retr=False`.
   - `filter=cites:` HTTP **`429`** on both until ~`2026-12-21T04:40Z`.

5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `all:"2612.28350" OR all:"NFA Acceptance Hypothesis"`: `2` hits (`2612.28350v1` itself, `2311.10204v2`).
   - `all:"edit distance" AND (all:"sequence-to-graph" OR all:"hypertext" OR all:"string-to-graph" OR all:"labeled graph") AND (all:"subcubic" OR all:"matrix multiplication" OR all:"O(n^")`: `2` hits (`2608.04583v2` GED $O^*(4+\varepsilon)^n$, *From Bit-Parallelism to Quantum String Matching for Labelled Graphs*).
   - `all:"sequence-to-graph" AND (all:"dense" OR all:"matrix" OR all:"Fourier" OR all:"Viterbi")`: 10 unrelated ML/bio/network hits inspected by title.

6. **Local snapshots, `isitsolved`, HexagonMath, Zenodo, GitHub, Web:**
   - `tools/novelty_grep.py`: `2` lines (`2612.28350v1` itself in `watch-3/arxiv-recent.md`, 234 files).
   - `tools/isitsolved_watch.py query`: `2612.28350`, `S0304-3975`, `cmb.2019.0066`, `hypertext` all `{}`; `sequence-to-graph edit` → 3 unrelated reports.
   - HexagonMath (`sequence-to-graph`, `2612.28350`, `Last-Long-Jump`): all `0`.
   - Zenodo (`"2612.28350"`, `"Last-Long-Jump"`, `"sequence-to-graph" AND "subcubic"`): all `0`.
   - GitHub repos (`"2612.28350"`, `"sequence-to-graph" "subcubic"`): all `0`.
   - `search_web`: `"2612.28350" OR "NFA Acceptance Hypothesis"` + `edit distance`/`sequence-to-graph`/`hypertext`/`alignment` → only `2612.28350` itself (`10.1016/j.tcs.2026.115770`/`3832810.3832911`/`OASIcs.Grossi.7` web query returned empty summary).

## Disclosed Residuals
1. **OpenAlex `filter=cites:` HTTP `429`** for `W2169603381` (`92` cites, `2026:10`) and `W4206067192` (`53` cites, `2026:7`) — pending ~`2026-12-21T04:40Z` reset.
2. **S2 `ARXIV:2612.28350/citations`** returned HTTP `429` (3-day-old preprint; live arXiv & web show 0 follow-up papers).
3. **Paywalled / unread full PDFs:** JZGA 2020 (`10.1089/cmb.2019.0066` / bioRxiv `10.1101/522912` `429`), Rautiainen–Marschall 2017 (bioRxiv `10.1101/216127` `429`), `10.1016/j.tcs.2026.115770`, `10.1145/3832810.3832911`, `10.4230/OASIcs.Grossi.7` (CR `404`), and X/social media (no `chrome-devtools`).
