# Gate 3 Novelty Receipt — `targets/mundhenk-1107.1963-ipci-impl-nc1`

- **Checked UTC:** `2026-12-14T18:34Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-1` PASS `#641`)
- **Verdict:** **PASS** — no competing proof establishing $\mathsf{NC}^1$-completeness of $\mathrm{FE}(\mathrm{IPC}_i^C)$ and $\mathrm{FE}(\mathrm{KC}_i^C)$ for every fixed $i \ge 0$ and every disjunction-free $C$ with $\{\Rightarrow\} \subseteq C \subseteq \{\bot, \wedge, \Rightarrow\}$ ($i \ge 1$ if $\bot \notin C$) (`Mundhenk & Weiss, arXiv:1107.1963v3 / LMCS 8(2:3):1–25, 2012`, `DOI:10.2168/lmcs-8(2:3)2012`, §5 L52–60) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "1107\.1963|ipci|IPC_i|KC_i|lmcs-8\(2:3\)" RESULTS.md` -> hits only on sibling Report `#410` `mundhenk-1107.1963-bpl0-k40-impl` (`BPL_0^=>` / `K4_0^->` $\mathsf{P}$-completeness, orthogonal).
   - `targets/` holds `mundhenk-1107.1963-ipci-impl-nc1`, `mundhenk-1107.1963-bpl0-k40-impl`, and `mundhenk-1107.1963-s42-s4-impl` (distinct).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `926` files):**
   - `"ipci-impl" "IPC_i" "KC_i" "1107.1963" "lmcs-8(2:3)2012"` -> **`0` lines across `0/926` files**.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1107.1963"`, `"IPC_i"`, `"KC_i implication"`, `"Diego intuitionistic model checking"` -> `counts={}` on all 4.
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"IPC_i" "NC^1"' --limit 10` -> `0` hits.
   - `gh search code '"FE(IPC"' --limit 10` -> `0` hits.
   - `gh search issues "IPC_i" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `(all:"IPC" OR all:"KC" OR all:"intuitionistic") AND all:"model checking" AND (all:"NC^1" OR all:"NC1" OR all:"implication" OR all:"Diego")` -> `total_results=4`: `2505.10700v2` (InqLTL team semantics), `1206.4564v1` (Lohmann PhD thesis, modal dependence logic), `1107.1963v3` (source itself, unchanged since 2012-04-25), `1012.3828v3` (`IPC_1` `AC^1`-complete, 2010–2011). Zero post-2012 resolutions of `IPC_i^=>` / `KC_i^=>` for $i > 1$.
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/doi:10.2168/lmcs-8(2:3)2012`):**
   - Count still **`1`** (unchanged since Gate 2: `doi:10.1016/j.ipl.2015.01.003`, Magirius–Mundhenk–Palenta 2015, primal logic with disjunction — orthogonal).
7. **Live Web Search (`google_search`):**
   - `"FE(IPC" OR "IPC_i" "KC_i" "NC^1" "implication" OR "Mundhenk"` -> `0` results.
   - `"intuitionistic" "model checking" "bounded variables" "NC^1-complete" 2012..2026` -> `0` results.

## Uncovered Scope

- Full text of `journals/eatcs/MeierMMV12` (2012 EATCS column survey published contemporaneously with LMCS 2012) not retrieved (DBLP entry only).
- `Semantic Scholar` / `OpenAlex` not re-queried (`S2` `ARXIV:1107.1963` had `4` citers at Gate 2, all 2010–2015).
- Paywalled / unindexed theses or workshop notes; no live X/Twitter access beyond web search snippets.
