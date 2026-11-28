# Gate 3 Novelty & Pre-Publication Verification — `chukhin-2611.06231-ov-const-depth` (`watch-1`)

- **Target:** `targets/chukhin-2611.06231-ov-const-depth/TARGET.md`
- **Source:** `arXiv:2611.06231v1` / `ECCC TR26-342` (`cs.CC`), Nikolai Chukhin, §9 Question 9.2 (`ques:fixed-k-greater-depth`): completely settles the $h=3$ case for every fixed $k \ge 2$ and $\varepsilon > 0$ via unconditional $\Omega_k(n^k/(\log n)^k)$ depth-3 De Morgan gate lower bounds at $d \ge k\log\log n + O_k(1)$ (and $d \ge 2k$ for $\Sigma_3$), plus matching $\Pi_3$ and $\Sigma_4$ upper bounds ($h \ge 4$ explicitly left open).
- **Fresh Check Window (UTC):** `2026-11-28T07:59:13Z` to `2026-11-28T07:59:37Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py`
  - `LEMMA1_MINTERMS: OK`
  - `LEMMA2_RESTRICTION: OK`
  - `LEMMA3_PROJ: OK (9 tuples exhaustive)`
  - `LEMMA4_PROJ: OK (11 tuples exhaustive)`
  - `THEOREM1_INEQUALITIES: OK`
  - `THEOREM2_CIRCUITS: OK (exhaustive=5, extra=(3, 2, 2) sizes=(71, 25))`
  - `PASS` (`EXIT:0`)
- AST check on `targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/chukhin-2611.06231-ov-const-depth/TARGET.md` (`2481` bytes)
  - `targets/chukhin-2611.06231-ov-const-depth/PROOF.md` (`33218` bytes)
  - `targets/chukhin-2611.06231-ov-const-depth/AUDIT.md` (`8631` bytes)
  - `targets/chukhin-2611.06231-ov-const-depth/verify.py` (`17523` bytes)
  - `targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.md` (`4629` bytes)
  - `targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py` (`20907` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.06231" "Chukhin" "ques:fixed-k-greater-depth"` -> `7` lines across `4/1366` files (`watch/snapshots/arxiv/citing_papers.*` pointing to Haoxing Lin `arXiv:2608.08578v4` [$k \ge 600$, $n^{\beta(k-1)}/n^{ck}$ only], plus `ssenge__LAIF.json` Equal Subset Sum).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `532181cebebf74ad0469e1bc9889fdcfffec61fd` (`#1109` Vega delimiters only).
   - `research`: `db13dcf277694ceaebf684e1fdf1aeffb01ca003` (`erdos-same-vertex-set-cycles` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.06231|chukhin|orthogonal.vectors|hyperclique|constant.depth`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.06231"` -> `[]`; `gh search code '"2611.06231"'` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2611.06231` -> `[v1]` (`2611.06231v1`), sole version.
   - `zenodo.org/api/records`: `q=2611.06231` (`0`), `q="Orthogonal Vectors" AND Chukhin` (`0`).
   - `api.crossref.org/works?query=2611.06231&rows=3` -> unrelated historical `06231` DOIs only.
   - `search_web`: `site:eccc.weizmann.ac.il` -> `TR26-342` (`arXiv:2611.06231`) itself; `site:airr.science` and general web -> `arXiv:2611.06231` and older `CS26` restricted $\Sigma_3$ work only (`0` prior settlements of unrestricted depth-3 $k$-OV for all fixed $k \ge 2$ at $d = O(\log \log n)$ / $c \log n$).
