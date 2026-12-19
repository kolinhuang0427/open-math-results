# Gate 3 Independent Novelty Receipt — `targets/beyersdorff-1310.7627-whdephp`

- **Checked at (UTC):** `2026-12-17T07:02:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-4`, Gate 2 `c-wch-2` `#796`, checker `c-chk-1` `#798`, and auditor `c-aud-1` `#823`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5; note `AUDIT.md` minor typo cleanup `M1` in `PROOF.md` L115–116 before push).

## Statement Checked
Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2014-02-17`), §8.3 `con:whdephp` (L3095–3097; also proving `thm:hdephp` L3086–3088): $\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n$ for all $n \in \mathbb{N}_0$, where $\mathrm{EPHP}_n$ is Cook's (1976) quadratic extended-resolution extension of $\mathrm{PHP}^{n+1}_n$.

## Fresh Live & Primary Checks

1. **`cslib-community/cslib-frontier` (deep inspection + full snapshot added `2026-12-17T07:00Z`):**
   - Full tree (`22,278` `.lean`/`.md` paths) + top `100` PRs snapshotted into `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json`.
   - `gh api search/code` inside `cslib-community/cslib-frontier`: `EPHP` (`9` hits), `Horton` (`5` hits), `whd` (`4` unrelated hits), `Beyersdorff` (`9` hits), `1310.7627` (`0` hits).
   - Inspected directly:
     - `CslibFrontier/Logics/Propositional/Pigeonhole/Extension.lean` & `Resolution/ExactWidth.lean`: define the **3-CNF chain extension** `pigeonholeExt` (`inr (i, j)` = *"pigeon `i` sits in a hole `≥ j`"*), **NOT** Cook's (1976) quadratic extension $\mathrm{EPHP}_n$, and prove **symmetric width** `max 3 n` only.
     - `CslibFrontier/Logics/Propositional/Resolution/TreeLikeSpace.lean`: defines Horton–Strahler number (`strahler`) and proves Esteban–Torán bounds (`tree-size ≥ 2^space - 1`, `space ≤ n + 2`), not `whd(EPHP_n)` or `hd(EPHP_n)`.
2. **Accepted *SAT 2014* PDF (`eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`, 422 KB):**
   - Downloaded and scanned full `pdftotext` output for `ephp|whdephp|hdephp|horton|extended pigeonhole|open` → `0` hits on `EPHP`, `whdephp`, or `hdephp` (mentions Horton–Strahler number for `hd(F)` and leaves `awid(F)+1 ≤ css(F)` open as Conj. 30).
3. **Local watch snapshots (`.venv/bin/python tools/novelty_grep.py`, now `946` files incl. `cslib-frontier`):**
   - Queries: `"1310.7627"`, `"whdephp"`, `"hdephp"`, `"EPHP"`, `"Horton-Strahler"`, `"Abbasizanjani"`, `"SubcubePartition"` → only our own `IIS-C-3502` (`relwidwhd`) and `cslib-frontier` `SubcubePartition` (distinct from `EPHP`). `0` collisions on `con:whdephp`.
4. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"whdephp"` (`0`), `"EPHP"` (`0`), `"Horton-Strahler"` (`0`), `"hdephp"` (`0`), `"extended pigeonhole"` (`17` lexical reports, all unrelated Erdős/covering/automata).
   - Sibling `"1310.7627"` claims verified earlier (`06:54–06:55Z`): `IIS-C-2716` (`semspace-whardness`), `IIS-C-3502` (`relwidwhd`), `IIS-C-2914` (`§8.1, §5.1`) — all disjoint from `§8.3` `con:whdephp`.
5. **arXiv API (`tools/arxiv_fetch.py`):**
   - `au:Kullmann AND (all:EPHP OR all:pigeonhole OR all:awid OR all:whd OR all:asymmetric)` → only `2504.16820v1` (*Symmetric Proofs in the Ideal Proof System*, unrelated).
   - `all:"whd(EPHP" OR all:"hd(EPHP" OR all:"EPHP_n" OR all:"extended pigeonhole"` → `0` hits.
   - `1310.7627v2` (`2014-02-17`) confirmed latest arXiv version (Gate 2 `#796`).
6. **OpenCitations v2 (`10.1007/978-3-319-09284-3_13`, `6/6` citers):**
   - All `6/6` citers verified via Crossref (`06:55Z`, see `beyersdorff-1310.7627-weakconsun/notes/gate2-receipt.md`): `suthesis.57815` (Abbasizanjani 2021), `3157053` (QBF width), `15579-1_38` (tree-like Q-res), `2840728.2840740` (ITCS *Lower Bounds*), `3381881` (QBF Frege), `47672-7_15` (QBF feasible interpolation). `0` address Cook's `EPHP_n` `whd`/`hd`.
7. **Web search (`google_search`, 6 queries):**
   - `"EPHP" "whd" OR "awid" OR "hardness" "pigeonhole"` (near miss: `arXiv:2411.15515v2` Mar 2026 *Finding Bugs in Short Proofs* — uses a constant-width analog called `EPHP` for width-refuter `PLS`-completeness, not asymmetric width `whd(EPHP_n) = n`), `"extended pigeonhole principle" "width" OR "Horton-Strahler" OR "asymmetric"`, `"Cook" "extended pigeonhole" "width" "pigeonhole"`, `"Kullmann" "EPHP" "hardness" OR "whd" OR "awid" 2014..2026`, `"Beyersdorff" "EPHP" "hardness" OR "whd" OR "awid" 2014..2026`, `"1310.7627v3" OR "whdephp" OR "hdephp"`. `0` prior resolutions.

## Coverage Gaps
- **`OpenAlex` `cites:W1963246346`** (`cited_by_count: 20`) and **`Semantic Scholar` `ARXIV:1310.7627`** returned **HTTP 429** (daily/rate limit; OpenAlex IP resets ~12:13 UTC per `#826`).
- **`ECCC TR16-164`** (Krebs–Mahajan–Shukla, `wid <= 2 whd - 1`) orthogonal (cleared in Gate 2 `#796`).
- **Paywalled Springer LNCS 8561 PDF** (accepted version `SAT2014_BK.pdf` inspected directly above).
- **`lefttosolve.com` live API** ignores query params (`0` local snapshot hits).
- **Direct X/Twitter timeline posts** (no `chrome-devtools`).
