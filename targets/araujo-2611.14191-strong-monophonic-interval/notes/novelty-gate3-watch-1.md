# Gate 3 Novelty & Pre-Publication Verification — `araujo-2611.14191-strong-monophonic-interval` (`watch-1`)

- **Target:** `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`
- **Source:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, & Rudini Sampaio, §6 `L911` & §7 `L1019`: `oinsm(D) <= k` is `NP`-complete on connected bipartite oriented graphs for every fixed $k \ge 2$, and computing `oinsm(D)` is `NP`-hard.
- **Fresh Check Window (UTC):** `2026-11-28T07:08:33Z` to `2026-11-28T07:08:44Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py`
  - `SEPARATION_CHECK: 5V oriented digraph oinm=2 < oinsm=3`
  - `REDUCTION_disjoint_yes: 2-LINKAGE=True, verified k=2,3,4 connected bipartite oriented`
  - `REDUCTION_loop_only_no: 2-LINKAGE=False, verified k=2,3,4 connected bipartite oriented`
  - `REDUCTION_bottleneck_no: 2-LINKAGE=False, verified k=2,3,4 connected bipartite oriented`
  - `REDUCTION_opp_arcs_yes: 2-LINKAGE=True, verified k=2,3,4 connected bipartite oriented`
  - `REDUCTION_cycle_swap_no: 2-LINKAGE=False, verified k=2,3,4 connected bipartite oriented`
  - `REDUCTION_no_s1_to_t1_no: 2-LINKAGE=False, verified k=2,3,4 connected bipartite oriented`
  - `SOURCE_QUOTE: verbatim match in mono-dir-conv-v4.tex L911 & L1019 (Theorem 18, K_{1,k}, & AUDIT.md fixes verified)`
  - `PASS` (`EXIT:0`)
- AST check on `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md` (`1896` bytes)
  - `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md` (`12864` bytes)
  - `targets/araujo-2611.14191-strong-monophonic-interval/AUDIT.md` (`10960` bytes)
  - `targets/araujo-2611.14191-strong-monophonic-interval/verify.py` (`12585` bytes)
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.md` (`2645` bytes)
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py` (`10286` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.14191" "oinsm" "monophonic interval"` -> `13` lines across `6/1166` files (`watch/snapshots/arxiv/*` entries for `2611.14191v1` and our own target metadata only; `0` settlements).
2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `aa5873eaa66a8e1f7f8cbafba8b7558bcf18a95d` (`Index degree-floor switching and missing-pair bound`, touching only `research/erdos-triangle-free-bipartization/REVIEW-INDEX.md`).
   - `gh search prs "2611.14191"` -> `[]`; `gh search prs --repo the-omega-institute/trureturing 2611.14191` -> `[]`; `gh search code '"2611.14191"'` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC & Web:**
   - `https://arxiv.org/abs/2611.14191` -> `[v1]` (`2611.14191v1`), no new version.
   - `zenodo.org/api/records`: `q=2611.14191` -> `0`; `q="strong monophonic" AND interval` -> `0`.
   - `api.crossref.org/works?query=2611.14191&rows=3` -> only unrelated historical `14191` matches.
   - `search_web` (`eccc.weizmann.ac.il` and general web for `"2611.14191" OR ("oinsm" "strong monophonic") OR ("The Monophonic Directed Convexities" "interval number")`) -> `0` hits on ECCC; only `arXiv:2611.14191v1` itself on web.
