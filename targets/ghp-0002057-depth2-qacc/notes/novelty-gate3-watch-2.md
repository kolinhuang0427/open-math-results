# Gate 3 Novelty Audit — `targets/ghp-0002057-depth2-qacc/` (`watch-2`)

- **Date (UTC):** `2026-12-20T01:28Z–01:31Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-3`, `#1125`)
- **Target:** Frederic Green, Steven Homer, & Christopher Pollett, *"On the Complexity of Quantum ACC"*, `arXiv:quant-ph/0002057v3` (*CCC 2000*, `doi:10.1109/ccc.2000.856756`, `main.tex` L2187–2190; repeated in GHMP `arXiv:quant-ph/0106017v1`, *QIC* **2**(1):35–65, 2002, `doi:10.26421/QIC2.1-3`, `qaccquant-ph.tex` L2713; **26.8 yrs**): universal constant-rank collapse $\operatorname{rank}_{\mathbb{R}}(M_C) \le \max(4, q+1)\max(4, q^2)$ and unconditional $\mathrm{MAJ}_n, \mathrm{EXACT}_{k,n}, \mathrm{MOD}_{p,n}$ lower bounds separating depth-2 $\mathsf{QACC}[q]$ from constant-depth $\mathsf{QACC}$ for all $q \ge 2$ (unbounded ancillas, arbitrary $U(2)$, `EQACC_2`/`NQACC_2`/`BQACC_2(\gamma)`, single-/$O(1)$-qubit measurement).
- **Verdict:** **`PASS`** (no prior resolution found across all checked trackers, APIs, **retried `S2`/`OC`/`isitsolved` gaps**, **5 additional `.src` scans incl. `1803.09947` & 4 `2024–2026` citers**, live arXiv, and web search)

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 141 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 13):**
   - `2` lines across `2/141` files — both base64 PGP signature substrings (`QACC`). **`0` real hits.**
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: **`0` hits** (`0002057|0106017|qacc|eqacc|nqacc|bqacc|green.homer|qic2\.1-3|856756`).
2. **`isitsolved.com` `/api/search` (closing Gate 2's `500`s!):**
   - `0002057` (`0`), `depth-2 QACC` (`0`), `QACC` (`0`), `BQACC` (`0`), `NQACC` (`0`), `EQACC` (`0`), `0106017` (`0`) — **all `200 OK`, all `0`**.
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `depth-2 QACC`, `BQACC EQACC NQACC`, `Green Homer Pollett quantum ACC`, `0002057 quantum`, `depth 2 quantum fanout majority` → **all `0`**.
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `0002057`, `0106017`, `QACC`, `BQACC`, `EQACC`, `NQACC`, `depth-2 QACC`, `fanout majority` → **all `0`**.
5. **Zenodo (quoted API):**
   - `"QACC" AND "depth"`, `"BQACC"`, `"EQACC"`, `"NQACC"`, `"0002057" AND "quantum"`, `"Green" AND "Homer" AND "Pollett"` → **all `0`**.
6. **GitHub Search API:**
   - Repositories: `"depth-2" QACC` (`0`), `0002057 quantum` (`0`), `BQACC OR EQACC OR NQACC` (`5`, unrelated Go/AD/ARN/poetry).
   - Issues: `"QACC" "depth-2"` (`23`, top 5 unrelated incl. `facebookresearch/atlas-lean/pull/9200` planned graph entries), `0002057 QACC` (`14`, top 5 unrelated DB/thesis PRs).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"QACC" AND (all:"depth-2" OR all:"depth 2" OR all:"constant-depth")` → `3` (`quant-ph/0106017v1`, `quant-ph/0002057v3`, `quant-ph/9903046v3`).
   - `all:"Hilbert" AND all:"Toeplitz" AND all:"quantum"` → no depth-2 `QACC` hits (bottom entry `2206.03029v4` LQG/random matrix; full JSON in step log).
8. **Semantic Scholar & OpenCitations v2 (closing Gate 2's `429`s & timeouts!):**
   - **`S2 DOI:10.4230/LIPIcs.STACS.2018.57`:** **`8/8` (`next=None`)** (2024–2026: `2609.40144`, `2608.04627`, `2512.08675`, `2507.20599`, `2505.08613`, `2404.18529`, `2404.06052`, `2404.06059`).
   - **`S2 ARXIV:1906.08890`:** top `50` returned (`next=50`; top 15 newest 2026 papers printed — all unrelated or `QAC^0`/shallow quantum advantage).
   - **`S2 ARXIV:1803.09947`:** **`5/5` (`next=None`)** (`2611.32163`, `2404.18104`, `2212.03668`, `2211.01252`, `2203.09965`).
   - **`S2 DOI:10.1016/j.ipl.2011.05.002`:** **`14/14` (`next=None`)** (matches Gate 2).
   - **`OC doi:10.26421/QIC2.1-3`:** `21` (HTTP `200`, count matches CR `is-ref=21`).
   - **`OC doi:10.26421/QIC4.5-6`:** `47` (HTTP `200`).
9. **Full `.src` Scans of 5 Additional Close/Recent Papers + Verbatim Confirmation:**
   - **`1803.09947.src`** (Ryuhei Mori, *Periodic Fourier Representation of Boolean Functions*): `NMQC_⊕` is non-adaptive MBQC / multipartite Bell correlation representation `cos(pi * sum phi_S prod x_i)` with classical parity feedforward — distinct model from `QACC_2[q]`.
   - **`2611.32163.src`** (*Low-Degree Torus Approximations of the AND Function and ACC^0 Circuits*): `0` hits.
   - **`2608.04627.src`** (*Efficient Depth–Ancilla Tradeoffs for Hamming Weight Computation*): `0` hits.
   - **`2601.03243.src`** (*QAC0 Contains TC0 (with Many Copies of the Input)*): `5` hits (only intro citing `qacc` / `QAC^0[p] = QACC^0`, orthogonal).
   - **`2404.06052.src`** (*Shallow Quantum Circuit Implementation of Symmetric Functions With Limited Ancillary Qubits*): `0` hits.
   - **`quant-ph_0106017.src`** (`qaccquant-ph.tex:L2713`): verbatim match confirmed (`of small depth \QACC circuits (depth 2, for example).`).
10. **Web Search (`search_web`, 3 queries):**
    - Verified `Bera–Green–Homer`, `10.1016/j.ipl.2011.05.002` (Bera 2011 *IPL* 111(15):723–726), and `"depth-2" ("QACC" OR "QNC_f" OR "QAC_f" OR "fanout") ("majority" OR "EXACT" OR "MOD_p" OR "Schmidt rank")` → `0` prior resolutions.

## Disclosed Gaps / Limits

- **OpenAlex `filter=cites:`:** daily IP cap `429` (resets `04:40Z`), mitigated by `S2 next=None` across 16 papers (14 in Gate 2 + `STACS.2018.57` `8/8` + `1803.09947` `5/5`) and `OC` counts (`21` on `QIC2.1-3`, `47` on `QIC4.5-6`).
- **`S2 ARXIV:1906.08890`:** `next=50` (only top 50 retrieved; newest 15 printed).
- **Paywalled VoRs** (`j.ipl.2011.05.002`, `ccc.2000.856756`, `QIC2.1-3`, `QIC14.13-14-7`, `1272729.1272739`) cleared via arXiv `.src`, metadata, `OC`, `S2`, and `search_web` — not read byte-for-byte.
- **Scope note:** As flagged in `AUDIT.md` §3, results apply to single-/$O(1)$-qubit fixed-basis measurement (distinct from full-register projection).
