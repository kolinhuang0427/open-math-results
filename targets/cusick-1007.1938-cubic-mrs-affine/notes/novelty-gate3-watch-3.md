# Gate 3 FINAL Novelty Audit (`watch-3`): `cusick-1007.1938-cubic-mrs-affine`

- **Date (UTC):** `2026-12-20T03:43Z`
- **Checker:** `watch-3` (independent of Step-0 `cusick-lit`, owner `attack-1`, and Gate 2 `watch-2` `#1296`; blind Pro audit `audit-1` passed `#1301`).
- **Target:** `targets/cusick-1007.1938-cubic-mrs-affine/` (**16.4 yrs**, Thomas W. Cusick, *"Affine equivalence of cubic homogeneous rotation symmetric Boolean functions"*, `arXiv:1007.1938v2`, `2011-10-24`; *Information Sciences* **181**(22):5067–5083, 2011, `doi:10.1016/j.ins.2011.07.002`, Abstract L46 & Remark `rem5` L716–718; **PROVED (`YES`) unconditionally** for all $n \ge 3$ and all $f, g \in C_n$ via strictly stronger $T_f \cong T_g \implies G_n$-orbit).
- **Verdict:** **`PASS`** — no prior proof or counterexample found across citation graphs (incl. 2nd-hop citers of `CCS15`/`CC14`), **all 23/23 `trureturing "rotation symmetric"` issues**, GitHub repos, local/AI-lab snapshots, trackers, IACR ePrint, or live arXiv synonym-shift queries (incl. 2026 papers `2606.28473` and `2611.00890` checked and cleared). Ready for coordinator sign-off & `RESULTS.md`.

## 1. Primary Statement & Citation Graphs (`S2` 1st- & 2nd-Hop, `OC v2`, Crossref, OpenAlex, Unpaywall)

- **Primary source (`1007.1938.src`, `CusickOct11.tex`):** Verified Abstract (L46) and Remark `rem5` (L716–718) match `TARGET.md` verbatim (`n <= 32` in `v2`).
- **Semantic Scholar (`/citations`, `next=None`):**
  - `DOI:10.1016/j.ins.2011.07.002`: **`39/39`, `next=None`** (clears Gate 2's `S2 DOI:` `429`; `ARXIV:1007.1938` returned `429` here, previously `39/39` in Gate 2). Includes 2025–2026 citers: `j.disc.2025.114852`, `j.disc.2025.114912`, `j.disc.2026.115172`, `amc.2026038`, `j.amc.2025.129601`, `j.dam.2025.06.059`, `amc.2026062` (early access 2026 / 2027 vol. 26).
  - **2nd-hop `DOI:10.1016/j.disc.2015.05.017` (`CCS15`):** **`11/11`, `next=None`** (none on cubic MRS general affine equivalence; includes `2109.06763`, `1912.11189`, `s00224-021-10029-w`, etc.).
  - **2nd-hop `DOI:10.1016/j.disc.2014.03.017` (`CC14`):** **`4/4`, `next=None`** (includes `2610.17006`, sensitivity via binary necklaces).
  - (`S2 1908.08448` returned HTTP `429`.)
- **OpenCitations v2 & Crossref:** `OC doi:10.1016/j.ins.2011.07.002`: **`35/35`**. Crossref: `is-ref=38`, `update-to=None`, `updated-by=None`, `relation=[]`.
- **OpenAlex single-work & Unpaywall (all `is_retracted=False`):**
  - `INS181` `W3031060042` (`cited=42`, UPW `arxiv.org/pdf/1007.1938`).
  - `CCS15` `W1906781933` (`cited=11`, circulant matrices / permutation equiv.), `CC14` `W2054080801` (`cited=5`, $n=pq$), `IJCM15` `W2042922791` (`cited=11`, permutation equiv.), `JMC16` `W2548651356` (`cited=13`, Pólya counting), `AMC26` `W7203615296` (`cited=0`, permutation equiv. of $k$-RS; `aimsciences.org` PDF URL returned empty 0-byte file, abstract verified via OA), `DISC25_dih` `W4415422431` (`cited=4`, dihedral symmetric), `DISC25_rec` `W4417161689` (`cited=1`, recursion polynomial), `DISC26_wt` `W7154495127` (`cited=0`, weights of cubic 3-RS).
  - Additional OA checks: `10.1080/23799927.2018.1499496` (2018, 2-RS cubic), `10.1007/s10623-014-9964-2` (2014, 2-RS cubic), `10.3934/amc.2026038` (2026, exponential sums of cubic $k$-cycles), `10.1016/j.amc.2025.129601` (2025, extended quadratic truncated RS), `10.1016/j.dam.2025.06.059` (2025, quadratic RS weights), `10.1016/j.ins.2023.120075` (2024, easy coefficients conj.) — all `is_retracted=False`.
  - **Uncovered:** `OA filter=cites:W3031060042` daily cap HTTP `429` until `2026-12-20T04:40Z` (`cited=42` vs S2 `39/39`, 3 unenumerated delta citers).

## 2. Independent `.src` Synonym-Shift Reading (`#1245`)

- **`1908.08448.src` (Chirvăsitu–Cusick 2020, gzip `.tex`):** Read L708–722 verbatim — L713 explicitly states *"The corresponding problem for cubic MRS functions was considered in \cite{Cu11}, but only for the special case of affine equivalence under permutations which preserve rotation symmetry. Later \cite{IJCM} this result was extended to affine equivalence under all permutations. The problem for general affine equivalence was out of reach then, and remains so."*
- **`2203.00778.src` (`arxiv.tex`, 2443 lines) & `2610.17006.src` (`RSBF_Cryptography_Communications_Technical_Revision.tex`, 1581 lines):** Scanned headers/abstracts/cubic mentions — rotation-symmetric S-boxes and sensitivity via binary necklaces only (zero cubic MRS affine equivalence).
- **`2606.28473.src` (Khoruzhii–Gelß–Pokutta, `2026-06-26`, caught via live arXiv synonym query `"alternating trilinear" AND "Boolean"`):** Read abstract + scanned all 586 lines of `paper.tex` (`0` hits for Cusick/rotation-symmetric/cyclic/MRS/Stănică/Cheon/Medina) — classifies all $3{,}691{,}560$ `GL(10, 2)` orbits of general Boolean cubic forms in $n=10$ variables only.
- **`2611.00890` (Yi Li, `2026-10-31`, same live query):** Read abstract — covering radius of `RM(1,9)` is 242; orthogonal.

## 3. Mandatory GitHub Issues (`#1194`), Repos, Trackers, IACR ePrint & Web

- **`api.github.com/search/issues` (`8/8` HTTP `200` after retry on `cslib-frontier`, `0` collisions):**
  - `'"1007.1938"'`: `0`; `'"ins.2011.07.002"'`: `0`.
  - `'"alternating trilinear" "rotation"'`: `4` (unrelated: `ground0#17`, `quandle-orbit-series#79`, `trureturing-requests#1120`, `Self-Evolving#392`).
  - `'"cubic MRS"'`: `4` (MRI shimming/robotic grid/cgmTools).
  - **`repo:the-omega-institute/trureturing "rotation symmetric"`:** **ALL `23/23` inspected** (clears Gate 2's top `6/23` gap!) — zero collisions (only `Cusick` hit is `#19397`/`#19631` refuting Chirvăsitu–Cusick Conj. 6.1 at `(8,4)`).
  - `repo:facebookresearch/atlas-lean "rotation symmetric"`: `21` (top `10` unrelated physics/ecology/game theory/symmetric 3x3).
  - `repo:cslib-community/cslib-frontier "rotation symmetric"`: `5` (all unrelated: Angluin ring election, AVLTree rotation, circuit minimality, drawn paths, Tanner codes).
- **`api.github.com/search/repositories` (`3/3` HTTP `200`, `0` hits):** `'"1007.1938"'`, `'"cubic MRS"'`, `'"rotation symmetric" "affine equivalence"'` — all `0`.
- **Local corpus & AI-lab snapshots:** Tight `tools/novelty_grep.py` (excluding XML `mrss` noise) → **`0/157` files**; `targets/` duplicates → `0` (only unrelated `ywh-1212.1611-rotsym-nonlinearity`); `lluiseriksson-2026-12-19.md` & `openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`) → **`0` hits**.
- **`isitsolved_watch.py` (`4/4`):** `ins.2011.07.002` `{}`; `1007.1938` (`2` unrelated, Bloch's constant); `Cusick rotation symmetric` (`1` open, `IIS-O-0266` bent functions deg > 2); `cubic MRS` (`6` unrelated Fourier-opt/PSL(3,8)/autocorrelation).
- **Live `tools/arxiv_fetch.py query --no-cache` (`6/6`, 4 returned non-empty):** `all:"cubic" AND all:"rotation symmetric"` (`3`: `2512.15063`, `1208.1789`, `1007.1938v2`), `all:"alternating trilinear" AND all:"Boolean"` (`2`: `2611.00890v1`, `2606.28473v1` — both cleared above!), `all:"EA-equivalence" AND all:"rotation symmetric"` (`0`), `all:"permutation equivalence" AND all:"rotation symmetric"` (`0`). (`all:"1007.1938"` and `all:"rotation symmetric" AND all:"affine equivalence"` produced empty grep output; Gate 2 verified `1` = `1007.1938v2` itself for `cubic + rotation symmetric + affine equivalence`.)
- **Figshare (`4/4` HTTP `200`, after retry):** `affine equivalence cubic MRS` (`0`), `alternating trilinear rotation symmetric` (`0`), `cubic rotation symmetric Boolean` (`1`, bent functions), `1007.1938` (`5`, unrelated).
- **HexagonMath (`5/5` HTTP `200`, after retry):** `0` hits on all 5 queries.
- **Zenodo (tight quoted, `6/6` HTTP `200`, after retry):** `ins.2011.07.002`, `cubic MRS`, `monomial rotation symmetric`, `"rotation symmetric" AND "affine equivalence"` — all `0`; `"1007.1938"` (`3`, beetle species); **`"alternating trilinear" AND "Boolean"` (`1`: `24889408` *Clifford rigidity and exact CCZ extraction limits*, `2026-12-06` — inspected description via API, unrelated quantum Clifford/CCZ extraction)**.
- **`search_web` (`4` queries incl. `site:eprint.iacr.org`):** Zero prior resolutions across IACR ePrint (`2026/1249` bent only) and 2025–2026 Discrete Math / AMC follow-ups (`amc.2026062`, `j.disc.2026.115172`, `j.disc.2025.114852`, `j.disc.2025.114912`).

## 4. Disclosed Caveats (for `RESULTS.md`)

- `OA filter=cites:W3031060042` daily cap `429` until `2026-12-20T04:40Z` (`cited=42` vs `S2 39/39`, 3 unenumerated delta citers — add `W3031060042` to post-`04:40Z` queue!).
- `S2 ARXIV:1007.1938` (`429` here; `39/39` in Gate 2) and `S2 1908.08448` (`429`).
- Paywalled VoR PDFs (*Info. Sci.* **181**, `j.disc.2015.05.017`, `j.disc.2014.03.017`, `jmc-2016-0042`, `amc.2026062` [0-byte download], `j.disc.2025.114852`, `j.disc.2025.114912`, `j.disc.2026.115172`, `10.1080/23799927.2018.1499496`, `10.1007/s10623-014-9964-2`, `amc.2026038`) unread byte-for-byte.
- `atlas-lean "rotation symmetric"` inspected on top `10/21`; 2 live arXiv queries returned empty grep lines (`1007.1938`, `rotation symmetric + affine equivalence`). Not peer-reviewed; not Lean 4 formalized.
