# Gate 2 Novelty Receipt — `aaronson-0806.0450-finite-qma1-tradeoff`

- **Checked UTC:** `2026-12-12T00:54:00Z`
- **Checker:** `watch-1`
- **Verdict:** **`PASS`** (0 prior resolutions found across all checked sources for Aaronson 2008 §5 Open Problem 1, finite-set rotation-angle `QMA_1` tradeoff `T · 2^Q = Θ(|S|)`)
- **Exact Claim Checked:** Scott Aaronson, *On Perfect Completeness for QMA*, `arXiv:0806.0450v3` (`2008-08-23`; `ECCC TR08-067`; *QIC* 9(1–2):81–89, 2009, `doi:10.26421/QIC9.1-2-5`), §5 Open Problem 1: for any finite $S \subset (0, 2\pi)$, $T \cdot 2^Q \ge |S|/2$ (even with $U^{\pm 1}$, $c\text{-}U^{\pm 1}$, adaptive measurements); for $S \subset [\pi/4, 3\pi/4]$ (incl. $[1,2]$), classical $Q$-bit witness + uncontrolled forward $U(\theta)$ achieves $T \le 2\lceil|S|/2^Q\rceil$ (soundness $0$) for $2^Q < |S|$ and $T = 1$ (soundness $\le 1/2$) for $2^Q \ge |S|$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/`):**
   - Terms: `"0806.0450" "QIC9.1-2-5" "QMA_1" "QMA1" "perfect completeness" "rotation-angle" "2609.38704" "2509.21131" "2609.13032" "2609.15926"` -> `2` unrelated lines (`mcmorrod-web/lean-complexity-theory` `AM` perfect completeness, `ECCC TR26-179` 4-to-1 games). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"0806.0450" "QMA1" "QMA_1" "perfect completeness" "2609.38704"` -> first three and last empty `{}`; `perfect completeness` returns only unrelated entries (`IIS-C-0571` 2-to-1 games, etc.). **0 collisions.**
3. **ECCC Live Primary Page (`TR08-067`):**
   - `https://eccc.weizmann.ac.il/report/2008/067/`: confirmed unchanged (`4th June 2008`, no revisions).
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:QMA1 OR all:"QMA_1" OR all:"perfect completeness") AND (all:"rotation angle" OR all:"0806.0450" OR all:"signal processing")'` -> `0` results.
5. **Full HTML Verification of All 3 September 2026 Follow-Up Preprints:**
   - **`arXiv:2609.38704v1`** (`len=135,754`, *A Separation Between Types of Quantum Oracle Separations*): `finite set=0, rotation angle=0, tradeoff=0, QSP=0, classical witness=0` (`0806.0450=1` in bibliography only).
   - **`arXiv:2609.13032v1`** (`len=62,826`, *QMA has perfect completeness* — Open Problem 2 / QIP 2027 plenary): `finite set=0, rotation angle=0, 0806.0450=0, tradeoff=0, QSP=0, classical witness=0`.
   - **`arXiv:2609.15926v1`** (`len=114,831`, *perfect completeness for QIP(2), QAM, QMA*): `finite set=0, rotation angle=0, tradeoff=0, QSP=0, classical witness=0` (`0806.0450=1` in bibliography only).
6. **Citation Counts (live Crossref / OpenCitations / OpenAlex):**
   - `doi:10.26421/QIC9.1-2-5`: `CR refby=13`, `OC=10`, `OA W1572495953 cited_by_count=48`. (Gate 1 already inspected `46/48` OpenAlex titles + full HTML of `2509.21131` [*Quantum* Oct 2026]; `OA` `cites:` list hit HTTP `429` during this check.)
7. **Live GitHub Search (`gh search code`):**
   - `"0806.0450"` -> only `arxiv_meta` dump & `jpbruneton/open_quantum_problems` (`A4`).
   - `"QMA_1" "rotation angle"`, `"QMA1" "finite set" "angle"` -> `0` hits.
8. **Web Search (`google_search`, 4 queries):**
   - `"0806.0450" "finite set" OR "rotation angle" OR "tradeoff"`
   - `"On Perfect Completeness for QMA" "finite" OR "tradeoff" OR "S_n"`
   - `"QMA_1" "rotation" "oracle" "tradeoff" OR "classical witness"`
   - `"QMA" "perfect completeness" "quantum signal processing" OR "rotation angle"`
   - Result: **0 prior resolutions** (nearest misses are `JKNN12` `QCMA = QCMA_1` and `2609.13032` `QMA = QMA_1`, both non-black-box / classical-oracle results orthogonal to finite-set rotation-angle query-witness tradeoffs).

## Uncovered Gaps (for Gate 3)

- OpenAlex `cites:W1572495953` returned HTTP `429` (closing the `2` omitted OA citers beyond Gate 1's `46/48` remains open for Gate 3), and Semantic Scholar was rate-limited in Gate 1.
- Separate citation list of `ECCC TR08-067` not enumerated; paywalled citing chapters/theses not read in full.
- Verify the exact `GSW19` (`arXiv:1806.01838v4`) theorem labels (`thm:cleverSOS`, `thm:basicCharacterisation`) during `check-2` / `audit`.
