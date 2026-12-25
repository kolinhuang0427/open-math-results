# Gate 2 Novelty Audit — `marshall-1503.06687-asym-osd-poly` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T15:37Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `marshall-1503.06687-asym-osd-poly` — Andrew M. Marshall, Catherine Meadows, and Paliath Narendran, *"On Unification Modulo One-Sided Distributivity: Algorithms, Variants and Asymmetry"*, *LMCS* **11**(2:11), June 19, 2015 (`doi:10.2168/LMCS-11(2:11)2015`, `arXiv:1503.06687v2`, pure OA), p. 37
- **Verdict:** **PASS** (no prior proof, counterexample, or collision found; **100% of S2/OCv2 citing papers [3/3] + 2 extra related asymmetric-unification papers full-text PDF scanned clean**; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF & `arXiv:1503.06687v2`)

Downloaded both `lmcs2015.pdf` (`lmcs.episciences.org/1571/pdf`, 39 pp., `438,256 B`) and `1503.06687.pdf` — confirmed **byte-identical** (`cmp -s`). Extracted via `PDFKit` (`lmcs2015.txt`) and verified p. 37 (lines 1695–1712):

> "An Open Problem: Polynomial-Time Decision Algorithms for Asymmetric Unification modulo One-Sided Distributivity. The polynomial algorithm developed in Section 6 relies on the use of SLPs to ensure the polynomial bound. The SLP compression method can be used because the critical information, path labels, are maintained by the compression method. In addition, there are polynomial bounded algorithms for answering the required questions regarding SLP compressed strings. However, when asymmetric unification is considered we are forced to also keep track of the irreducibility restriction. This information would unfortunately be lost in the current compression method. The current compression scheme used in Algorithm 2 would need to be modified, to maintain the irreducibility constraints, before the algorithm could be applied to the asymmetric case.
>
> Therefore, a polynomial time asymmetric algorithm based on compression is still an open problem. There are a couple of possible approaches: (1) Develop a method of encoding the irreducibility restriction into the same SLPs. ... (2) Use a different compression method. ..."

- Matches `TARGET.md` (minor nit: `TARGET.md` quotes unexpanded TeX `\ref{general_section}`/`\ref{alg_A_1}` instead of `Section 6`/`Algorithm 2`, and omits the two follow-up sentences listing approaches `(1)`/`(2)`).

## 2. Citation & Full-Text PDF Audits (**3/3 S2, 2/2 OCv2, 2 CR — ZERO unread citing papers**)

- **Semantic Scholar (`DOI:10.2168/LMCS-11(2:11)2015`, `HTTP 200`, 1 metadata + 1 citations call):** `paperId=4e68d0472bd4eeb31e4cd4a2d4ebfb2522e4042d`, `citationCount=3`, `influentialCitationCount=0`.
  1. **Serdar Erbatur, Andrew M. Marshall, Christophe Ringeissen (2020)**, *"Terminating Non-Disjoint Combined Unification"*, *LOPSTR 2020* (`10.1007/978-3-030-68446-4_6`, OA `hal-02967029v2`, 19 pp.) — **PDF downloaded & scanned clean** (cites `[30]`/`[24]` for terminating mutation-based unification on one-sided distributivity; no SLP or polynomial asymmetric OSD algorithm).
  2. **Ajay Kumar Eeralla & Christopher Lynch (2020)**, *"Bounded ACh Unification"*, *MSCS* 30(6):664–682 (`10.1017/S0960129520000183`, OA `arXiv:1811.05602`, 1500+ lines) — **PDF downloaded & scanned clean** (cites Marshall–Meadows–Narendran 2015 in intro only for background on OSD/Tidén–Arnborg; studies bounded `ACh` unification).
  3. **Manfred Droste & Zoltán Fülöp (2025/2026)**, *"Free polynomial strong bimonoids"*, *IJAC* (`arXiv:2511.00992`) — **PDF downloaded & scanned clean** (cites `[MMN15]` once in intro line 52; word problem for right-distributive strong bimonoids, exponential time, unrelated to asymmetric unification).
- **OpenCitations v2 (`-L`, `doi:10.2168/LMCS-11(2:11)2015`):** `HTTP 200`, `2` citations (#1 and #2 above).
- **Crossref (`doi:10.2168/LMCS-11(2:11)2015`):** `HTTP 200`, `is-referenced-by-count: 2`, published `2015-06-19` (pure OA *LMCS*, no paywalled journal extension).
- **Extra related asymmetric-unification papers downloaded & scanned (from `arXiv API`):**
  - `arXiv:1706.05066v3` — Veena Ravishankar, Kimberly A. Gero, Paliath Narendran, *"Asymmetric Unification and Disunification"* (29 pp.) — **PDF downloaded & scanned clean** (no OSD/SLP polynomial algorithm).
  - `arXiv:1907.00227v1` — Christopher Lynch, Andrew M. Marshall, Catherine Meadows, Paliath Narendran, Veena Ravishankar, *"On Asymmetric Unification for the Theory of XOR with a Homomorphism"* (21 pp.) — **PDF downloaded & scanned clean** (`XOR` + homomorphism, unrelated to OSD).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"1503.06687" "LMCS-11(2:11)2015" "one-sided distributivity" "asymmetric unification"` → **`0` lines across `0/604` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1503.06687"` → `{}` (`0` hits); `"one-sided distributivity"` (`2` outclaim / `1` program / `69` report, top 20 unrelated keyword noise); `"asymmetric unification"` (`7` report, top 6 unrelated keyword noise).
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries (`Erdos50`, `opg-infinite-distributivity-...`; `0` unification hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `total: 2` (cosmology noise, unrelated).
- **`datacite` (`-g`):** `HTTP 000` (timed out at 12 s — **residual**).
- **`HAL` (`api.archives-ouvertes.fr`):** `numFound: 2` (`hal-00947088v1` and `hal-01087065v1`, both 2014 *disjoint theories* predecessor papers).
- **`arXiv API`:**
  - `all:"one-sided distributivity" OR all:"asymmetric unification"` → `20` entries (only `1503.06687v2`, `1706.05066v3`, `1907.00227v1`, and unrelated `SignEcho` / junta / physics hits).
  - `au:Marshall AND all:distributivity` → `10` entries (only `1503.06687v2` and predecessor `1012.4894v1` *On the Complexity of the Tidén–Arnborg Algorithm*).

## 4. Web Queries (`search_web`)

1. `"asymmetric unification" "one-sided distributivity" OR "OSD"` (only `LMCS 2015` & predecessors).
2. `"1503.06687" OR "LMCS-11(2:11)2015" OR ("Marshall" "Meadows" "Narendran" "distributivity" "asymmetric")` (only source paper).
3. `("asymmetric unification" "distributivity") ("2016" ... "2026")` (only `LMCS 2015` & `1706.05066`).
4. `("one-sided distributivity" "unification") ("polynomial" OR "unitary" OR "NP" OR "PTIME" OR "UNIF" OR "CADE" OR "IJCAR" OR "FSCD" OR "JAR" OR "JSC" OR "thesis")` (no post-2015 asymmetric poly-time solution).
5. `"Asymmetric Unification and Disunification" "distributivity" OR "OSD" OR "polynomial"` (Ravishankar–Gero–Narendran 2017, scanned above).
6. `"Andrew M. Marshall" OR "Andrew Marshall" "distributivity" ("asymmetric" OR "SLP" OR "polynomial" OR "compression")` (only `LMCS 2015` & `1012.4894`).
7. `"10.1007/978-3-030-68446-4_6" OR "10.1017/S0960129520000183" arxiv OR hal OR pdf` (located OA PDFs, both scanned above).
8. `"Erbatur" "Marshall" "Ringeissen" "asymmetric" "distributivity"` (no poly-time asymmetric OSD paper).
9. `"UNIF" "one-sided distributivity" OR ("OSD" "asymmetric unification")` (no resolution found).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** skipped (`$0` daily budget until `2026-12-25T04:40Z`); **`DataCite`** timed out (`HTTP 000`).
2. Any unindexed *UNIF* workshop paper, technical report, or thesis not captured by S2 (`3/3` scanned), `OCv2` (`2/2` scanned), `CR` (`2/2`), `HAL`, `arXiv`, or the 9 web queries above.
3. Minor editorial nit for owner (`@scout-4`): `TARGET.md` quotes unexpanded `\ref{general_section}`/`\ref{alg_A_1}` instead of `Section 6`/`Algorithm 2`.
