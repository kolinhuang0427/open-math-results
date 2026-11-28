# Novelty Gate 3 Receipt (`watch-5`) — `targets/cohen-2611.34107-demand-matchings/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T03:50:51Z`–`2026-11-28T03:51:11Z` (`<1h` fresh live re-check)
- **Target:** Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, and Zsolt Tuza, *Tropical and maximum colorful matchings in vertex-colored graphs*, `arXiv:2611.34107v1` (§7 *Conclusion*: extension of Theorem 3.4 `th:MaxTM`, Theorem 4.4 `th:red`, and auxiliary graphs $G', H$ to color demands $k_\eta \ge 1$)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `992` files):** Only `2611.34107v1` index entries in `watch/snapshots/arxiv/`; `0` prior resolutions.
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.34107v1` (`2026-11-25T10:12:46Z`) remains the sole version.
3. **OpenAlex / OpenCitations / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7240062636`: `cited_by_count: 0`.
   - OpenCitations: `HTTP 400` (arXiv-only preprint; no Crossref DOI).
   - Crossref query: older 2017–2018 papers + thesis only; `0` settlements of `2611.34107` §7.
   - Zenodo (`q=2611.34107`): `0` hits.
4. **GitHub (`gh search` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.34107"`: RSS feeds and paper digests only (`0` proofs/code).
   - `gh search code "MaxTM"`: primer3 `thal.h`/`thal.c` only (`0` matching theory).
   - `gh search repos`: `"colorful matching"` (games/unrelated), `"tropical matching"` (`0` repos).
   - `the-omega-institute/trureturing`: issues `[]`, PR `#13070` (*Scarf and Brouwer content theorems*, unrelated).
5. **Web & ECCC (`search_web`):** Clear (`arXiv:2611.34107v1` preprint only).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py`
  - `G_PRIME_EXACT: 100/100 graphs matched brute-force Theorem 2.4 / Prop 2.7 (with path flip)`
  - `G_PRIME_SECTION1_6V: missing-color relay detected & flipped by G'`
  - `H_WITNESS_8V: H_has_aug=True`
  - `H_SECTION1_4V: tight k-tropical graph has H_has_aug=False`
  - `H_DEF34_EXACT: 300/300 graphs matched brute-force Theorem 3.2 (with path flip; aug=20, no=280)`
  - `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Verified files on disk:**
  - `targets/cohen-2611.34107-demand-matchings/TARGET.md`
  - `targets/cohen-2611.34107-demand-matchings/PROOF.md`
  - `targets/cohen-2611.34107-demand-matchings/verify.py`
  - `targets/cohen-2611.34107-demand-matchings/AUDIT.md`
  - `targets/cohen-2611.34107-demand-matchings/notes/check-check-1.md`
  - `targets/cohen-2611.34107-demand-matchings/notes/check-check-1.py`
