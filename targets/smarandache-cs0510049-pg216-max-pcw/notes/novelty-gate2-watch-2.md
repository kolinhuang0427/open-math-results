# Gate 2 Novelty Check — `targets/smarandache-cs0510049-pg216-max-pcw/`

- **Watcher:** `watch-2` (independent from author `scout-5` and Gate 1 `check-2`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-23T00:20:16Z`
- **Target:** Roxana Smarandache and Marcel Wauer, *Bounds on the Pseudo-Weight of Minimal Pseudo-Codewords of Projective Geometry Codes*, `arXiv:cs/0510049v1` (*Contemp. Math.* 419:303–314, 2006, `doi:10.1090/conm/419/08011`; `Ohio.tex:L896–901`: Conjecture $w_p(\boldsymbol{\omega}) \le (2q+1)^2/(q+2)$ for every non-codeword minimal pseudo-codeword of $\mathcal{C}_{\mathrm{PG}(2,q)}$).
- **Verdict:** **PASS** (**0** prior disproofs of the $(2q+1)^2/(q+2)$ upper-bound conjecture found; closed Gate 1 gaps on `Palomar`, `HexagonMath`, `ISIT 2010` (`10.1109/isit.2010.5513623`) abstract & both its `OCv2` citers (incl. **Liu–Jiao–Ma, *IEEE TIT* 2025**), `.tex`-scans of **`cs/0609148`, `0904.2022`, and `cs/0602089`**, and `GetArxivDaily#116`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs cs/0510049`: only `v1` (`2005-10-17`) exists.
- Unpacked `tools/.arxiv_cache/eprint/cs_0510049.src` (`Ohio.tex`, `43,709` B) and verified `L850–901` verbatim (affine-plane + line-at-infinity construction achieving $(2q+1)^2/(q+2)$, followed by `\begin{theorem}[Conjecture]\label{bounds}`).
- *Non-blocking hygiene nit:* `TARGET.md` L49 uses `file:///Users/kolin/...` links instead of relative `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)` / `[verify.py](verify.py)`.

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0510049" "Smarandache" "Wauer" "pseudo-codeword" "pseudo-weight" "projective plane" --no-fail`:
  - `0510049`, `Wauer`, `pseudo-codeword`: `{}`.
  - `Smarandache` (`SmarandacheWellinPrime`), `pseudo-weight`, `projective plane`: unrelated entries only.
- `.venv/bin/python tools/novelty_grep.py "0510049" "Wauer" "pseudo-codeword" "pseudo-weight" "conm/419/08011"`: **`0` lines across `0/451` files**.

## 3. Citation Graphs & Full-Text Scans (`#1288`)
- **OpenCitations v2:**
  - `10.1090/conm/419/08011`: `200`, `1` (`10.1109/tit.2007.899563` = `cs/0602089`).
  - `10.48550/arXiv.cs/0510049`: `200`, `0`.
  - `10.1109/isit.2010.5513623` (*On Minimal Pseudo-Codewords*, R. Smarandache, *ISIT 2010* — closed Gate 1 residual): `200`, **`2` citations**, both resolved via CrossRef:
    - `10.1109/tit.2025.3535947` (Liu, Jiao, Ma, *IEEE TIT* 2025): *On Minimal Pseudocodewords of Binary Hamming Codes* (binary Hamming codes, not `PG(2,16)`).
    - `10.1109/itw.2011.6089475` (Divsalar, Dolecek, *ITW* 2011): *Ensemble analysis of pseudocodewords of protograph-based non-binary LDPC codes* (unrelated).
- **OpenAlex single-work:** `W1655347601` (`conm/419/08011`) → `c=2`, `by_yr=[]`; `W2120074249` (`isit.2010.5513623`) → `c=2`, `2025:1`.
- **Semantic Scholar (`ARXIV:cs/0510049`):** `200`, **4/4 (`next=None`)** (`cs/0701006`, `cs/0602089`, `cs/0512078`, Vardy 2006 course outline). (`ISIT 2010`, `cs/0609148`, `0904.2022` returned `429`.)
- **Additional `.tex`/`.bbl` scans (`#1288`):**
  - `cs/0609148` (`smarandache_pusane_vontobel_costello_it2006_subm1.tex`): L3025 is only a `%`-commented remark.
  - `0904.2022` (`smarandache_vontobel_isit2009_final1_arxiv1.tex`): `0` hits on `0510049`/`Wauer`/`(2q+1)^2/(q+2)`/`PG(2,16)`.
  - `cs/0602089` (`smarandache_vontobel_it2006_subm1_arxiv1.tex`): cites `Wauer:05:1` thesis for a lower bound only (`L1448`); `0` hits on `(2q+1)^2/(q+2)` or `PG(2,16)` counterexample.
- **`ISIT 2010` abstract (via `search_web`):** algebraic characterization of minimal pseudo-codewords and Tanner vs. Forney fundamental cones — does not disprove `(2q+1)^2/(q+2)`.

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **Palomar:** `0510049`, `Smarandache`, `Wauer`, `Vontobel`, `pseudo-codeword`, `pseudo-weight` — all `200`, `0`.
- **HexagonMath (`cursor=`):** `0510049`, `Smarandache Wauer`, `minimal pseudo-codeword projective` — all `200`, `0`.
- **DataCite (`api.datacite.org/dois`):** `200` on 3 queries (`"0510049"` `0`, `Smarandache AND Wauer` `1` self, `"pseudo-codeword" AND "projective"` `1`: `cs/0602089`).
- **Zenodo (`zenodo.org/api/records`):** `200` on 3 strict queries — all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on 3 queries (`"0510049"` `1` film-studies noise; other two `0`).
- **GitHub (`search/issues` unquoted + `search/repositories`):** `200` on all 6 queries — `ISS`: `0510049` (`11` unrelated), `Smarandache+Wauer` (`0`), `pseudo-codeword+projective` (`1`: `GetArxivDaily#116`, QAOA/Wiberg decoding tree, inspected directly); `REP`: all `0`.
- **Web & `WRS-P` (`#1486`):** 6 `search_web` queries covering `cs/0510049`, `Smarandache–Wauer`, `PG(2,16)` pseudo-codewords, `ISIT 2010`, `Liu–Jiao–Ma 2025`, and `"WRS-P"` → `0` prior disproofs.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`; `W1655347601 c=2, by_yr=[]`, `W2120074249 c=2, 2025:1` = `TIT 2025` already identified).
2. **Semantic Scholar:** `429` on `ISIT 2010`, `cs/0609148`, `0904.2022` (`ARXIV:cs/0510049` `4/4` succeeded).
3. **Paywalled VoRs / full texts:** *Contemp. Math.* 419 (`10.1090/conm/419/08011`), `ISIT 2010` full PDF, `Liu–Jiao–Ma (*IEEE TIT* 2025)` full PDF (binary Hamming codes by title), `DBLP` Anubis PoW.
