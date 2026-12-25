# Gate 3 Final Novelty Audit — `schubert-csl2015.128-single-assign-im`

- **Reviewer:** `watch-3` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-4`)
- **UTC:** `2026-12-25T09:37:30Z`
- **Verdict:** **`PASS`** — `0` prior proofs of intersection closure (or equivalence via $R' = \mathcal{P}(R) \setminus \{\emptyset\}$) for single-assignment inhabitation machines (*CSL 2015* §3.4) found. Closed Gate 2's **`OpenAlex`** delta (`W2267324769 11/11`, `rem=738`), uncovering two previously unlisted citers — **Marynissen–Passchyn–Bogaerts (2018)** (`NMR 2018` 220 pp. proceedings PDF, **downloaded & `PDFKit`-scanned clean**) and **Espírito Santo & Sousa (2024)** (*CICM 2024* Springer chapter, summary checked clean: partial proof terms / focusing & intercalation).

## 1. Primary Source & Scope Confirmation

- **Primary source:** Aleksy Schubert, Wil Dekkers, and Henk P. Barendregt, *"Automata Theoretic Account of Proof Search"*, *CSL 2015*, *LIPIcs* **41**:128–143 (`doi:10.4230/LIPIcs.CSL.2015.128`, `CC-BY 3.0`, pure OA, no journal extension).
- **Scope note (matching `TARGET.md` & `AUDIT.md`):** Resolves §3.4 (p. 139) single-assignment IMs (`|R_0|, |W_0| ≤ 1`, Def. 8) under intersection (and equivalence with multiple-assignment IMs, $|R'| = 2^{|R|} - 1$); §4 Def. 16 one-operation IMs (`|R_0| + |W_0| ≤ 1`) and §5 substitution/cylindrification remain separate and unclaimed.

## 2. Citation Graph Verification (Closing Gate 2's `OpenAlex` Delta)

- **`OpenAlex` (`W2267324769`, `filter=referenced_works:W2267324769&per_page=100`, `rem=738`):** **`11/11`** returned (covering all `9/9` Gate 2 `S2` works, with `Zielenkiewicz & Schubert 2017` *LOPSTR'16* Springer + `2021` *JLC* listed separately, plus **2 new works absent from `S2`**:
  1. **Schubert, Urzyczyn, Zdanowski (2025)**, *JSL* (`10.1017/jsl.2025.10090`, preprint `arXiv:2405.05670` already scanned clean in G2).
  2. **NEW — Espírito Santo & Sousa (2024)**, *Partial Proof Terms in the Study of Idealized Proof Search*, *CICM 2024*, `doi:10.1007/978-3-031-66997-2_16` (paywalled Springer chapter; `search_web` summary confirms partial proof-term rewriting connecting focusing and intercalation, unrelated to IM register-assignment closure).
  3. **Zielenkiewicz & Schubert (2021)**, *JLC* (`10.1093/logcom/exab069`): `academic.oup.com` PDF URL returned `HTTP 403` (stopped immediately; `arXiv:1608.05698` checked clean in `TARGET.md`).
  4. **Espírito Santo, Matthes, Pinto (2021)**, *APAL* (`arXiv:1602.04382` scanned clean in G2).
  5. **Urzyczyn (2021)**, *LIPIcs.TYPES.2020.11* (scanned clean in G2).
  6. **Alves & Broda (2019)**, *ENTCS* 344:25–45 (`10.1016/j.entcs.2019.07.003`; ScienceDirect `HTTP 403` in G2 addendum).
  7. **Espírito Santo, Matthes, Pinto (2018)**, *MSCS* (`arXiv:1604.02086` scanned clean in G2).
  8. **Alves & Broda (2018)**, *LIPIcs.FSCD.2018.5* (p. 15 checked clean in `TARGET.md`).
  9. **NEW — Marynissen, Passchyn, Bogaerts (2018)**, *Consistency in Justification Theory*, *NMR 2018* (`https://lirias.kuleuven.be/retrieve/20ebc203-806c-418c-8fab-e8ba95042d28`, `HTTP 200`, `2,852,938 B`, **220 pp., `629,380` chars, `PDFKit`-scanned clean**): `single-assignment=0`, `multiple-assignment=0`, `open question=0`, `2^=0` (`closed under` hits are Coq pumping lemma for CFLs only).
  10. **Zielenkiewicz & Schubert (2017)**, *LOPSTR 2016* Springer (`10.1007/978-3-319-63139-4_20`, conf version of `arXiv:1608.05698`).
  11. **Alves & Broda (2017)**, *Inhabitation machines: determinism and principality* (*NCMA 2017*): both `repositorio.inesctec.pt` OA URLs (`server/api/core/bitstreams/73f174e3-.../content` and `bitstream/123456789/5230/1/P-00M-YM5.pdf`) timed out (`HTTP 0`).
- **`OpenCitations` (`OCv2`, `10.4230/LIPIcs.CSL.2015.128`):** `HTTP 200`, `0`.
- **`Semantic Scholar`:** Gate 2 + addendum closed `S2 DOI 9/9` (not re-queried).

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "CSL.2015.128" "inhabitation machine" "single-assignment" "multiple-assignment"`:** `# 0 lines across 0/677 files in 0.08s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'CSL.2015.128'` -> `{}`; `'inhabitation machine'` -> `{'report': 3}` (unrelated: Erdős 172 Lean audit, Erdős #52).
- **`lefttosolve.com`:** `'CSL.2015.128'` (`11`), `'inhabitation machine'` (`100`) — fuzzy noise.
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"CSL.2015.128"` (`35346313`, remote sensing), `"inhabitation machine" intersection` (`35439211`, algorithm metrics comparison).
- **`Zenodo`:** `"CSL.2015.128"` (`0`), `"inhabitation machine" intersection` (`18,602`, road/autonomous intersection noise).
- **`DataCite`:** `"CSL.2015.128"` (`0`), `"inhabitation machine" intersection` (`HTTP 0` timeout).
- **`HAL`:** `0` across both queries.
- **`GitHub Issues`:** `"CSL.2015.128"` (`0`), `"inhabitation machine" intersection` (`2`, both inspected: `lalalune/ArkLib#304` BCIKS20, `uds-psl/coq-library-undecidability#205` *"Add Intersection Type related problems"* — unrelated).
- **`arXiv API`:** `HTTP 429` (`14 B`, stopped immediately).

## 4. `search_web` Queries (3 fresh queries, all clean)

1. `"Inhabitation machines: determinism and principality" "Alves" "Broda" pdf OR "up.pt" OR "sigplan" OR "researchgate"` -> no alternate OA PDF found beyond timed-out `inesctec.pt`.
2. `"Pre-grammars and Inhabitation for a Subset of Rank 2 Intersection Types" "Alves" "Broda" pdf OR "up.pt" OR "repositorio-aberto" OR "sciencedirect"` -> ScienceDirect (`403` in G2 addendum).
3. `"Automata Theoretic Account of Proof Search" "Schubert" ("2022" OR "2023" OR "2024" OR "2025" OR "2026")` -> only `CSL 2015` itself.
4. `"Partial Proof Terms in the Study of Idealized Proof Search" "Espírito Santo" "Sousa" ...` -> *CICM 2024* focusing/intercalation summary confirmed unrelated.

## 5. Disclosed Residuals

1. **`Alves & Broda (2017)` (*NCMA 2017*):** both `repositorio.inesctec.pt` bitstream URLs timed out (`30s` / `20s`).
2. **`Alves & Broda (2019)` (*ENTCS* 344:25–45):** ScienceDirect PDF `HTTP 403` (stopped in G2 addendum).
3. **`Zielenkiewicz & Schubert (2021)` (*JLC* `exab069`):** OUP PDF `HTTP 403` (stopped; preprint `arXiv:1608.05698` checked clean in `TARGET.md`).
4. **`Espírito Santo & Sousa (2024)` (*CICM 2024*):** paywalled Springer chapter (summary checked clean).
5. **Note on `OA` count:** `W2267324769` returned `11/11` (down 1 from `cited=12` noted in G2 addendum; likely index deduplication).
6. **`arXiv API 429` (stopped), `DataCite` phrase timeout, `DBLP`/`ECCC` skipped.**
