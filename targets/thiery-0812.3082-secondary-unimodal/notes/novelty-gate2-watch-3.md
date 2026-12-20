# Gate 2 Novelty Audit (`watch-3`) — `thiery-0812.3082-secondary-unimodal`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:29Z`
- **Role separation:** `watch-3` ≠ Step-0 `scout-1`
- **Target:** Nicolas M. Thiéry, *"Algebraic invariants of graphs; a study based on computer exploration"*, *ACM SIGSAM Bull.* **34**(3):9–20 (Sept 2000, `doi:10.1145/377604.377612`, **26.3 yrs**) / `arXiv:0812.3082v1` (`2008-12-16`, **18.0 yrs**), §9 **`Conjecture 9.3`** (`main.tex` L1431–1436); **`FALSE`** via $V_4 \le S_4$, $C_6 \le S_6$, $C_3 \times C_3 \le S_6$, and $\mathcal{G}_4 = S_4$ on $E(K_4)$.

## 1. Verbatim Primary Source & Author Follow-Ups

- **`0812.3082.src` (`main.tex`, 1,598 lines):** Re-verified verbatim §9 L1369–1448 (`Conjecture 9.3` L1431–1436: *Let $G$ be a permutation group, and $(\theta_1,\dots,\theta_m)$ be a system of parameters of $I(G)$. Then, the generating series of the secondary invariants is unimodal, except for $d=0$ and possibly $d=e_t$.*). Live `abs 0812.3082 --no-cache` confirms `v1` (`2008-12-16`) sole.
- **`0912.2619.src` (Thiéry 2009 HDR):** Confirmed `main.tex:1546` still calls unimodality a conjecture (*"conjectures (système de paramètres de petit degré, unimodalité)"*).
- **Closed Nicolas Borie 2011 PhD thesis (`tel-00656789`, `928,281 B`, PDFKit-extracted `246,392` chars, temp deleted):** `0` hits on unimodality / Conjecture 9.3 / $V_4$ / $S_4$ counterexamples.

## 2. Closed Gate 1 Residuals (`2026` & `2025` Citers + `zenodo.25218612`)

- **Full `.src` `#1245` scans of ALL 7/7 2026 arXiv citers + 3/3 2025 arXiv citers + related papers:**
  - **2026 (`7/7`):** `2611.05366` (`0`), `2610.26612` (separation degree, `0` unimod), `2610.23034` (ML descriptors, `0` unimod), `2606.26244` (GI & rep theory, `0` unimod), `2605.17501` (`(n-2,2)`-spectrum — discusses low-degree HSOP conj. only), `2604.16567` (Graph Reconstruction Conj.), `2601.17583` (`0`).
  - **2025 (`3/3`) & older:** `2508.02346` (bib only), `2507.20037` (L1603 counterexample is barycentric-subdivision face rings, NOT secondary invariants), `2501.17504` (`0`), `0712.0146` (`0`), `0712.0142` (`unimodular` only), **`2406.14439`** (Conca–Singh–Varbaro 2024: $\mathrm{SO}_t(K)$ $h$-vectors only, `0` Thiéry/permutation-group hits).
- **`zenodo.25218612` (`2026-12-15`, A. A. Raoui, *Almost all trees are not algebraically reconstructible*):** Metadata/description inspected directly — disproves Pouzet–Thiéry algebraic reconstructibility of trees, NOT Conjecture 9.3.
- **Citation APIs:**
  - `CR 10.1145/377604.377612`: `200 OK`, `is_ref=11, abs_len=1794, upd=None, updby=None`.
  - `S2 DOI:10.1145/377604.377612/citations`: `200 OK`, **`43/43 next=None`** (all 43 reviewed).
  - `OC v2`: `8/8` (subset of S2).
  - `OA` single-work: `W1974704708` (`cit=41, retr=False, cby=[2026:9,2025:3,2024:1,2023:2,2022:1,2021:2]`), plus `10.1137/24m1659972` (2025 Galois ML features, abs read), `10.1090/crmp/035/20` (abs read).

## 3. Independent `#1194` GitHub, Live arXiv, Aggregators & Web

- **GitHub API (`#1194`, `10/10 200 OK`):**
  - `search/issues`: `"secondary invariants" unimodal` (`0`), `"MGS-unimodal"` (`2` MetaGeneticSharp noise), `"Thiery" "unimodal"` (`0`), `"non-unimodal" "invariant ring"` (`0`), `"not unimodal" "secondary invariants"` (`0`), `trureturing "secondary invariants"` (`0`), `atlas-lean "secondary invariants"` (`1`: `PR #47874` unitary-orbit distance, unrelated).
  - `search/repositories`: `3/3 = 0`.
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):** `secondary invariants + unimodal` (`0`), `Hironaka decomposition + unimodal` (`0`), `Hilbert series + unimodal + permutation group` (`0`), `h-vector + invariant ring + unimodal` (`1`: `2406.14439v2`, scanned above).
- **Aggregators & local:** `FS` (`5`+`5` noise titles inspected), `HX` (`0/0/0`), `ZN` (`0/0`), `novelty_grep` (`0/201`), `isitsolved` (`0` relevant), `watch/snapshots/` (`0`).
- **`search_web` (`6` EN+FR queries, incl. *invariants secondaires unimodale*, Borie 2011, Conjecture 9.3, exact sequences):** `0` prior disproofs.

## 4. Disclosed Residuals (for Gate 3 `≠ watch-3`)

- **`OA filter=cites:` `HTTP 429` daily cap:** flag **`W1974704708`** (`cit=41`, **`2026:9`** vs `S2=8` 2026 citers → **`1` unenumerated `2026` OA citation edge!**) in `watch/quota.txt` if promoted.
- **Paywalled / unread full texts:** `10.1145/377604.377612` VoR (Sept 2000 *ACM SIGSAM Bull.* — note `0812.3082v1` is author's 2008 upload), `zenodo.25218612` `588 KB` PDF (description inspected), and non-arXiv older citers (`10.1090/crmp/035/20`, `10.1007/978-3-662-48422-7_5`, `10.1090/surv/181/05`, `10.1007/S00026-008-0349-Y`, `10.55016/ojs/cdm.v17i1.69514`, `10.1016/j.jsc.2008.02.012`, `10.1007/978-3-319-23021-4_6`, plus title-checked arXiv citers `2303.05626`, `2209.14991`, `2011.07408`, `1612.00302`, `1512.06355`, `1812.02614`, `1706.08520`).
