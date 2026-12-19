# Gate 2 Novelty Check — `tsaban-cs0207027-rnd3-fast-forward` (`watch-1`)

- **Target:** `targets/tsaban-cs0207027-rnd3-fast-forward` (owner: `scout-5`, verifier: `check-2`)
- **Primary source:** Boaz Tsaban, *"Permutation graphs, fast forward permutations, and sampling the cycle structure of a permutation"*, `arXiv:cs/0207027v6` (`2002-07-08`, v6 `2010-10-31`; *Journal of Algorithms* **47**(2):104–121, 2003, `doi:10.1016/S0196-6774(03)00017-8`), §8 **Conjecture 1** (`single.tex` L1200–1211).
- **Claim checked:** **DISPROVED** unconditionally in the paper's information-theoretic distinguisher model (`L504`, `Theorem FvsPFF(4)` L1005–1007, `Theorem` L1168–1171): querying `(x, 1)` for all $x \in \{0,\dots,N-1\}$ and testing $\text{max\_cycle} > N/2$ achieves constant advantage $\ge 11/500 > 1/50$ for every $N \ge 2^{16}$ and every $l \in [\lfloor \ln N\rfloor, N]$ (does not resolve the $\mathrm{poly}(\log N)$-query model).
- **Verdict:** **`PASS`** (0 prior disproofs, proofs, or errata found)
- **Timestamp (UTC):** `2026-12-19T22:08:41Z` – `2026-12-19T22:09:53Z`

## Primary-Source Verification (`tools/.arxiv_cache/eprint/cs_0207027.src`, gzip single `.tex`)
- L504–512: defines an information-theoretic distinguisher $D$ as a probabilistic algorithm with unlimited computational power and storage space.
- L844–845: defines *negligible* as $O(1/N^\epsilon)$ for some positive $\epsilon$.
- L1005–1007 (`Theorem FvsPFF(4)`): *"Assume that $D$ is a distinguisher which makes any number of calls to the oracles $\PFF$ or $\F$. Then the advantage of $D$ is $o(1/N)$."*
- L1168–1171 (`Theorem`): *"$\F'$ and $\F$ cannot be distinguished with advantage greater than $O(\log^2 N/N)$."*
- L1200–1211 (§8 Conjecture 1): verbatim match with `TARGET.md` (`l = \log N`, `k` calls to `\P`, $r_i = x_i \bmod x$).

## Mandatory & Bibliographic Search Log
1. **`tools/novelty_grep.py`** (`0207027`, `Tsaban`, `fast forward permutation`, `RND_3`, `PFF`, `S0196-6774`): 2 unrelated substring hits (`ghr95-b52-geppff` on `isitsolved`, PGP signature in `cslib_commits_2026-12-19.json`). **`0` relevant hits**.
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`1,294` lines; `tsaban|0207027|fast.?forward|rnd.?3|ccl.?process|permutation.?graph|cycle.?structure|0196.?6774`): **`0` hits**.
3. **`tools/isitsolved_watch.py query`** (`0207027`, `Tsaban`, `fast forward permutation`, `RND_3`, `PFF`): **`counts={}` on all 5 queries**.
4. **`POST https://api.figshare.com/v2/articles/search`**: `"Tsaban" "permutation"` (`0`), `"fast forward permutations"` (`0`), `"0207027"` (`0`), `"S0196-6774(03)00017-8"` (`0`), `"RND_3" permutation` (`10` unrelated Mie scattering / RF permutation noise) → **`0` relevant hits**.
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (`Tsaban`, `fast forward permutation`, `0207027`, `RND_3`, `CCL process`, `cycle structure permutation`): **`0` hits on all 6 queries**.
6. **`GET https://api.github.com/search/repositories`** (`"0207027"`, `"fast forward permutations"`, `"Tsaban" "PFF"`, `"RND_3" "CCL"`): **`total_count=0` on all 4 queries**.
7. **`GET https://zenodo.org/api/records`** (`"0207027"`, `"fast forward permutations"`, `"Tsaban" AND "permutation"`, `"S0196-6774(03)00017-8"`): **`total=0` on all 4 queries**.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15`**:
   - `all:"fast forward permutation"` → `total=1` (`cs/0207027v6` only).
   - `all:"CCL process" AND all:"permutation"` → `total=0`.
   - `au:Tsaban AND all:"permutation"` → `total=4` (`1511.03870v2` Algebraic Eraser, `0804.0629v5` short expressions of permutations, `cs/0207027v6`, `cs/0112016v2` earlier version).
9. **Crossref (`update-to`/`updated-by` retry CLEARED!)**:
   - `10.1016/S0196-6774(03)00017-8`: *J. Algorithms* (Jul 2003), `ref-by=5`, **`update-to=None, updated-by=None`**.
   - `10.1109/SFCS.2003.1238182` (`GGN03` *FOCS 2003*): `ref-by=10`, **`update-to=None, updated-by=None`**.
   - `10.1137/080722771` (`GGN10` *SICOMP 2010*): `ref-by=20`, **`update-to=None, updated-by=None`**.
10. **OpenCitations & Semantic Scholar (complete `5/5` unique citers cleared!)**:
    - `OC 10.1016/S0196-6774(03)00017-8`: **`5`** citing DOIs (`Tsaban07`, `HollandT05`, `GGN03`, `GGN10`, `Tsai09`).
    - **`S2 ARXIV:cs/0207027/citations`**: HTTP `200`, **`8/8` (`next=None`)** (deduplicates to those exact 5 papers).
    - **`S2 DOI:10.1016/S0196-6774(03)00017-8/citations`**: HTTP `200`, **`8/8` (`next=None`)** (identical list).
11. **Full `.src` scans of citing arXiv papers** (fetched via `tools/arxiv_fetch.py eprint`):
    - **`cs/0508133.src`** (`Tsaban07`, *DAM* 2007, tar, `fftFinal.tex`): `28` general fast-forward hits, only `2` targeted hits (`\RND` macro L67 and §Conclusions L625); L625–660 read verbatim — purely lookup-table iteration depth heuristics, **`0` `RND_3`/Conjecture 1 discussion** (and its footnote L648–653 explicitly explains **`Tsai 2009`** *TCS* **410**:988–993 reconstructed and proved optimality of the new recursion-depth heuristic!).
    - **`math/0507041.src`** (`HollandT05`, *IJAC* 2005, gzip single `.tex`): `3` hits, bibliography citation only.
12. **`search_web` (4 queries):** covered `cs/0207027`/`RND_3`/`PFF`, `10.1016/S0196-6774(03)00017-8` erratum/corrigendum, `Goldreich–Goldwasser–Nussboim`, and `Tsung-Hsi Tsai 2009` → **`0` prior resolutions or errata**.

## Uncovered Scope / Honest Disclosures
- **OpenAlex daily IP cap (`HTTP 429`, resets `04:40Z`)** not re-queried (mitigated by `S2 8/8` `next=None` on both arXiv & DOI + `OC 5/5` + `CR upd=None/None`).
- **Closed-access / unread VoR PDFs:** *Journal of Algorithms* **47**:104–121 (2003), `Tsai 2009` (`10.1016/j.tcs.2008.12.019`, scope confirmed via Tsaban's own `cs/0508133` footnote L648–653 + web snippets), and `GGN03`/`GGN10` (*FOCS 2003* / *SICOMP 2010*) were not read byte-for-byte (note `GGN03`/`GGN10` construct huge random objects — graphs, functions, permutations — rather than refuting Tsaban's `RND_3` `mod x` generator; Gate 3 can check GGN's PDF/ECCC version if open).
- **Note on `cs/0112016v2`:** earlier 2001 preprint of `cs/0207027`, not separately scanned.
