# Gate 3 Final Novelty Receipt — `aaronson-0402095-szk-bqp-qpoly`

- **Checked UTC:** `2026-12-12T00:34:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (**0 published/preprint proofs** for Theorem 1 `SZK^A ⊄ BQP^A/qpoly` or the simultaneous oracle; **explicit prior-art disclosure carried forward** for Theorem 2 `UP ∩ coUP ⊄ BQP/qpoly` overlap with `arXiv:2608.29493` and informal `Complexity-Zoology` personal-comm note `[Scott-in-person-mar-24]`)
- **Exact Statement:** Scott Aaronson, *Limitations of Quantum Advice and One-Way Communication*, `arXiv:quant-ph/0402095v5` (CCC 2004; *Theory of Computing* 1(1):1–28, 2005, `doi:10.4086/toc.2005.v001a001`), §6 ll. 2048–2053: classical Boolean oracles (in fact a single oracle w.p. 1) relative to which $\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ and $\mathsf{UP}^A \cap \mathsf{coUP}^A \subseteq \mathsf{NP}^A \cap \mathsf{coNP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 282 `github/` and `watch-3` Sweep 2 `discovered/`):**
   - Terms: `"0402095" "v001a001" "2608.29493" "BQP/qpoly" "qpoly" "SZK" "Complexity-Zoology" "cocap"` -> `19` lines across `13/451` files (all unrelated: `joshlf/pnp` `BQP/qpoly ⊆ PP/poly` & `SZK ⊆ AM`, `LeanCert` `QPoly.lean`, `isitsolved` sibling `IIS-C-3982` `QMA/qpoly ⊆ PSPACE/poly`, etc.). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"0402095" "BQP/qpoly" "2608.29493" "SZK" "NISZK"` -> `0402095`/`2608.29493` empty `{}`; `BQP/qpoly`/`SZK`/`NISZK` return only unrelated open problems (`IIS-O-0183`, `IIS-O-7206`, `IIS-O-0007`, `IIS-O-7210`, `IIS-O-0082`, `IIS-O-0345`, `IIS-O-0083`). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `qpoly|quantum advice|0402095|2608\.29493|set equality` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:SZK OR all:NISZK) AND (all:qpoly OR all:"quantum advice")'` -> `0` results.
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex — closing Gate 2's OA listing gap!):**
   - **`doi:10.4086/toc.2005.v001a001` (*ToC* 2005):** `CR=64`, `OC=78`, `OA=143` (`W2611161794`):
     - `default.search:SZK` (**14/14 fetched**): checked all 14 titles/years; inspected HTML of `2603.00544v1` (`SZK=0, NISZK=0, BQP/qpoly=0`) and `1805.08577v1` (`PDQP/qpoly=ALL`, only quotes `SZK ⊆ PDQP` and asks `SZK/rpoly = ALL?`, `NISZK/rpoly = ALL?`). **0 collisions.**
     - `default.search:NISZK` (**1/1 fetched**): `1805.08577` (checked above). **0 collisions.**
     - `default.search:coNP` (**11/11 fetched**): checked all 11 titles; inspected abstract of `2609.40107` (Classical Shadow Validity, orthogonal). **0 collisions.**
     - `publication_year:2024-2026` (**28/28 fetched**): checked all 28 titles; inspected HTML of `2610.03377v1` (`SZK=0, BQP/qpoly=0, coNP=0, coUP=0`) and abstract of `2609.26678` (strong selective direct products, orthogonal). **0 collisions.**
   - **Dependencies & overlaps:**
     - `arXiv:2608.29493` (*Quantum Pessiland*, Aug 2026, Chen–Morimae–Yamakawa): `OA W7204903492 cited=1`. Abstract confirmed: shows **both** a quantum oracle and a classical oracle relative to which `UP ∩ coUP` is hard on average against `QPT` with quantum advice (`BQP/qpoly`). Gate 2 verified HTML `\bSZK\b = 0`.
     - `arXiv:1312.1027` (Zhandry 2015 Set Equality): `OA W1763960172 cited=183`; `default.search:qpoly` -> `0` hits.
     - `arXiv:2210.06693` (Liu 2023): `OA W4365935408 cited=27` (method ref).
6. **Live GitHub Search (`gh search`):**
   - `code '"SZK" "BQP/qpoly"'`, `code '"quant-ph/0402095" "SZK"'`, `code '"NISZK" "BQP/qpoly"'` -> `0` hits (note `RJSanders/Complexity-Zoology` unreferenced `[Scott-in-person-mar-24]` already flagged by Gate 2).
7. **Web Search (`google_search`, 4 queries):**
   - `"SZK" "BQP/qpoly" OR "BQP/qpoly" "zero knowledge"`
   - `"cocap" "NISZK" "BQP/qpoly" OR "Aaronson" "Complexity Zoo" "BQP/qpoly"`
   - `"statistical zero knowledge" "quantum advice" "oracle"`
   - `"1312.1027" "quantum advice" OR "qpoly" OR "Set Equality" "SZK"`
   - Result: **0 published/preprint proofs of `SZK^A ⊄ BQP^A/qpoly`.**

## Uncovered Gaps & Required Disclosures for `RESULTS.md`

- **Prior-art overlap on Theorem 2:** Chen–Morimae–Yamakawa (*Quantum Pessiland*, `arXiv:2608.29493`, Aug 2026) already obtains a classical oracle where `UP ∩ coUP` is hard on average against `BQP/qpoly` (must be cited alongside Theorem 2; `SZK = 0` in that paper).
- **Informal note:** `RJSanders/Complexity-Zoology` (2020) lists unreferenced `[Scott-in-person-mar-24]` for `cocap.NISZK osep BQP/qpoly` with no public proof or reference archived.
- Older pre-2024 `OA` citers of `ToC 2005` not matching `SZK`/`NISZK`/`coNP` (and paywalled full texts such as `10.1007/978-3-030-34578-5_21` and `2012` thesis *The complexity of joint computation*) were not read in full.
- Note `AUDIT.md` §3's 4 minor precision notes.
