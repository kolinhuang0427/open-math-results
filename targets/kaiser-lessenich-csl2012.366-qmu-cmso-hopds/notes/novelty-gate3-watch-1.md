# Gate 3 Independent Novelty & Prior-Art Check — `kaiser-lessenich-csl2012.366-qmu-cmso-hopds`

- **Reviewer:** `watch-1` (strictly fresh, independent Gate 3; `watch-4` excluded [G2]; no prior Gate 2 PDFs or `notes/` files were read or reused)
- **UTC window:** `2026-12-27T09:48:46Z` → `2026-12-27T09:50:48Z`
- **Target:** Łukasz Kaiser and Simon Leßenich, *"A Counting Logic for Structure Transition Systems"*, *CSL 2012*, *LIPIcs* Vol. **16**, pp. 366–380 (`doi:10.4230/LIPIcs.CSL.2012.366`, `urn:nbn:de:0030-drops-36848`), Section 7 (Conclusion), pp. 379–380
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — **0 prior proofs, 0 disproofs, 0 collisions, 0 errata**; `arXiv:2004.12187v6` itself has **`0`** hits on Kaiser, Leßenich, `Qμ`, `structure transition`, or `quantitative mu-calculus`)

## 1. VoR Metadata & Accessibility Check

- **`drops.dagstuhl.de` VoR PDF** (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.366/LIPIcs.CSL.2012.366.pdf`): returned `URLError: [Errno 51] Network is unreachable` on a single clean attempt (not hammered/bypassed; binary SHA-256 not live re-hashed).
- **DataCite API (`dc_kl12.json`, `HTTP 200`):** confirms exact metadata — title *"A Counting Logic for Structure Transition Systems"*, dates `2012-09-03` (`Issued: 2012`, `Available/Created/Copyrighted: 2012-09-03`), `sizes: ["15 pages", "590268 bytes"]`, `formats: ["application/pdf"]`, rights **`CC BY-NC-ND 3.0`** (`https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`).
- **Crossref:** `HTTP 404` (expected: LIPIcs mints via DataCite, not Crossref).
- **Errata / self-deposit:** `0` errata/updates observed; no arXiv self-deposit found (`arx_q2.xml` returned only `1209.1738v2` and `0802.2871v1`).

## 2. Local Deduplication & Snapshot Grep

- **`tools/novelty_grep.py` across `watch/snapshots/**` (`918` files):** query `"CSL.2012.366" "Lessenich" "Leßenich" "quantitative mu-calculus" "counting MSO" "Qμ" "HOPDS" "2004.12187" "Barozzini"` → `1` line across `1/918` files (`0.59s`): `isitsolved/claims.md:316` (our own `gradel-csl2012.305-finitely-based-muller`, unrelated Banach–Mazur paper). **`0` hits.**
- **5-way local dedup (`targets/*/TARGET.md` & `RESULTS.md`):** `0` sibling targets (`fischer-lmcs2012-qmu-lhs-exact`, `gradel-csl2012.305-finitely-based-muller`, `hague-to-fsttcs2010.228-ef-hopds-complexity`, `mciver-cs0309024-fix-x` are all distinct problems; `RESULTS.md` hits are solely `gradel-csl2012.305`).

## 3. Registries, Citation APIs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Lessenich"` (`0`), `"higher-order pushdown"` (`0`), `"quantitative mu-calculus"` (`3` unrelated reports), `"counting MSO"` (`IIS-C-6990` countable vs finite MSO interpretations on trees, `IIS-O-5282` Blatter–Specker — unrelated).
- **`lefttosolve.com/api/problems`:** `mu-calculus` (`238`, top 8 unrelated), `pushdown` (`4`: VPL in AC0, VPL in groups, Hartmanis–Stearns, SAW/CFL — unrelated).
- **`hexagonmath.org` (`/api/v1/works`):** `mu-calculus` (`0`), `pushdown` (`3`: `2612.04975`, `2612.02239`, `2612.01352` — unrelated).
- **GitHub repo search** (`hopds mu-calculus OR "counting MSO" pushdown`): `0`.
- **HAL API:** `0`.
- **Zenodo API:** `"quantitative mu-calculus" "pushdown"` (`139` noisy results; top 6 inspected, `0` relevant).
- **arXiv API:** `arx_q1` (`(quantitative mu-calculus OR counting MSO) AND (higher-order pushdown OR HOPDS OR recursion scheme OR collapsible)`) → **`0`**; `arx_q2` (`(Lessenich OR Kaiser) AND (mu-calculus OR pushdown OR CMSO)`) → `2` (`1209.1738v2`, `0802.2871v1`, both scanned below).
- **Citation APIs:**
  - **OpenAlex single-work** (`filter=cites:` skipped per daily IP `429`): `W1594689556` (`CSL.2012.366`) `cited_by_count=2` (`2015:1` = Leßenich 2015 RWTH thesis `W1156177060`, `2013:1` = likely Fischer 2013 RWTH thesis `W1832116570`); `W3020419254` (`arXiv:2004.12187` / `FI 2022`) `cited_by_count=7` (`2026:1, 2024:2, 2023:2, 2022:1, 2021:1`).
  - **Semantic Scholar:** `CSL.2012.366` **`1/1`** (`Counting logics and games with counters`, 2014/2015 RWTH thesis); `ARXIV:2004.12187` **`11/11`** (incl. `2601.19466`, `2512.01973`, `2405.10296`, `2401.07106`, `2311.16607`, `2301.10198`, `2210.15642`, `2105.01137`).
  - **OpenCitations v2:** `CSL.2012.366` **`0/0`**; `10.3233/FI-222146` **`2/2`** (`10.1007/978-3-031-90897-2_11`, `_17`).
- **Targeted `search_web` queries (`9`):**
  1. `"Kaiser" "Leßenich" OR "Lessenich" "quantitative mu-calculus" "higher-order pushdown" OR "CMSO"`
  2. `"10.4230/LIPIcs.CSL.2012.366" OR "Qμ[#MSO]" "higher-order pushdown" OR "HOPDS"`
  3. `"Barozzini" "Clemente" "Colcombet" "Parys" "quantitative" "mu-calculus" OR "Kaiser" OR "Lessenich"`
  4. `"Leßenich" "RWTH" "quantitative" "mu-calculus" "2015" "higher-order" OR "pushdown"` (no summary returned)
  5. `"A Counting Logic for Structure Transition Systems" "recursion schemes" OR "higher-order" OR "HOPDS"`
  6. `"Leßenich" "2015" "Quantitative" OR "qcMSO" OR "counter parity" "RWTH"`
  7. `"cost automata" "Qμ" OR "quantitative mu-calculus" OR "counting MSO"`
  8. `"Parys" OR "Clemente" OR "Skrzypczak" "counting" "mu-calculus" "higher-order"`
  9. `"MSO+U" OR "WMSO+U" "Qμ" OR "quantitative mu-calculus" "higher-order"`

## 4. Full-Text OA PDF Scan Inventory (`12` pairwise SHA-256 distinct non-self non-VoR PDFs)

All PDFs extracted freshly with `PDFKit` (`extract_bin`; verified `=== PDF_PAGE 1 ===` present in every `.txt`) and full-text regex-scanned for `kaiser|le[sß]+enich|qμ|#mso|structure transition|quantitative mu-calculus|csl 2012|366|higher-order pushdown|hopds|recursion scheme`.

| File | Work / Source | Role | pp. | PDF bytes | UTF-8 bytes | Chars | SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| `c_bccp_aiswarya25.pdf` | Aiswarya, Baumann, Saivasan, Schütze & Zetzsche (2025), `arXiv:2512.01973v2` | citer BCCP (`S2[1]`) | 50 | 1,135,848 | 202,330 | 178,402 | `51ecb9b1dd839fd0eb849f7eef399d293a1b533ab7b5cba6dcd4baaefe1e5762` |
| `c_bccp_anand24.pdf` | Anand, Schmitz & Schütze (2024), `arXiv:2405.10296v2` | citer BCCP (`S2[2]`) | 33 | 1,142,681 | 180,206 | 151,647 | `5c9667b00b9f192e820f4e368b4d395d94295e9412faa687c671ae5c386fc752` |
| `c_bccp_badyl23.pdf` | Badyl & Parys (2023/2024), `arXiv:2311.16607v1` (*CSL 2024*) | citer BCCP (`S2[4]`) | 25 | 856,076 | 83,471 | 79,385 | `63763065d9b8ebefaa2cd05a4b04a5fad07e52c7244fa7f06a79558503bccf17` |
| `c_bccp_baumann22.pdf` | Baumann, Ganardi, Thinniyam & Zetzsche (2022/2023), *LMCS* 19(4):35 (`arXiv:2210.15642`) | citer BCCP (`S2[6]`) | 19 | 468,335 | 66,829 | 64,203 | `738ac747281ec047287becdd48abbe4c235a8e7d202b9f7d8c5b887e6e7da35c` |
| `c_bccp_baumann23.pdf` | Baumann, D'Alessandro, Ganardi, Ibarra, McQuillan, Schütze & Zetzsche (2023), `arXiv:2301.10198` | citer BCCP (`S2[5]`) | 33 | 816,531 | 89,958 | 86,895 | `555dee0b296bd785457ab389c7e12ba0105c84d572718bb5738e37b67b298401` |
| `c_bccp_clemente21.pdf` | Clemente & Skrzypczak (2021), `arXiv:2105.01137v1` | citer BCCP (`S2[7]`) | 35 | 450,392 | 102,042 | 98,592 | `704261c4e5f857990baf6f3c2cd969c2fb22ee6ab74e18536f87af8fb2ba2c18` |
| `c_bccp_ganardi24.pdf` | Ganardi, Sağlam & Zetzsche (2024), `arXiv:2401.07106v2` | citer BCCP (`S2[3]`) | 28 | 1,769,850 | 95,426 | 91,941 | `08957767ce6db2b5c64710abac017864a9f239b2aa4eb6c7530d2e4fbb32c7de` |
| `c_bccp_mandel26.pdf` | Mandel, Mascle & Zetzsche (2026), `arXiv:2601.19466v2` | 2026 citer BCCP (`S2[0]`) | 49 | 1,366,258 | 141,132 | 135,423 | `11cc31956e2429e58b65007c22d3a4cdc01776212814174963f62b75eecd4012` |
| `ext_barozzini20.pdf` | Barozzini, Clemente, Colcombet & Parys (2022/2023 v6), `arXiv:2004.12187v6` (*Fund. Inform.* 188(3):127–178, `10.3233/FI-222145`) | external Thm. 3.1 dependency | 52 | 1,853,263 | 155,111 | 149,687 | `e14254e4450e834c2377fd66714129efff2cdd2529d51a42becb2380784b3785` |
| `rel_bojan19_nabla.pdf` | Bojańczyk, Kelmendi & Skrzypczak (2019), `arXiv:1901.06900v2` (*LICS 2019*) | related `MSO+∇` undecid. | 18 | 839,057 | 73,632 | 70,968 | `f2b1d26d22e0f7d7235c13ad74f8e3520c47c96cbd477387e984984eb3eed718` |
| `rel_kaiser08_games.pdf` | Diana Fischer, Erich Grädel & Łukasz Kaiser (2008), *STACS 2008*, pp. 301–312, `arXiv:0802.2871v1` | related quant. `μ`-calc games | 12 | 241,625 | 37,977 | 36,584 | `92defdb1df3a442b894a0d71e9cc45c7e1b764f923f7d354c8a963f6ff497317` |
| `rel_kaiser12_lhs.pdf` | Diana Fischer & Łukasz Kaiser (2012), *LMCS* 8(3:21), pp. 1–24, `arXiv:1209.1738v2` | related quant. `μ`-calc LHS | 24 | 304,811 | 67,746 | 64,668 | `36e489b7649d7cbfb59b324361a7b071ea9b44757b0830bbe75bd639e4261a06` |
| **Total (disjoint non-self, non-VoR OA)** | `12` unique PDFs | — | **378** | **11,244,727** | **1,295,860** | **1,208,395** | pairwise distinct |

*(VoR PDF was unreachable at `drops.dagstuhl.de:443` and no arXiv self-deposit exists, so `VoR + self = 0` downloaded PDFs.)*

### Key Technical Checks

- **Barozzini, Clemente, Colcombet & Parys (`ext_barozzini20.pdf`, `arXiv:2004.12187v6`, *Fund. Inform.* 188(3):127–178, 2022):** **`0` hits** on `kaiser`, `leßenich/lessenich`, `qμ`/`qmu`, `structure transition`, or `quantitative mu-calculus` (all `23` counting/CMSO hits concern Colcombet's CMSO/WCMSO for downward closures). Confirms they did **not** apply Theorem 3.1 to Kaiser–Leßenich `Qμ[#MSO]` on HOPDS.
- **Badyl & Parys (`c_bccp_badyl23.pdf`, `arXiv:2311.16607v1`, *CSL 2024*):** extends `WMSO+U` with tuple quantification (`hop=47`); **`0`** hits on Kaiser, Leßenich, `Qμ`, `#MSO`, or `CSL 2012`.
- **All `7` remaining `S2` BCCP citers** (`aiswarya25`, `anand24`, `baumann22`, `baumann23`, `clemente21`, `ganardi24`, `mandel26` [2026]): **`0`** hits on `Leßenich`, `Qμ`, `#MSO`, or `structure transition` (`kai` hits were all `Kaiserslautern` / MPI-SWS affiliation).
- **Bojańczyk, Kelmendi & Skrzypczak (`rel_bojan19_nabla.pdf`, `arXiv:1901.06900v2`), `rel_kaiser08_games.pdf` (`0802.2871v1`), `rel_kaiser12_lhs.pdf` (`1209.1738v2`):** **`0`** resolutions of `Qμ[#MSO]` on HOPDS/HORS (`rel_kaiser12_lhs` cites Berwanger–Kaiser–Leßenich *MFCS 2012* counter parity games only).

## 5. Disclosed Residuals (Unretrieved / Blocked — Not Bypassed)

- **`drops.dagstuhl.de` VoR PDF (`LIPIcs.CSL.2012.366.pdf`, `CSL 2015` `LIPIcs.CSL.2015.441.pdf`, `CSL 2021` `LIPIcs.CSL.2021.17.pdf`, `FSTTCS 2025` `LIPIcs.FSTTCS.2025.2.pdf`):** `Network is unreachable` on `drops.dagstuhl.de:443` (not hammered/bypassed).
- **Simon Leßenich's 2015 RWTH Aachen PhD thesis** (`publications.rwth-aachen.de/record/466786/files/466786.pdf`, `S2[0]` citer of `CSL.2012.366`): returned `248` B HTML challenge page (not bypassed).
- **Diana Fischer's 2013 RWTH Aachen PhD thesis** (`W1832116570`, `publications.rwth-aachen.de/record/229869`, likely second `OA` citer of `CSL.2012.366`): not attempted behind the same RWTH gate.
- **OpenAlex `filter=cites:` skipped** (daily IP `429`): `W3020419254` `cb=7` (`S2=11` already covered more).
- **Closed / proceedings citers of BCCP (`S2` / `OCv2`):** `10.1007/978-3-031-90897-2_11`, `_17`, `Fijalkow–Ouaknine–Worrell 2022 HDR` (no OA link in S2).
