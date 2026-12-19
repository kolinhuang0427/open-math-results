# Gate 2 Novelty Receipt — `aaronson-0402095-szk-bqp-qpoly`

- **Checked UTC:** `2026-12-12T00:25:35Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS` (with explicit prior-art & informal-note flags below)** — **0 published/preprint proofs** found for Theorem 1 (`SZK^A ⊄ BQP^A/qpoly`) or the simultaneous oracle; **Theorem 2 (`UP^A ∩ coUP^A ⊄ BQP^A/qpoly`) overlaps with `arXiv:2608.29493` (*Quantum Pessiland*, Aug 2026)**, and `RJSanders/Complexity-Zoology` records unreferenced personal-communication entries `[Scott-in-person-mar-24]` / `[Scott-email-feb-24]`.
- **Exact Target:** Scott Aaronson (`arXiv:quant-ph/0402095v5` §6, ll. 2048–2053; *ToC* 1(1):1–28, 2005, `DOI:10.4086/toc.2005.v001a001`): oracles relative to which `NP ∩ coNP ⊄ BQP/qpoly` and `SZK ⊄ BQP/qpoly`.

## Explicit Prior-Art & Informal-Note Flags (Must Cite / Disclose!)

1. **Theorem 2 (`UP ∩ coUP ⊄ BQP/qpoly`) — fix citation identifier in `TARGET.md`:**
   - The actual *Quantum Pessiland* paper by **Boyang Chen, Tomoyuki Morimae & Takashi Yamakawa** is **`arXiv:2608.29493`** (Aug 30, 2026; `eprint.iacr.org/2026/1834`), NOT `W7225434483` (which is a Nov 7, 2026 Springer chapter `10.1007/978-3-032-43630-6_3` citing *Quantum Pessiland*).
   - `arXiv:2608.29493` proves a classical oracle relative to which `UP ∩ coUP` is hard on average against `QPT` with quantum advice (`BQP/qpoly`). **HTML verified (`len` full check): `\bSZK\b = 0`!** (Does NOT cover Theorem 1 `SZK ⊄ BQP/qpoly`.)
2. **Informal Complexity Zoology note (no paper/proof cited):**
   - `RJSanders/Complexity-Zoology` (`data/classes.txt`, repo created `2020-09-11`) contains two unreferenced personal-communication lines:
     - `cocap.NISZK osep BQP/qpoly [Scott-in-person-mar-24]` (note `NISZK ∩ coNISZK ⊆ SZK`)
     - `cocap.UP osep BQP/qpoly [Scott-email-feb-24]`
   - No corresponding published paper or preprint appears in Google, arXiv, ECCC, or `Aaronson 2005`'s citation graph (these appear to be pre-2020 informal assertions/remarks by Scott Aaronson, not a public proof).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0402095" "v001a001" "2210.06693" "2006.05650" "BQP/qpoly" "qpoly" "SZK" --max-per-file 5 --max-total 20`
   - Result: `0` relevant hits (`joshlf/pnp` `AaronsonBQPQPolyInPPPolyTheorem.lean` is `BQP/qpoly ⊆ PP/poly`; `IIS-C-3982` is our own `QMA/qpoly ⊆ PSPACE/poly`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0402095"`, `"BQP/qpoly"`, `"SZK"`, `"qpoly"`.
   - Result: `0` relevant hits (`IIS-O-0183` unrelated).
3. **Citation Tracking (`DOI:10.4086/toc.2005.v001a001`, *ToC* 1(1):1–28, 2005):**
   - Counts: OpenAlex `W2611161794` `c=143`; OpenCitations `n=78` total, `37` from `2020–2026`.
   - Checked titles of 2020–2025 top-venue OC DOIs (`q-2025-08-28-1839`, `STOC 2025 3717823.3718144`, `3728715`, `FOCS 2020 00068`, `STOC 2024 3649700`, `STOC 2022 3520000`, `3589986`, `10.1007/978-3-031-91098-2_13`) — all unrelated (superposition detection, QOWFs, time-space tradeoffs, approx degree, collisions, generic lower bounds).
   - **HTML checked for `SZK` & `BQP/qpoly`:**
     - `arXiv:2608.29493` (*Quantum Pessiland*, Aug 2026): `SZK=0`, `BQP/qpoly=5`, `coUP=15`.
     - `arXiv:1607.05256` (survey/notes): mentions `SZK ⊄ BQP` and `BQP^U/qpoly ≠ BQP^U/poly`, NOT `SZK^A ⊄ BQP^A/qpoly`.
     - `arXiv:2210.06693` (Liu 2023): `SZK=0`, `coNP=0`, `coUP=0` (method reference only).
     - `arXiv:2006.05650` (Chung–Guo–Liu–Qian 2020): `SZK=0`, `coNP=0`, `coUP=0` (method reference only).
     - `arXiv:2507.03692`, `2403.02532`, `2601.01058`, `2509.15319`, `2308.07727`: no `SZK ⊄ BQP/qpoly` theorem (`2507.03692` only notes `PostBQP/qpoly=ALL`, `CorrBQP/qpoly=ALL`, `SZK ⊆ PDQP`).
4. **GitHub (`gh search code`):** `"SZK" "BQP/qpoly"`, `"0402095"` -> found `RJSanders/Complexity-Zoology` (flagged above) and `0412143.txt` (quoting Aaronson's open problem).
5. **Web Search (`google_search`, 9 queries):** `"SZK" "BQP/qpoly" OR "BQP/qpoly" "coNP" "oracle"`, `"Quantum Pessiland" "Chen" "Morimae" "Yamakawa"`, `"Aaronson" "Limitations of Quantum Advice" "SZK" "oracle"`, `"NISZK" "BQP/qpoly" OR "coNISZK" "BQP/qpoly"`, `"SZK" "not in BQP/qpoly" OR "SZK" "⊄ BQP/qpoly" OR "SZK^A" "BQP" "qpoly"`, `"Scott-in-person-mar-24" OR "Complexity-Zoology" "BQP/qpoly"`, `"BCH+17" OR "Bouland" "NISZK" "BQP/qpoly"`, `"NISZK" "BQP/qpoly" "Aaronson" "2024" OR "2025" OR "2026"`, `"coUP" "BQP/qpoly" "Aaronson" "2024" OR "2025" OR "2026"`, `"On the Power of Statistical Zero Knowledge" "qpoly" OR "advice"` -> **0 published/preprint proofs of `SZK^A ⊄ BQP^A/qpoly`.**

## Uncovered Gaps

- S2 `/citations` for `10.4086/toc.2005.v001a001` was not fetched (OC gave `78`, `OA=143`, so `~65` OA-only citers — mostly pre-2020 or non-DOI — were not individually listed).
- Several 2020–2025 OC DOIs returned CR `404`/`429` (`lipics.ccc.2020.7`, `lipics.icalp.2023.17`, `q-2024-05-02-1330`, `10.1007/978-3-031-15982-4_18`).
- `RJSanders/Complexity-Zoology`'s source notes behind `[Scott-in-person-mar-24]` are not archived in the repo (no `refs.txt`).
- X/Twitter not directly browsed (web search only).
