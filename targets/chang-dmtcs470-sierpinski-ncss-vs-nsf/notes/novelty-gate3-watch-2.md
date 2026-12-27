# Gate 3 Independent Novelty & Prior-Art Receipt — `chang-dmtcs470-sierpinski-ncss-vs-nsf` (`watch-2`)

- **UTC window:** `2026-12-27T08:21:28Z`–`2026-12-27T08:23:48Z`
- **Target:** `targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/` (`status: candidate`, `outcome: proved`, `owner: scout-4`; `TARGET.md`/`PROOF.md`/`AUDIT.md`/`verify.py`/`CONTESTED.md` untouched).
- **Independence:** `watch-2` did **not** author, Gate-1, or Gate-2 this target (`watch-3` excluded); this check did **not** read `notes/` or reuse Gate 2 PDFs — all queries, API pulls, PDF downloads, and `PDFKit` scans were performed independently.
- **Primary VoR & self-deposits check:**
  - Landing page: `https://dmtcs.episciences.org/470` (`HTTP 200`, `148,910` B, `hal-authorisation-v1`, `0` errata/corrigenda/retractions).
  - VoR PDF: `https://dmtcs.episciences.org/470/pdf` — `24` pp. (`pp. 55–78`), `207,857` B, SHA-256 `c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1` (exact match to `TARGET.md`). **Visually verified pp. 1 & 20**: `received June 4, 2008, revised January 13, 2009, accepted January 14, 2009`, footer `1365–8050 © 2009 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, Table 9 and §6 (p. 74) conjecture verbatim (prints `N_{CSSG}` without underscore before `G`, eq. `(61)` for `\tilde{z}_G`).
  - Self-deposit `hal-00988182v1` (`https://hal.science/hal-00988182/document`): `25` pp. (HAL cover page + 24-pp. VoR), `290,776` B, SHA-256 `2c8a1e58f467185b58f6c156f784d82efb50169ff270a89cbf167eafa05c4166` (separated from non-self totals).
  - Self-deposit `arXiv:0806.0701v1` (`2008-06-04`): `25` pp., `235,302` B, SHA-256 `9fa640ee00bafdb3f73b1de82c00c1a081b64d070ebf4dc84925ef02430e9ccd` (exact match to `TARGET.md`, separated from non-self totals; repeats the same §VI conjecture on p. 21).
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — zero prior proofs or disproofs of Chang–Chen 2009 §6 conjecture $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$ for all generalized Sierpiński gaskets $SG_{d,b}$, $d, b \ge 2$, found across `OCv2`, `OA`, `S2` metadata, `zbMATH`, `HAL`, `Zenodo`, `isitsolved`, `lefttosolve`, `3,595` local `TARGET.md` files, all `watch/snapshots/`, `15` disjoint non-self non-VoR OA PDFs, `4` arXiv API queries, and `6` web searches through `2026-12-27`).

## 1. Local Dedup (5-Way), Snapshot Grep & Registries

| Check / Source | Status | Exact Result |
|---|---|---|
| 5-way dedup (`3,595` `targets/*/TARGET.md` + `RESULTS.md`) | Clean | `doi:10.46298/dmtcs.470` → `1` (self), `hal-00988182`/`dmtcs.episciences.org/470` → `1` (self), `0806.0701` → `1` (self), title regex → `1` (self), `sierpi[nń]ski` → `10` (all distinct papers, e.g. Sierpiński triangle/Boolean/Erdős #203; `RESULTS.md`: `0` DOI/HAL/arXiv, `1` unrelated mention). `0` siblings. |
| `tools/novelty_grep.py` (`14` keywords across all `watch/snapshots/`) | `RC=0` | `Shu-Chiuan=0`, `Lung-Chi=0`, `connected spanning subgraph=0`, `NCSS=0`, `dmtcs.470=0`, `0806.0701=0`, `00988182=0`, `Donno=0`, `Iacono=0`, `Teufl=0`; `SG_=3` (`0` rel), `Sierpinski=16` (number theory/sets/trureturing domination), `Sierpiński=43` (number theory/Mazurkiewicz), `spanning forest=69` (cslib Borůvka MSF / koide.tex). |
| `Crossref` (`10.46298/dmtcs.470`) | `HTTP 200` | `is-referenced-by-count=2`, `update-to=None`, license `hal-authorisation-v1`. |
| `OpenAlex` single-work (`W2163322752`) | `HTTP 200` | `cb=11`, `retr=False`, `counts_by_year`: `2025:2`, `2024:1`, `2021:1`, `2015:2`, `2014:1`, `2013:2`. (`filter=cites:` skipped.) |
| `S2` lookups + `/citations` | `200` / `429` | `dmtcs.470` (`CorpusId: 18887304`, `cc=10`), `dmtcs.441` (`CorpusId: 31552707`, `cc=10`). `S2 /citations` on `dmtcs.470` returned **`HTTP 429`** (stopped immediately, not retried). |
| `OpenCitations v2` (`dmtcs.470`, `dmtcs.441`, `DI13`) | `HTTP 200` | `dmtcs.470`: `2/2` (`10.29130/dubited.843613` downloaded & scanned; `10.1063/5.0198753` *JMP* 2024 generalized independent sets, closed). `dmtcs.441`: `4/4` (`10.1007/s10955-025-03398-w` covered via `arx_2409_19863.pdf`; `10.1016/j.dam.2010.05.006` matchings, closed; `dmtcs.470`; `10.1063/5.0198753`). `Donno–Iacono 2013` (`10.1515/advgeom-2013-0017`, real DOI — note `0002` was Fermat curves): `13/13` resolved (`2025` is `s10955-025-03398-w`, scanned). |
| `zbMATH` / `HAL` / `Zenodo` / `DataCite` / `Figshare` | `200`/`200`/`200`/timeout/`404` | `zbMATH`: `1196.05040` (self 2009) only; `HAL`: `hal-00988182` only; `Zenodo`: `28,903` unrelated hits; `DataCite`: read timeout; `Figshare`: `404`. |
| `isitsolved.com` / `lefttosolve.com` live API | `HTTP 200` | `isitsolved`: `Sierpinski=0`; `lefttosolve`: `Sierpinski=85` (number theory/sets/pentagon/carpet, `0` relevant). |
| `arXiv` API (`4` queries) | `HTTP 200` | `sg_conn=1` (self), `sg_sf=3` (all downloaded & scanned), `sg_tutte=2` (all downloaded & scanned), `chang_sg=13` (`12/13` downloaded & scanned; `cond-mat/0609453` `404`). |
| `search_web` (`6` queries) | Checked | Covered Chang–Chen 2009–2026, Donno–Iacono, Tutte polynomial `T(G,1,2)`/`T(G,2,1)` on Sierpiński graphs, Jakovac, `10.1007/s10955-025-03398-w`, `10.1063/5.0198753`: `0` resolutions of the conjecture. |

## 2. Full-Text OA PDFs Scanned (Swift `PDFKit`; Self-Deposits & Same-Work Dup Separated)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Relation & Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_0806_0721.pdf` | 32 | 261,863 | 63,843 | 56,891 | `9c9564778f9e975ffd668b58fafef85e7033721b0298da697ef87492776fb42b` | Chang & Chen (2008, *DMTCS* 2011 / `dmtcs.476`), structure of spanning trees on 2D SG (`0` NCSS-vs-NSF comparison). |
| `arx_0909_5541.pdf` | 33 | 319,122 | 77,497 | 60,338 | `292f676a811d39f6148646d16cc236f8e886749c677d6158df542ef6c3d1c16e` | Chang & Chen (2009), Hamiltonian paths on SG (`0` NCSS-vs-NSF comparison). |
| `arx_1005_3627.pdf` | 20 | 187,896 | 33,533 | 30,927 | `bc84c59363888bc8f7062eb52301b45dba15c4d8a2d39e48fc826c67e7a2f6eb` | Chang (2010), acyclic orientations on SG (`0` NCSS-vs-NSF comparison). |
| `arx_1006_5333.pdf` | 30 | 356,713 | 66,253 | 62,603 | `c0f90e3670df256ce0a7ec7cb0832285e1bb9d890f9bb05490a5a40d18a1389e` | Donno & Iacono (v2 2012, *Adv. Geom.* 2013 `10.1515/advgeom-2013-0017`), Tutte polynomial recursions for Sierpiński & Hanoi graphs (`T(G;1,2)`/`T(G;2,1)` listed only; `0` comparison). |
| `arx_1103_2203.pdf` | 26 | 243,861 | 48,326 | 45,229 | `124d6c202eac8aa3c6aa150b38d70d9825a954ee78eeba9df0f7098ff7652baa` | Chang (2011), independent sets on SG (`0` NCSS-vs-NSF comparison). |
| `arx_1203_1132.pdf` | 20 | 211,653 | 39,145 | 36,801 | `c20941beac2596c911c1632be221a83948b1fe7043743fcf1938b3ae4de79b87` | Chang & Chen (2012), ice & eight-vertex models on 2D SG (`0` NCSS-vs-NSF comparison). |
| `arx_1207_6864.pdf` | 19 | 214,453 | 33,878 | 33,128 | `33e5c103c95f70f66e554167bbd60dd0dc21ba440f70079c56f6b7b9ef220595` | Peng & Xu (2013 / *J. Stat. Phys.* 2015), Tutte polynomial of pseudofractal scale-free web (`0` SG NCSS-vs-NSF). |
| `arx_1209_0020.pdf` | 6 | 249,207 | 21,719 | 21,278 | `89070a11ed0392ba0947587bde753b822d6233373f1b76b6548d13e3136c62ad` | Chang & Chen (2012), zeros of Potts model partition function on Sierpiński graphs (`0` NCSS-vs-NSF). |
| `arx_1305_5114.pdf` | 36 | 974,439 | 104,886 | 98,565 | `5395353fbeeb9d71a517120eeca288cbe0efdfc9a2a1724deae0bed37c7c7568` | Shinoda–Teufl–Wagner (2013), uniform spanning trees on Sierpiński graphs (`0` NCSS-vs-NSF). |
| `arx_1901_00053.pdf` | 18 | 204,321 | 32,772 | 32,121 | `74beb31277cbd2a5121493ccd9af1982d9aad553da3ef8a576e68a3608bfadba` | Barrett–Evans–Francis (2019), spanning 2-forests & resistance distance (`0` SG NCSS-vs-NSF). |
| `arx_2306_06054.pdf` | 36 | 6,519,184 | 69,185 | 68,136 | `df68f60de0d8324d656d6475503d20c0071a135bc65204fcd3891a8a5ebab11d` | Alvarez (*J. Stat. Mech.* 2024 `10.1088/1742-5468/ad64bc`), exact Potts partition function on SG & Hanoi lattice (`0` NCSS-vs-NSF). |
| `arx_2409_19863.pdf` | 43 | 781,074 | 77,255 | 75,761 | `fd582fbaf2eee4482bff1eb640e9bae176db36e292f8a5ce8a3e550ecb8add70` | Chang & Shrock (`OCv2_SF`, *J. Stat. Phys.* **192**:23, 2025), Potts zeros & ground-state entropy on Hanoi graphs (`0` NCSS-vs-NSF proof). |
| `dmtcs_3494.pdf` | 4 | 149,923 | 8,057 | 7,866 | `6c55482a1acfd8bae6ea47dbc7dfac38c10ecaf7af9fd768013857ccf116055f` | Teufl & Wagner (*DMTCS* proc. AG 2006), spanning trees of finite Sierpiński graphs (`0` NCSS-vs-NSF). |
| `dmtcs_441.pdf` | 22 | 208,387 | 55,828 | 48,983 | `a00cdbe809b961c23c55d260fe3d6f63aad257e18485db16d9ace494418369ac` | Chang & Chen (*DMTCS* **10:2** 2008), companion paper on spanning forests $N_{SF}$ on SG (precedes `dmtcs.470`). |
| `dubited_843613.pdf` | 13 | 807,981 | 34,192 | 28,681 | `6906e0f9a99944da0419bea1177138397c2f1d5f030d62242563057555524d3f` | `OCv2[0]` Koparal & Özdemir (*Düzce Univ.* 2021), intrinsic metric on $SG(2,3)$ (`0` NCSS-vs-NSF hits). |
| **Subtotal (non-self, disjoint)** | **358** | **11,690,077** | **766,369** | **707,308** | — | `n=15` |
| `arx_0612083.pdf` (same-work preprint of `dmtcs_441.pdf`, sep.) | 31 | 234,793 | 50,718 | 43,809 | `1ab0e53f7a37baf91a0bd0d99c190e9ac110f131994febf53c8723bbadb5a34b` | `arXiv:math-ph/0612083v1` (preprint of *DMTCS* **10:2** 2008). |
| `arx_0806_0701.pdf` (self/VoR, sep.) | 25 | 235,302 | 46,598 | 41,726 | `9fa640ee00bafdb3f73b1de82c00c1a081b64d070ebf4dc84925ef02430e9ccd` | `arXiv:0806.0701v1` (`2008-06-04`, 25 pp., differs from VoR; repeats §VI conjecture p. 21, sep.). |
| `hal_self.pdf` (self/VoR, sep.) | 25 | 290,776 | 51,875 | 46,945 | `2c8a1e58f467185b58f6c156f784d82efb50169ff270a89cbf167eafa05c4166` | HAL self-deposit `hal-00988182v1` (HAL cover page citing `pp.55–77` + 24-pp. VoR = 25 pp., sep.). |
| `vor.pdf` (self/VoR, sep.) | 24 | 207,857 | 50,835 | 45,929 | `c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1` | Target VoR (`pp. 55–78`, visually verified pp. 1 & 20, footer `1365–8050 © 2009 DMTCS, Nancy, France`). |
| **Total (all valid PDFs scanned)** | **463** | **12,658,805** | **966,395** | **885,717** | — | `n=19` |

## 3. Disclosed Residuals (for Gate 5)

1. **`S2 /citations HTTP 429`** (stopped immediately, not retried) + `OA filter=cites:` skipped: `dmtcs.470` has `OA cb=11` (`2025:2`, `2024:1`) / `S2 cc=10` vs `OCv2 n=2` (`1` scanned `dubited_843613.pdf`, `1` closed `10.1063/5.0198753` *JMP* 2024). Mitigated by `OCv2[dmtcs.441]` (`4/4`), `OCv2[DI13 real]` (`13/13`), `arXiv` API (`chang_sg` incl. `2409.19863` = *J. Stat. Phys.* 2025 `s10955-025-03398-w`), and `6` web queries — leaving `~8–9` unenumerated `dmtcs.470` citers (incl. `1` in `2025` beyond `s10955-025-03398-w`).
2. **Closed / unretrieved / unavailable items (not bypassed):**
   - `10.1063/5.0198753` (Chang–Chen *JMP* 2024, generalized independent sets — OA abstract only, `0` NCSS/NSF mention).
   - `10.1016/j.dam.2010.05.006` (*DAM* 2010, enumeration of matchings), `10.1016/j.physa.2017.04.073` (general Tutte polynomial method, 2017), `10.1016/j.dam.2016.09.024` (survey of Sierpiński-type graphs, 2016), plus closed `DI13` citers (`s10910-020-01205-3`, `s10910-019-01069-2`, `s1793830922500586`, etc.).
   - `arx_0609453.pdf` (`math-ph/0609453`, `404`), `DataCite` timeout, `Figshare 404`.
3. **Cleanup:** `/tmp/chang09_g3` & `tools/__pycache__` removed after programmatic SHA/sum verification; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, `CONTESTED.md` untouched; `0` commits/pushes.
