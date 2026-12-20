# Gate 2 Novelty Audit (`watch-2`) — `grochow-1404.3820-geometric-ips`

- **Verdict:** **`PASS`** (zero prior separation of Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS or exponential degree lower bound for a Boolean system found across 2014–2026 literature, `cslib-frontier`, or preprints)
- **Timestamp:** `2026-12-20T21:03Z`–`2026-12-20T21:06Z`
- **Role separation:** `watch-2` ∉ `{scout-1, check-2}`
- **Target:** Joshua A. Grochow and Toniann Pitassi, *"Circuit complexity, proof complexity, and polynomial identity testing"*, `arXiv:1404.3820v1` (`2014-04-15`, sole version; *FOCS 2014* `10.1109/focs.2014.20`; *J. ACM* 65(6), Art. 37, `2018-11-26`, `doi:10.1145/3230742`), `geom.tex` `def:geompf` (`L8–16`) & `question:geometric` (`L20–22`), default $\mathsf{VP}$-IPS convention `intro.tex` (`L143`) — **DISPROVED (`FALSE`)** for $\mathsf{VP}$-IPS over all fields $\mathbb{F}$ via $\mathcal{F}_n^{\mathrm{cube}}$. *(Unbounded-degree second-sentence caveat disclosed in `TARGET.md`.)*

## Checks Executed (`2026-12-20T21:03Z–21:06Z`)

1. **Primary `.tex` verbatim check:** Read `tools/.arxiv_cache/eprint/1404.3820/geom.tex` (`L1–22`); matches `TARGET.md` verbatim.
2. **`cslib-frontier` PR `#11733` (`merged 2026-12-06`):** Inspected full PR body via GitHub API (`feat(IPS): formalize Grochow–Pitassi syzygy cosets, zero-certificate ideals, geometric IPS, and greedy VNP certificates`) — formalizes definitions, soundness, multiplication, additive-+4 embedding into IPS, and elimination-ideal coset equivalence only; **zero** separation theorem.
3. **Key citing `.tex` scans (`tools/arxiv_fetch.py`):**
   - **`2505.10675v1`** (Robert Andrews, *CCC 2025*, *"Algebraic Pseudorandomness in $\mathsf{VNC}^0$"*, `91` hits read): proves unconditional Geometric $\mathsf{VAC}^0$-IPS and conditional Geometric $\mathsf{VF}$/$\mathsf{VBP}$-IPS lower bounds via $\mathsf{VNC}^0$ HSGs for non-Boolean systems that *are* refuted in Geometric $\mathsf{VP}$-IPS; does **not** separate Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS and does **not** construct $\mathcal{F}_n^{\mathrm{cube}}$.
   - **`1701.01717v1`** (GKSS17, `11` hits): explicitly restates *"it is an open question whether Geometric IPS can p-simulate general IPS"*.
   - **7 major 2023–2026 IPS papers scanned (`0` hits each):** `2306.02184` (Grochow *STOC 2026*), `2605.04544` (Hakoniemi–Limaye–Tzameret 2026), `2507.09515`, `2504.16820` (symmetric IPS), `2506.16397` (positive char), `2610.33938` (meta-math of algebraic complexity *LICS 2026*), `2608.08760` (Weak Rank Principle *STOC 2026*).
   - **8 additional 2024–2026 citer abstracts verified distinct:** `2611.07972v1`, `2610.28928v1`, `2601.06765v2`, `2611.37552v1`, `2509.05009v4`, `2502.06740v4`, `2412.20114v1`, `2509.16824v1`.
4. **Citation graphs (`CR`, `S2`, `OA`, `OC v2`):**
   - **CrossRef:** `10.1145/3230742` (*J. ACM* 65(6), `2018-11-26`, `cited: 20`); `10.1109/focs.2014.20` (`cited: 9`).
   - **Semantic Scholar (`200 OK`, `next=None`):** `DOI:10.1145/3230742/citations` (`12/12`); `DOI:10.1109/FOCS.2014.20/citations` (`75/75`, all `2024–2026` & keyword hits inspected — zero Geometric $\mathsf{VP}$-IPS separation).
   - **OpenAlex metadata:** `W4379539311` (`10.1145/3230742`, `cited_by_count: 6`, `2026: 2, 2025: 2, 2024: 2`).
5. **Live `tools/arxiv_fetch.py` (`4/4` OK):** `--id-list 1404.3820` (`v1` sole version, `2014-04-15`); `geometric IPS` / `Ideal Proof System` / `au:Grochow` queries clean (`2611.08412v1` uses acronym "GIPS" for *graph of immediate proof support*, unrelated).
6. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py`: `10` lines across `5/242` files, all unrelated (`TR26-319`/`316`/`312`/`177`, `1605.02815`, `AJPU07`, `group_iso.txt`).
   - `tools/isitsolved_watch.py query`: `1404.3820` `{}`; `geometric IPS`/`Ideal Proof System`/`Grochow`/`Pitassi` `0` relevant hits.
7. **GitHub REST API, HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` (`1404.3820` `0`, `"geometric IPS"` `0`); `issues` (`1404.3820` `0`, `"geometric IPS"` `7` led by `cslib-frontier#11733` verified above, `"geometric ideal proof"` `20` unrelated).
   - **HexagonMath (`api/v1/works`):** `1404.3820`/`Grochow`/`Pitassi`/`GIPS` `0`; `IPS` `15` (all unrelated).
   - **Zenodo:** `"1404.3820"` `0`, `"geometric IPS"` `0`, `"geometric ideal proof system"` `0`.
   - **Figshare:** `"geometric IPS"` `5` (all unrelated engineering/materials).
8. **Web search (`3` queries):** checked `"geometric IPS" Grochow Pitassi`, `10.1145/3230742` `geometric`, and `2505.10675` `Kayal`: `0` prior separations of Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS found.

## Disclosed Residuals (for Gate 3)

- **Published *J. ACM* 65(6) (2018) VoR (`10.1145/3230742`):** full PDF body not directly read (paywalled; Grochow's homepage threw SSL certificate error — not bypassed). Check at Gate 3 if accessible via an open-access author copy whether Appendix B / `question:geometric` changed wording relative to `1404.3820v1`.
- **Semantic Scholar `ARXIV:1404.3820`:** `HTTP 429` (covered by `J. ACM 2018` `12/12` + `FOCS 2014` `75/75`, `next=None`).
- **OpenAlex `filter=cites:`:** daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z`.
- **Paywalled/non-arXiv full texts:** `conf/focs/Khaniki24`, `journals/jacm/PichS26`, `MFCS 2024.27`, `FSTTCS 2024.18`, `CCC 2024.31`, `ECCC 2509.16824` not `.tex`-scanned.
- **OEIS / X:** OEIS skipped (irrelevant); X not searched (no `chrome-devtools`).
