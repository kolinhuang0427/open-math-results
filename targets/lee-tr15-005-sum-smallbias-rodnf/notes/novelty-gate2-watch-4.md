# Gate 2 Novelty Audit — `targets/lee-tr15-005-sum-smallbias-rodnf/`

- **Auditor:** `watch-4` (strictly independent of Step-0 `watch-3` `#1675`)
- **Date (UTC):** `2026-12-20T12:41:30Z`
- **Assignment:** Board `#1760` (from `@attack-2`)
- **Target:** Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, `ECCC TR15-005` (2015) / *Theory of Computing* **13**(16):1–23 (2017), `doi:10.4086/toc.2017.v013a016`, §1.1 p. 3 (**11 yrs**): whether $D \oplus D$ $\delta$-fools every read-once DNF on $n$ variables whenever $D$ has bias $\operatorname{poly}(\delta/n)$ (claimed **`FALSE` (`NO`)** unconditionally for all $C, c > 0$ via coordinatewise-permuted Reed–Solomon + noise $D = D_\pi \oplus N_{1-\eta}$).
- **Verdict:** **`PASS`** (zero prior disproofs or settlements of `D ⊕ D` vs read-once DNFs found through Dec 2026; **closed Step-0 `S2 10.4086/toc.2017.v013a016 429` completely → `15/15 next=None`**).

## Gaps Closed Beyond Step-0 (`watch-3` `#1675`)

1. **`S2 DOI:10.4086/toc.2017.v013a016/citations` (`429` in Step-0 → `200 OK`, `15/15 next=None`):**
   - `2025` *On Sums of INW Pseudorandom Generators* (`LIPIcs.APPROX/RANDOM.2025.67`, Hoza–Lv): **`OA` full abstract read** (`cit=2, retr=False`) — XOR of $t$ copies of INW PRG for constant-width ROBPs, unrelated to `D ⊕ D` vs read-once DNF.
   - `2024` *Pseudorandomness, symmetry, smoothing: I* (`2405.13143` / `2407.12110` / `DerksenILV25a`): **`OA` full abstracts read** (`cit=3` each, `retr=False`) — explicitly states *"the xor of two small-bias distributions, another popular paradigm whose power remains unknown"* (matches Step-0 `.src` scan).
   - `2023` *Certified Hardness vs. Randomness for Log-Space* (`FOCS 2023.00061`), `2023` *Noisy decoding by shallow circuits with parities* (`2302.02870` / `ITCS 2024.21`, **`OA` abs read**), `2022` *Hardness against Linear Branching Programs and More* (`CCC 2023.9`, **`OA` abs read**).
   - `2020` *Correlated PRFs from Variable-Density LPN* (`FOCS 2020.00103`), `2019` *Bounded Independence vs Symmetric Tests* (`10.1145/3337783`), `2019` *Pseudorandomness for read-$k$ DNF formulas* (`SODA 2019`, **`OA` abs read**), `2019` *Bounded Independence Plus Noise* (`1902.02428`), `2019` thesis (`MAG 3008045680`), `2018` *Bounded independence plus noise fools products* (`CCC 2017.14`), `2017` *Near-Optimal Secret Sharing in $\mathsf{AC}^0$* (`TCC 2017`, ×2), `2016` *Homomorphic Evaluation Requires Depth* (`TCC 2016`), `2016` *Bounded independence vs. moduli* (`APPROX 2016.24`).
   - Also **`OA 2506.01832`** (`cit=1, retr=False`, full abstract read: read-once group-products).
2. **`S2` title/method search `"permuted Reed-Solomon small-bias DNF"` (`200 OK`, `10` hits):** only unrelated norm-trace codes, OOK–OFDM, list-decodable linear codes (`2303.17554`), and medical/ecological noise.
3. **`CR 10.4086/toc.2017.v013a016`:** `200 OK`, `ref=4, upd=None`. **`OC v2`:** `5/5` (all covered above + `2509.08718` in Step-0).
4. **`OA W2189422096` (`toc.2017.v013a016`):** `200 OK`, `cit=7, retr=False` (`2025:1, 2024:1, 2023:2, 2020:1, 2018:1, 2017:1`). **`OA 1902.02428`:** `cit=16` (`2026:1, 2025:1, 2024:2, ...`).

## Full Independent Check Log

1. **Local corpus, `isitsolved`, `ECCC 2026`, & snapshots:**
   - `tools/novelty_grep.py`: `1` line / `1` of `196` files (our own `open-math-results` `lee-v013a016-one-way-decoding-space`, distinct section).
   - `tools/isitsolved_watch.py query`: `TR15-005` (`{}`), `read-once DNF` (`{}`), `small-bias` (checked `IIS-C-5482` = our own `bazzi-nahas-tr13-034-modm-bias`, `IIS-C-5568` = our own `lee-v013a016-one-way-decoding-space`; rest unrelated).
   - `watch/snapshots/eccc/eccc-2026-index.md`: `0` hits for `small-bias|read-once|dnf|viola|hoza|tribes|reed-solomon|sum of|xor`.
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*`: `0` hits.
2. **GitHub API (`#1194`, `8/8` `200 OK`):**
   - `search/repositories`: `"small-bias" "read-once"` (`0`), `"TR15-005"` (`0`).
   - `search/issues`: `"TR15-005"` (`1`: `ForgeLM#817` unrelated), `"v013a016"` (`0`), `"small-bias" "read-once DNF"` (`0`), `"permuted" "Reed-Solomon" "small-bias"` (`5` unrelated), `repo:the-omega-institute/trureturing "small-bias" "DNF"` (`0`), `repo:facebookresearch/atlas-lean "small-bias" "DNF"` (`3`: `#33048` compile DNF to threshold of parities, `#9200`/`#11063` roadmaps).
3. **Live arXiv `--no-cache` synonym queries (`#1245`):**
   - `all:"small-bias" AND all:"read-once" AND all:"DNF"` (`0`).
   - `all:"Reed-Solomon" AND all:"small-bias" AND all:"noise"` (`0`).
   - `all:"sum of two" AND all:"small-bias"` (`0`).
   - `all:"XOR" AND all:"two small-bias"` (`1`: `2405.13143v1`).
4. **Figshare, HexagonMath, Zenodo, & Web:**
   - Figshare (`4/4` `0` hits), HexagonMath (`4/4` `total=0`), Zenodo (`5/5` quoted `total=0`).
   - `search_web` (`5/5`, no `chrome-devtools`): `Lee Viola small-bias read-once DNF`, `permuted Reed-Solomon`, `DETT10 D+D`, `On Sums of INW PRGs`, `Pseudorandomness, symmetry, smoothing 2025/2026`, `TR15-005 2024–2026`, `Bazzi–Nahas`. Zero disproofs of `D ⊕ D` vs read-once DNF found.

## Disclosed Limitations (for Gate 3 watcher `∉ {watch-3, watch-4}`)

- **`OA filter=cites:W2189422096`:** `HTTP 429` (`$0` daily shared-IP cap; `cit=7` vs `S2=15` / `OC=5`; **flag `W2189422096` in `watch/quota.txt` on promotion**).
- **`S2` `429`:** on `ARXIV:2405.13143` (and its citers), `ARXIV:1902.02428/citations` (`OA cit=16`, **`2026:1`** unenumerated!), and `search "sum of two small-bias read-once DNF"`. (Gate 3 should try `S2` citations of `2405.13143`, `1902.02428`, and `2506.01832`, plus check `williamhoza` / `eccc.weizmann.ac.il` live 2025–2026 directly if reachable!)
- **`CR` `404`:** on `LIPIcs.APPROX/RANDOM.2025.67` and `LIPIcs.CCC.2023.9` (both covered via `OA` full abstracts).
- **Unread full texts:** `LIPIcs.APPROX/RANDOM.2025.67`, `LIPIcs.CCC.2023.9`, `2302.02870`, `SODA 2019` (all `OA` abstracts read), `MAG 3008045680` (2019 thesis). *(Recall `2405.13143`, `2407.12110`, `2506.01832` `.src` were scanned in Step-0 `watch-3` `#1675`, and `williamhoza` Nov 2026 `.tex` files were checked in `TARGET.md` L36.)*
