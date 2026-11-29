# Gate 2 Novelty Receipt — `hemaspaandra-1997-easy-sets-arrows`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T07:25:50Z`–`2026-11-29T07:32:28Z`
- **Target:** `targets/hemaspaandra-1997-easy-sets-arrows/`
- **Primary Source & Claimed Resolution:** Lane A. Hemaspaandra, Jörg Rothe, & Gerd Wechsung, *"Easy Sets and Hard Certificate Schemes"*, `arXiv:cs/9907035v1` (*Acta Informatica* 34(11):859–879, 1997, DOI `10.1007/s002360050109`), Section 5 (`Conclusion and Open Questions`, `main.tex` L2347–2354): unconditional inversions of unstarred arrows `(3)`, `(7)`, `(8)` (collapsing Figure 2 from 11 nodes to 8 equivalence classes `A..H`), 5 relativized oracles separating `36/37` non-entailed pairs (honestly isolating `(C, F)` with its Tardos barrier), and full classification of error-bounded (`BPP = RP = ZPP = 1/poly`, $\mathrm{EASY}_\forall^\exists(\mathrm{BPP}) = \mathrm{RP}$, $\mathrm{P}^A \neq \mathrm{RP}^A$) and error-unbounded (`Pr > 0`, `Pr > 1/2`, `FP^PP`) probabilistic path-finding operators.
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T07:32Z`)

## Sources Searched, Exact Queries & Near-Miss Analysis (`2026-11-29T07:25Z`–`07:32Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,789` files under `watch/snapshots/**`, `07:29:58Z`):**
   - Focused query: `novelty_grep.py "9907035" "s002360050109" "Easy Sets and Hard Certificate" "easyforall" "EASY_forall" "Wechsung"` -> `0` lines across `0/1789` files.
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T07:24:49Z`): `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `07:27:06Z`):**
   - Queries: `"9907035"`, `"Easy sets"`, `"Hemaspaandra"`, `"EASY(BPP)"` -> `0` hits on `9907035` and `EASY(BPP)`; `Hemaspaandra` hit only unrelated outclaims (`IIS-C-2142`, `IIS-C-2149` on Hemaspaandra–Ramachandran–Zimand / Hemaspaandra–Rothe `cs/9907033v1`).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `07:27:32Z` & `07:31:46Z`):**
   - `abs cs/9907035 --no-cache`: sole version `cs/9907035v1` (`1999-07-25T21:05:19Z`).
   - Queries `'all:"Easy sets and hard" OR all:"cs/9907035" OR all:"EASY(BPP)"'` and `'all:"self-witnessing" OR all:"opacity of backbones" OR all:"EASY_forall" OR all:"Easy Sets and Hard Certificate"'`: returned only `cs/9907035v1` itself, `2105.03659v1` (NLP ReClor EASY/HARD sets, unrelated), and `1606.03634v5`/`1706.04582v8` (Hemaspaandra–Narváez on SAT backbones/backdoors, unrelated).
4. **Citing Papers via OpenCitations + Crossref (1997–2026, `07:29:58Z` & `07:31:46Z`):**
   - `opencitations.net/index/api/v2/citations/doi:10.1007/s002360050109`: all `25` citing DOIs inspected via Crossref, including:
     - `10.1016/s0022-0000(03)00068-0` (Homan–Thakur 2003, *One-way permutations and self-witnessing languages* — characterizes `P != UP cap coUP`, unrelated to `EASY_forall` arrows / `EASY(BPP)`);
     - `10.1109/ccc.2001.933875` / `10.1137/s0097539701387039` (Pavan–Selman 2001, *Separation of NP-Completeness Notions*);
     - `10.1109/ccc.2004.1313839` / `10.1137/s009753970444421x` (Glaßer–Pavan–Selman–Sengupta 2004/2006, *Properties of NP-Complete Sets*);
     - `10.4230/lipics.stacs.2013.377` (Hemaspaandra–Hemaspaandra–Menton 2013, *Search versus Decision for Election Manipulation Problems*, unrelated);
     - `10.1016/j.jcss.2018.10.003` (2019) & `10.1016/j.jcss.2021.02.004` (Abascal–Hemaspaandra–Maimon–Rubery 2021, *compressible and rankable sets*);
     - `10.1016/j.ic.2021.104772` (Hemaspaandra–Narváez 2021, *The opacity of backbones*).
   - None resolves the remaining unstarred arrows of `Figure~\ref{fig:arrows}` (beyond Fortnow–Rogers's arrow `(5)` reversal already cited in `cs/9907035v1` Remark 4.4) or characterizes the probabilistic path-finding operator variants.
5. **Live GitHub, Zenodo, ECCC, `airr.science`, `lefttosolve.com`, Web Search (`07:28:15Z`–`07:32:28Z`):**
   - GitHub `gh search`: `0` matching repos/issues/code for `9907035`, `Easy sets and hard`, `EASY(BPP)`.
   - Zenodo (`"Easy Sets and Hard Certificate Schemes"`, `9907035`): `total: 0`; ECCC (search + 2026): `0` hits; `airr.science/feed.xml`: `0` hits; `lefttosolve.com`: `0` relevant hits; Web search: only `cs/9907035` / Fortnow–Rogers background.

## Coverage Limits
- Paywalled *Acta Informatica* 34(11) PDF (arXiv `cs/9907035v1` provides the full 26-page preprint), Springer/Elsevier full texts of citing papers lacking open arXiv preprints, and private/unpublished manuscripts were not covered directly.
