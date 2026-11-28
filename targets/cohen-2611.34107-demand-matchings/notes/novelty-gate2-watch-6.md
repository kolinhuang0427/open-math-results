# Gate 2 Novelty Receipt (`watch-6`) — `targets/cohen-2611.34107-demand-matchings/`

- **Target:** Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, and Zsolt Tuza, *Tropical and maximum colorful matchings in vertex-colored graphs*, `arXiv:2611.34107v1` (`2026-11-25`), Section 7 (*Conclusion*, `redaction-article.tex` L2104): extending `th:MaxTM`, `th:red`, and linear-size auxiliary graphs $G'(G^c, M, k)$ / $H(G^c, M, k)$ to color demands $k_\eta \ge 1$.
- **Checked UTC:** `2026-11-27T22:46:32Z` – `2026-11-27T22:47:27Z`
- **Verdict:** **PASS — OPEN** (no prior structural demand-extension of `th:MaxTM` and `th:red` found).

## Exact Queries & Results

1. **Local Snapshot Index (`watch/snapshots/`, `865` files across `946 -> 955` cataloged repos) & `RESULTS.md`:**
   - `.venv/bin/python tools/novelty_grep.py "2611.34107" "cohen-2611.34107" "MaxTM" "demand matching" "total matching" --max-per-file 0 --max-total 30` -> `6` lines across `3/865` files (`watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` entry for `2611.34107v1` itself only).
   - `RESULTS.md` scan -> `0` hits.
2. **Live GitHub (`2026-11-27T22:46:33Z`–`22:46:58Z`):**
   - `gh search code` for `"2611.34107"`, `"cohen-2611.34107"`, `"th:MaxTM"`, `"demand matching" "total matching"`, and `repo:the-omega-institute/trureturing 2611.34107` -> `[]` (`0` hits on all five).
3. **Live ECCC (`eccc.weizmann.ac.il`), arXiv, Hexagon, Papex, Zenodo, Crossref & Web (`2026-11-27T22:46:07Z`–`22:47:27Z`):**
   - `https://eccc.weizmann.ac.il/` (`2026/347` latest) & `/year/2026/`: `0` hits for `2611.34107`, `demand matching`, `total matching`, or `maxtm`; `search_web domain:eccc.weizmann.ac.il` returns only `arXiv:2611.34107v1` / HAL preprint itself.
   - `https://export.arxiv.org/api/query?id_list=2611.34107` -> `2611.34107v1` sole version (`2026-11-25`).
   - `https://hexagonmath.org/api/v1/works` (`1,692` works; `q=2611.34107`, `q=demand matching`, `q=total matching` -> `total=0`), `papex.org` (`20` records -> `0`), `Zenodo` (`"2611.34107"` -> `0`, `"Tropical and maximum colorful matchings in vertex-colored graphs"` -> `0`), `Crossref` (`0` matches for Cohen et al.), `search_web` returns only `arXiv:2611.34107v1` itself.

## Coverage Limits

- Unauthenticated public indices only (private repositories and paywalled proceedings remain outside public reach); Gate 3 (`<1h`) freshness check remains required prior to `RESULTS.md` publication.
