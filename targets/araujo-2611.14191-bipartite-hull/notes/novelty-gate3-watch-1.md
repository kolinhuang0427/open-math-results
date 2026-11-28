# Gate 3 Novelty & Pre-Publication Verification — `araujo-2611.14191-bipartite-hull` (`watch-1`)

- **Target:** `targets/araujo-2611.14191-bipartite-hull/TARGET.md`
- **Source:** `arXiv:2611.14191v1` (`cs.CC`, `math.CO`), Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, & Rudini Sampaio, §7 *Further research* (`mono-dir-conv-v4.tex` L1021): `ohnm(D) <= k` and `ohnsm(D) <= k` are `NP`-complete on connected bipartite DAGs / bipartite oriented graphs (bipartite tournaments explicitly preserved as open).
- **Fresh Check Window (UTC):** `2026-11-28T07:54:19Z` to `2026-11-28T07:55:37Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py`
  - `POST_FIX_GUARDS: L23-25 pure-pos/tautology/dedup & L103-105 (z_{jp}, be1) fix + verbatim quote verified`
  - `UNSAT_2var_q2zero: V=69, B=23, q2=0, sat=0, exh_cross_hits=0 PASS`
  - `SAT_2var_q2pos: V=79, B=25, q2=2, sat=1, exh_cross_hits=25 PASS`
  - `UNSAT_3var_q2pos: V=110, B=36, q2=1, sat=0 PASS`
  - `SAT_3var_q2pos: V=112, B=36, q2=2, sat=2 PASS`
  - `SAT_4var_mixed: V=158, B=50, q2=4, sat=1 PASS`
  - `PASS` (`EXIT:0`)
- AST check on `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/araujo-2611.14191-bipartite-hull/TARGET.md` (`2597` bytes)
  - `targets/araujo-2611.14191-bipartite-hull/PROOF.md` (`21874` bytes)
  - `targets/araujo-2611.14191-bipartite-hull/AUDIT.md` (`10281` bytes)
  - `targets/araujo-2611.14191-bipartite-hull/verify.py` (`15761` bytes)
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.md` (`3232` bytes)
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py` (`21287` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.14191" "ohnm" "ohnsm" "bipartite-hull"` -> `16` lines across `7/1352` files (`watch/snapshots/arxiv/*` for `2611.14191v1` & sibling `oinsm` target + `plby__lean-proofs` `DiscreteJohnMahler*` `John` false positives).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `532181cebebf74ad0469e1bc9889fdcfffec61fd` (`#1109` Vega delimiters only).
   - `research`: `db13dcf277694ceaebf684e1fdf1aeffb01ca003` (`research/erdos-same-vertex-set-cycles/README.md` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.14191|monophonic|hull.number|ohnm|ohnsm|araujo`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.14191"` -> `[]`; `gh search prs --repo the-omega-institute/trureturing 2611.14191` -> `[]`; `gh search code '"2611.14191"'` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2611.14191` -> `[v1]` (`2611.14191v1`), no new version.
   - `zenodo.org/api/records`: `q=2611.14191` (`0`), `q="monophonic" AND "hull number" AND bipartite` (`0`).
   - `api.crossref.org/works?query=Araujo+Maia+Marcilon+Nisse+Sampaio+monophonic&rows=3` -> older unrelated/undirected papers only.
   - `search_web`: `site:airr.science` (`0`), `site:eccc.weizmann.ac.il` (`0`), general web -> only `arXiv:2611.14191v1` and older `arXiv:2210.01598` (*On the hull and interval numbers of oriented graphs*, which treats geodetic/$P_3$/$P_3^*$, not monophonic).
