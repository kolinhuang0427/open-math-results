# Gate 2 Novelty Check — `fujii-1509.07276-dqc1-one-clean-qubit` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T08:42:53Z`–`2026-12-21T08:44:10Z`
- **Watcher:** `watch-2` (independent of author `attack-2` and `check-2`; corroborates and extends Step-0 `notes/lit-step0-dqc1-lit.md`)
- **Target:** K. Fujii, H. Kobayashi, T. Morimae, H. Nishimura, S. Tamate, S. Tani, *"Power of Quantum Computation with Few Clean Qubits"*, `arXiv:1509.07276v1` (*ICALP 2016*, LIPIcs Vol. 55, pp. 13:1–13:14, `doi:10.4230/LIPIcs.ICALP.2016.13`), §8 Conclusion **Open Problem 1** (`DQCk.tex` L5663–5670, both one-sided and two-sided exponential error reduction using 1 clean qubit).
- **Verdict:** **`PASS`** (zero prior resolutions found; independently scanned `2506.16324` *Quantum Catalytic Space*, `2001.03636`, `1807.07762`, `2611.05046`, `2610.06812`, `2609.40144`, `2509.20183`, resolved all 3 remaining `OCv2` *Quantum* DOIs via CrossRef, checked HexagonMath `2612.03484` & GitHub `physics-commons#4071`, and swept technique synonyms `commutator`/`Barenco`/`dirty ancilla`).

## 1. Local, Live arXiv & Technique-Overlap `.tex` Scans

- **`tools/novelty_grep.py`** (`1509.07276`, `1409.6777`, `ICALP.2016.13`, `DQC1`, `BQ1P`, `RQ1P`, `one clean qubit`, `few clean qubits`): `1` unrelated hit across `1/300` files (our own reported `kl99-9909094-qswe-dqc1-complete`).
- **`tools/isitsolved_watch.py query --no-fail`**: `1509.07276` (`{}`), `DQC1` (`{}`), `1409.6777` (`{}`), `clean qubit` (`1` unrelated: Bitcoin key breaking).
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `8/8`, `comment`/`journal_ref` inspected verbatim): `1509.07276v1` (`upd=2015-09-24`, `cmt='44 pages + cover page; the results in Section 8 are overlapping with the main results in arXiv:1409.6777'`, `jref='... ICALP 2016, pp. 13:1-13:14'`), `1409.6777v2` (*PRL 120, 200502*), `2205.13454v3` (*Quantum 7, 1060*), `2509.20183v3`, `2510.06385v3`, `2609.40144v1`, `2610.06812v1`, `2611.05046v1`.
- **`tools/arxiv_fetch.py query` synonym & technique sweeps (`rc=0`):**
  - `all:"error reduction" AND (all:"DQC1" OR all:"one clean qubit" OR all:"few clean qubits")` -> `2` (`1509.07276v1`, `1807.07762v2` `.tex`-scanned below).
  - `all:"BQ1P" OR all:"RQ1P" OR all:"coRQ1P"` -> `0`.
  - `(all:"dirty qubit" OR all:"dirty qubits" OR all:"dirty ancilla") AND (all:"DQC1" OR all:"one clean qubit" OR all:"commutator")` -> `2` (`2608.13099v1` formal ancilla safety; `2506.16324v1` `.tex`-scanned below).
  - `all:"1509.07276"` -> `0`; `all:"Barenco" AND (all:"DQC1" OR all:"one clean qubit" OR all:"few clean qubits")` -> `0`.
  - `all:"commutator" AND (all:"one clean qubit" OR all:"few clean qubits")` -> `1` (`2001.03636v2` `.tex`-scanned below).
- **Direct `.tex`/`.bbl` scans (`tools/arxiv_fetch.py eprint`):**
  - **`2506.16324v1`** (*Quantum Catalytic Space*, June 2025 — `11` files, `sections/CL_in_DQC1.tex` read): explicitly states error boosting *"is not known to be possible in the one-clean qubit model, as such a machine can only reliably run once"* (confirms open!).
  - **`1807.07762v2`** (*The Power of One Clean Qubit in Communication Complexity* — `2` files): notes standard error reduction fails in one-clean-qubit model; communication complexity only.
  - **`2001.03636v2`** (*Pinned QMA*, Oct 2020 — `2` files): cites Fujii 2018 / stoqAQC only; `0` hits on error reduction.
  - **`2611.05046v1`** (`0` hits), **`2610.06812v1`** (`L184` notes $\tfrac{1}{2}\mathsf{BQP}_1$ subsumes $\mathsf{DQC}_1$; `L1116` unrelated test amplification), **`2609.40144v1`** (`0` hits), **`2509.20183v3`** (`L463` block-encoding remark only).

## 2. Citation Endpoints, Registries, GitHub & Web Checks

- **DataCite (`HTTP 200`):** `10.4230/LIPIcs.ICALP.2016.13` -> `citationCount=0`.
- **OpenCitations v2 (`HTTP 200`):** `10.4230/LIPIcs.ICALP.2016.13` (`6`: `1711.10605`, `q-2023-07-13-1060`, `physrevlett.120.200502`, plus 3 *Quantum* DOIs resolved via CrossRef below — all distinct), `10.48550/arXiv.1509.07276` (`0`), `10.1103/PhysRevLett.120.200502` (`48`).
- **CrossRef single-DOI (`HTTP 200`):** `10.22331/q-2020-09-24-329` (*Additive-error fine-grained quantum supremacy*), `10.22331/q-2020-05-11-264` (*How many qubits are needed for quantum computational supremacy?*), `10.22331/q-2018-11-15-106` (*Merlin-Arthur with efficient quantum Merlin...*).
- **OpenAlex single-work (`HTTP 200`):** `W2263356273` (`cited_by_count=16`, `2026:2, 2025:1, 2024:1, 2023:1`).
- **GitHub REST API (`HTTP 200`):** `trureturing` `0`, `solved-conjectures` `0`, `truth-mines` `0`, `"1509.07276"` `0`, `"DQC1" "error reduction"` `0`; `OpenRSI-Foundation/physics-commons` exact `"DQC1"` -> `1` (`#4071`, `PC-9332`, gapped clique homology — distinct; broader `OR` query returned `12` unrelated physics issues).
- **HexagonMath (`HTTP 200`):** `1509.07276` (`0`), `one clean qubit` (`0`), `few clean qubits` (`0`), `DQC1` (`1`: `2612.03484` *Reset-amortized IQP sampling and DQC1 trace estimation on a superconducting processor...*, hardware experiment, distinct).
- **Zenodo (`HTTP 200`, `curl --max-time 8`):** `"1509.07276"` `0`, `"ICALP.2016.13"` `0`, `"one clean qubit" "error reduction"` `436` noise hits (top 5 unrelated; `#25008559` is approximate stabilizer rank).
- **Figshare (`HTTP 200`):** `1509.07276` (`5` numeric FPs), `Power of Quantum Computation with Few Clean Qubits` (`1` photocatalysis FP), `DQC1 error reduction` (`0`).
- **`search_web` (3 targeted queries):** commutator/Barenco/dirty error reduction + DQC1, Shtetl-Optimized / CSTheory SE / QC SE / MathOverflow, 2017–2026 follow-ups -> `0` prior resolutions found.

## 3. Disclosed Residuals & Uncovered Sources (for Blind Audit / Gate 3)

- **Semantic Scholar:** `HTTP 429` on fresh retry (`DOI:10.4230/LIPIcs.ICALP.2016.13`, `ARXIV:1509.07276`); note `dqc1-lit` (`notes/lit-step0-dqc1-lit.md`) already swept **`29/29`** on `10.4230/LIPIcs.ICALP.2016.13` and **`68/68`** on `1409.6777`/`PRL 120.200502`.
- **OpenAlex `filter=cites:W2263356273`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; `c=16 < S2 29/29`).
- **CrossRef `10.4230/LIPIcs.ICALP.2016.13`:** `404` (DataCite-registered; `DataCite` `200`, `0`).
- **Not accessed / unqueried:** `DBLP` (Anubis bot challenge noted in `dqc1-lit`, not bypassed), `Google Scholar`, `OEIS` (no integer sequence in statement).
