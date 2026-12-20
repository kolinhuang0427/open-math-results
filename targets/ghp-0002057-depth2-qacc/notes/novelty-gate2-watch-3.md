# Gate 2 Novelty Receipt (`watch-3`): `targets/ghp-0002057-depth2-qacc`

- **Date (UTC):** `2026-12-20T01:15Z`
- **Target:** `ghp-0002057-depth2-qacc` — Green–Homer–Pollett, *"On the Complexity of Quantum ACC"*, `arXiv:quant-ph/0002057v3` (*CCC 2000*, `doi:10.1109/ccc.2000.856756`, `main.tex` L2187–2190; repeated in GHMP `arXiv:quant-ph/0106017v1`, *QIC* **2**(1):35–65, 2002, `doi:10.26421/QIC2.1-3`, L2709–2713). **Age: 26.8 yr.**
- **Result:** **`PASS`** — No prior paper, preprint, thesis, or repo proves a universal constant-rank collapse $\operatorname{rank}_{\mathbb{R}}(M_C) \le \max(4, q+1)\cdot \max(4, q^2)$ (across a balanced bipartition with unbounded ancillas and arbitrary $U(2)$ layers) or $\mathrm{MAJ}_n, \mathrm{EXACT}_{k,n}, \mathrm{MOD}_{p,n} \notin \mathsf{EQACC}_2[q], \mathsf{NQACC}_2[q], \mathsf{BQACC}_2[q](\gamma)$ for depth-2 $\mathsf{QACC}[q]$ circuits containing $\mathrm{AND}_m(U)$, $\mathrm{MOD}_{q',r}$ ($q' \le q$), $\mathrm{FANOUT}_m$, and $\mathrm{CNOT}$ simultaneously.

## 1. Citation Graph Checks (Semantic Scholar, OpenCitations v2, Crossref, DataCite, OpenAlex)

| Source ID | Semantic Scholar (`citations`) | OpenCitations v2 (`doi:`) | Crossref / DataCite | OpenAlex single-work |
|---|---|---|---|---|
| `arXiv:quant-ph/0002057` | **`11/11` (`next=None`)** | Timeout (`-1`) on `10.48550/arXiv.quant-ph/0002057` | — | `W2113080268`, `cited=8`, `retracted=False`, `2024:2` |
| `doi:10.1109/ccc.2000.856756` | **`11/11` (`next=None`)** | **`4/4`** (all checked: `2407.06012` / `physreva.110.012422`, `q-2024-01-15-1228` = `2105.11889` Zhang 2024, `tcs.2008.12.046` = Broadbent–Kashefi 2009) | CR `is-ref=2`, `upd-to=None`, `upd-by=None` | `W2113080268`, `cited=8`, `retracted=False` |
| `arXiv:quant-ph/0106017` (*QIC 2002*) | **`98/98` (`next=None`)** | Timeout (`-1`) on `10.48550/arXiv.quant-ph/0106017` & `10.26421/QIC2.1-3` | CR `QIC2.1-3`: `is-ref=21`, `upd-to=None`, `upd-by=None` | `W2129919770`, `cited=97`, `retracted=False`, `2026:24, 2025:12, 2024:10` |
| `arXiv:quant-ph/0312208` (FFGHZ) | **`66/66` (`next=None`)** | Timeout (`-1`) on `QIC4.5-6` | — | `W2139495440`, `cited=81`, `retracted=False`, `2026:22, 2025:12, 2024:14` |
| `doi:10.1016/j.ipl.2011.05.002` (Bera 2011) | **`14/14` (`next=None`)** | **`4/4`** (all checked: `3717823.3718189` = `2410.06499`, `LIPIcs.ITCS.2021.32` = `2008.07470` via DataCite, `LIPIcs.STACS.2018.57` = `1608.07020` via DataCite) | CR `is-ref=3`, `upd-to=None`, `upd-by=None` | `W2047671131`, `cited=15`, `retracted=False`, `2026:5, 2025:2, 2024:1` |
| `arXiv:2005.12169` (PFGT 2020) | **`21/21` (`next=None`)** | — | — | `W3028314969`, `cited=20`, `retracted=False`, `2026:7, 2025:6, 2024:4` |
| `arXiv:2404.18104` | **`8/8` (`next=None`)** | — | — | — |
| `arXiv:2410.06499` | **`28/28` (`next=None`)** | — | — | — |
| `arXiv:2504.06433` (FGTP 2025) | **`12/12` (`next=None`)** | — | — | — |
| `arXiv:2512.14643` (JTVW 2025) | **`7/7` (`next=None`)** | — | — | — |
| `arXiv:2604.07178` | **`0/0` (`next=None`)** | — | — | — |
| `arXiv:2611.34803` | **`0/0` (`next=None`)** | — | — | — |
| `doi:10.1145/1272729.1272739` (BGH 2007) | **`17/17` (`next=None`)** | — | CR `is-ref=13`, `upd-to=None`, `upd-by=None` | — |
| `doi:10.26421/QIC14.13-14-7` (TT 2014) | **`12/12` (`next=None`)** | — | CR `is-ref=2`, `upd-to=None`, `upd-by=None` | — |

- Also attempted: `S2 DOI:10.4230/LIPIcs.STACS.2018.57` (`429`), `S2 ARXIV:1906.08890` (`429`); `DataCite` resolved `10.4230/LIPIcs.ITCS.2021.32` (*Bounds on the QAC^0 Complexity of Approximating Parity*, 2021) and `10.4230/LIPIcs.STACS.2018.57` (*Power of Uninitialized Qubits in Shallow Quantum Circuits*, 2018).
- Deduplicated across all 12 primary S2 citation lists: `144` unique keyword/`year>=2022` citing works reviewed — `0` resolve depth-2 $\mathsf{QACC}[q]$.
- **Note on `arXiv:2608.15545`** (*Quantum Advantage with Adaptive Shallow Circuits*, surfaced via `QIC14.13-14-7`): abstract checked via `arxiv_fetch.py abs` — concerns measurement-feedback hierarchy for DLP estimation, orthogonal.
- **Note on `arXiv:2609.01448`** (*Verifiable quantum advantage in extremely low depth*, surfaced via `0106017`): abstract checked via `arxiv_fetch.py abs` — LWE sampling in `QNC^0[log log]` / `QAC^0`, orthogonal.

## 2. Full `.src` & Abstract Inspections (18 eprints scanned + 26 abstracts)

Scanned full `.src` archives/files (all `.tex`/`.bbl`/`.md`/`.txt` members) for `qacc`, `eqacc`, `nqacc`, `bqacc`, `depth-2`/`depth two` paired with `mod`/`fanout`/`qacc`/`maj`/`rank`/`threshold`/`exact`, `hilbert-toeplitz`, `hadamard power`, `0002057`, `constant-rank`:

1. **`2404.18104.src`** (3 files, 1,559 lines): `1` hit (intro cite to Barenco/Reck). Separates `QAC^0` + mid-circuit meas. + classical fanout from `AC^0[p]`; infinite-size `QNC^0[p]=QTC^0`; NO depth-2 `QACC[q]` lower bound.
2. **`2612.13040.src`** (22 files, 5,378 lines): `12` hits (lattice tikz + `intro.tex:885` referring to depth-2 `QAC` parity bounds of `2005.12169`/`2504.06433`). No depth-2 `QACC[q]` bound.
3. **`2612.13584.src`** (11 files, 1,482 lines): `3` hits (`QAC^0/\infty` parity lower bound, no `MOD_q`/`FANOUT`).
4. **`2609.05153.src`** (1 file, 781 lines): `11` hits (fanout complexity $\rho(f)$ of symmetric functions in `QAC^0`, no depth-2 `QACC[q]` bound).
5. **`2512.14643.src`** (10 files, 1,965 lines): `7` hits + `63` `fanout`/`MAJ`/`QACC` check (`d3new.tex` = depth-3 `QAC^0` lower bounds for `PARITY`/`MAJORITY`, depth-2 `QAC^0` high-influence/nekomata bounds; NO `MOD_q`/`FANOUT` gates).
6. **`2609.40294.src`** (1 file): `2` hits (unrelated projector ranks; unbounded-size `QAC^0` constructions).
7. **`2411.04953.src`** (32 targeted hits): cites `qacc` and `2005.12169` in background; constructs `FANOUT` from `Threshold` in constant depth; NO depth-2 `QACC[q]` lower bound.
8. **`2611.34803.src`** (1 hit): `AC^0 ⊈ BQAC^0/qpoly` (Toffoli-only `QAC^0`, no `MOD_q`/`FANOUT`).
9. **`2604.07178.src`** (17 files, 3,684 lines): `3` hits (`2D-QAC` / `1D-QAC` local measurement variance, Toffoli-only, cites `2504.06433`).
10. **`2504.06433.src`** (1 file, 1,658 lines): `6` hits (exact depth-2 `QAC` parity bound for $n>3$, Toffoli/C-SIGN only — NO `MOD_q`/`FANOUT`).
11. **`2005.12169.src`** (4 hits): clean depth-2 `QAC` parity bound (predecessor of `2504.06433`).
12. **`2008.07470.src`** (0 hits): Rosenthal 2021, depth-2 `QAC` approximate parity bound (Toffoli-only).
13. **`2612.15452.src`** (0 hits): `QNC^0` vs `AC^0[p]` relation separation.
14. **`2612.06204.src`** (0 hits): `QNC^0` vs `AC^0[p]` search separation.
15. **`quant-ph_0312208.src`** (1 file, 968 lines, FFGHZ): `6` hits (def. of `QACC(q)`; $\Omega(\log n)$ depth lower bound for `QAC` parity/fanout with $a=O(1)$ or $n^{1-o(1)}$ ancillas — NOT depth-2 `QACC[q]`).
16. **`quant-ph_0312209.src`** (2 files, 1,310 lines, FGHZ): `14` hits (`NQNC^0 = NQACC = NQP = coC=P` at **depth 5**; `eqnc.tex:269` mentions depth-2 circuits over *1- and 2-qubit gates* only).
17. **`quant-ph_0208043.src`** (3 files, 1,704 lines, Høyer–Špalek): `10` hits (constant-depth `BQNC_f^0` upper bounds for `MAJ`, `MOD`, etc.; no depth-2 lower bound).
18. **`1112.6063.src`** (1 file, 1,617 lines, Takahashi–Tani): `0` hits (exact `QNC_f^0 = QAC_f^0 = QTC_f^0` collapse; no depth-2 lower bound).

All 24 cached abstracts in `tools/.arxiv_cache/abs/` (+ `2608.15545`, `2609.01448`) were inspected directly.

## 3. Repository, Index, Preprint & Web Checks

- **`tools/novelty_grep.py`** (10 terms: `"0002057"`, `"0106017"`, `"QACC"`, `"EQACC"`, `"NQACC"`, `"BQACC"`, `"depth-2 QACC"`, `"Green-Homer-Pollett"`, `"depth 2 QACC"`, `"MOD_q"`): `5` lines across `3/139` files — all base64 PGP signature substrings (`QACC`). **`0` real hits.**
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (1,283 AIRR.SCIENCE repos): `4` hits — `direct-sum-spectral-fanout-memory-v2`, `orthogonal-spectral-fanout-memory-v2`, `qac0-toffoli-chebyshev-sharp-bounds` (`2611.34803`), `ac0-not-in-bqac0-qpoly-certificates` (`2611.34803`). All orthogonal / `QAC^0`-only.
- **`watch/snapshots/watch-3/`**: `0` hits.
- **Sibling `targets/ghmp-0106017-{nqacc-tc0,qac0-vs-qacwf0}/TARGET.md`**: disjoint (`NQACC ⊆ TC^0` refuted by `quant-ph/0312209`; `QAC^0 vs QACwf^0` and `QACwf^0 vs QTC^0` resolved by `2612.13040` and `2411.04953`).
- **`tools/isitsolved_watch.py query`** (8 queries): `6/8` HTTP `200` with **`0` hits** (`"QACC"`, `"0106017"`, `"BQACC"`, `"NQACC"`, `"EQACC"`, `"Green Homer Pollett"`); `2/8` transient HTTP `500` (`"0002057"`, `"depth-2 QACC"`).
- **Figshare `POST https://api.figshare.com/v2/articles/search`** (10 plain phrases): `"depth-2 QACC"` `0`, `"depth 2 QACC"` `0`, `"BQACC"` `0`, `"EQACC"` `0`, `"NQACC"` `1` (grade 6 eval), `"Green Homer Pollett"` `0`, `"quantum fanout majority"` `1` (nanomagnet logic), `"QACC constant rank"` `0`, `"QACC"` `10` (unrelated bio/dairy), `"quantum ACC"` `10` (unrelated). **`0` relevant.**
- **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (12 queries: `"QACC"`, `"depth-2 QACC"`, `"depth 2 QACC"`, `"BQACC"`, `"EQACC"`, `"NQACC"`, `"quantum ACC"`, `"Green Homer Pollett"`, `"0002057"`, `"0106017"`, `"depth-2 quantum circuit fanout"`, `"majority depth-2 quantum"`): ALL HTTP `200`, **`0` hits**.
- **`GET https://api.github.com/search/repositories`** (8 queries): `'"depth-2" "QACC"'` `0`, `'"0002057" quantum'` `0`, `'"0106017" quantum'` `0`; `"QACC"` `64`, `"BQACC"` `1`, `"NQACC"` `1`, `"EQACC"` `3`, `'"quantum ACC"'` `63` (top hits all unrelated software/finance/crashcourse repos). **`0` relevant.**
- **Zenodo tight quoted queries** (10 queries): `'"QACC"'` `1` (black-hole physics), all other `9` (`"BQACC"`, `"EQACC"`, `"NQACC"`, `"depth-2 QACC"`, `"depth 2 QACC"`, `"quantum ACC"`, `"0002057" AND "quantum"`, `"0106017" AND "quantum"`, `"Green" AND "Homer" AND "Pollett"`) = **`0`**.
- **Live `tools/arxiv_fetch.py query --no-cache`** (12 queries): `all:"depth-2" AND all:"QACC"` `0`, `all:"depth 2" AND all:"QACC"` `0`, `all:"depth-2" AND all:"fanout" AND all:"majority"` `0`, `all:"depth 2" AND all:"fanout" AND all:"majority"` `0`; `all:"QACC"` `6` (`quant-ph/0002057`, `0106017`, `0312209`, plus unrelated `2611.41382`, `2611.09659`), `all:"BQACC" OR all:"EQACC" OR all:"NQACC"` `3` (`0312209`, `0106017`, `0002057`), `all:"depth-2" AND all:"quantum" AND all:"MOD"` `1` (`1803.09947` Mori `NMQC_⊕`, distinct model), `all:"depth-2" AND all:"QAC"` `4` / `all:"depth 2" AND all:"QAC"` `4` (`2611.34803`, `2512.14643`, etc., Toffoli-only), `all:"0002057"` `3` (cond-mat/math.QA collisions + target), `all:"0106017"` `2` (math.GT + `0312209`).
- **`search_web`** (10 targeted queries covering depth-2 `QACC`/`BQACC`/`EQACC`/`NQACC`/`QNC_f`/`QAC_f`, Bera 2011, Takahashi–Tani, FFGHZ, FGHZ, Moore `9903046`, ECCC TR26-258 Gao–Ji–Liu simplified `PARITY ∉ QAC^0`, operator Schmidt rank / Hilbert–Toeplitz / Greater-Than, interleaved low-depth circuits, Bera–Green–Homer 2007): **`0` prior resolutions** of depth-2 `QACC[q]` constant-rank collapse or `MAJ`/`EXACT`/`MOD_p` lower bounds.

## 4. Disclosed Gaps & Scope Notes

- **OpenAlex `filter=cites:`** daily IP cap HTTP `429` until `2026-12-20T04:40Z` (single-work `/works/<id>` checks succeeded `200`, noting `OA cited=81` vs `S2 66/66` on `quant-ph/0312208` and `OA cited=15` vs `S2 14/14` on `j.ipl.2011.05.002` — recommend post-`04:40Z` `filter=cites:` re-check at Gate 3 if desired).
- **OpenCitations v2** timed out on `arXiv.quant-ph/0002057`, `arXiv.quant-ph/0106017`, `QIC2.1-3`, and `QIC4.5-6` (`10.1109/ccc.2000.856756` and `10.1016/j.ipl.2011.05.002` returned `200`, `4/4` each).
- **Transient HTTP `429`/`500`:** `S2 DOI:10.4230/LIPIcs.STACS.2018.57` (`429`), `S2 ARXIV:1906.08890` (`429`), `isitsolved` `"0002057"` and `"depth-2 QACC"` (`500`).
- **Paywalled VoRs** (`j.ipl.2011.05.002` Bera 2011, `10.1109/ccc.2000.856756`, `QIC2.1-3`, `QIC14.13-14-7`, `10.1145/1272729.1272739`) not read byte-for-byte; checked via S2 `tldr`/metadata, Crossref, OpenCitations, and arXiv preprints.
- **Model/scope alignment:** Checked `PROOF.md` (incl. `check-1` `#1124` Round 2 edits): single-qubit and $O(1)$-qubit fixed-basis measurement cleanly disclosed vs GHP's literal full-register projection formula; `MAJ_n`, `EXACT_{k,n}`, `MOD_{p,n}` (large $p$) unconditionally ruled out in `EQACC_2[q]`, `NQACC_2[q]`, and `BQACC_2[q](\gamma)` with unbounded ancillas and arbitrary $U(2)$ layers.
- **ECCC TR26-258** (Gao–Ji–Liu Oct 2026) is `PARITY ∉ QAC^0` (no `MOD_q`/`FANOUT`).
