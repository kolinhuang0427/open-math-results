# Gate 3 Final Novelty Receipt — `aaronson-0806.0450-finite-qma1-tradeoff`

- **Checked UTC:** `2026-12-12T01:03:30Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#233`)
- **Verdict:** **`PASS`** (0 prior resolutions of Aaronson 2008 §5 Open Problem 1, `T · 2^Q = Θ(|S|)` finite-set rotation-angle `QMA_1` tradeoff, across all checked live and snapshot sources)
- **Exact Claim:** Scott Aaronson, *On Perfect Completeness for QMA*, `arXiv:0806.0450v3` (`ECCC TR08-067`; *QIC* 9(1–2):81–89, 2009, `DOI:10.26421/QIC9.1-2-5`), §5 Open Problem 1: for any finite $S \subset (0, 2\pi)$, $T \cdot 2^Q \ge |S|/2$ (even with $U^{\pm 1}$, $c\text{-}U^{\pm 1}$, adaptive measurements); for $S \subset [\pi/4, 3\pi/4]$ (incl. $[1,2]$), classical $Q$-bit witness + uncontrolled forward $U(\theta)$ gives $T \le 2\lceil|S|/2^Q\rceil$ (soundness $0$) for $2^Q < |S|$ and $T = 1$ (soundness $\le 1/2$) for $2^Q \ge |S|$.

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gap — Semantic Scholar Full Citation Scan (`DOI:10.26421/QIC9.1-2-5` & `ARXIV:0806.0450`):**
   - Retrieved **all `38/38` citing papers** on both IDs (`2009–2026`, incl. `2026` `2609.15926`, `2609.13032`, `2604.26921`, `2025` `2506.15551`, `2024` `2411.02681`).
   - Keyword scan (`finite`, `rotation`, `angle`, `tradeoff`, `witness`, `qsp`, `qma1`, `perfect completeness`) -> `20` hits inspected.
   - **Full HTML checks of newest/closest works:**
     - **`arXiv:2509.21131v4` / *Quantum* 10:2227 (Oct 2026, `AHW26`, Aaronson–Harris–Witteveen):** *Limits to black-box amplification in QMA* — `0` hits for `finite set`, `rotation angle`, `tradeoff`, `QSP`, `classical witness`, `2^Q` (makes `Aaronson 2009` quantitative for doubly-exponential completeness gap on continuous intervals, not finite-set `T · 2^Q`).
     - **`arXiv:2604.26921v1` (Apr 2026, Miloschewsky–Podder–Rudolph):** *En Route to a Standard QMA₁ vs. QCMA Oracle Separation* — `0` hits for `rotation angle`, `tradeoff`, `QSP`, `2^Q` (`finite set` appears only in a generic concentration lemma).
     - **`arXiv:2411.02681` (Rudolph):** *Towards a universal gateset for QMA₁* — `0` hits for `finite set`, `rotation angle`, `tradeoff`, `classical witness`, `2^Q` (`signal processing` appears only in Low–Chuang bibliography entry).
     - Carries Gate 2's full HTML checks of `2609.38704v1`, `2609.13032v1`, `2609.15926v1` (`0` hits each).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - `"0806.0450" "QIC9.1-2-5" "TR08-067" "finite-qma1" "qma1"` -> `0` lines across `0/451` files (`1.23s`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"0806.0450"` -> `{}`; `"QMA1"` -> `{}`.
   - `ECCC 2026`: `QMA1|0806\.0450|TR08-067|rotation` -> `0` hits.
   - `arXiv`: `all:"0806.0450" OR (all:"QMA1" AND all:"witness" AND all:"oracle")` -> `total_results=1` (`2604.26921v1`, HTML-checked above).
   - `gh search code`: `"0806.0450"` -> `10` hits (`jpbruneton/open_quantum_problems`, `SauersML/group-approximation`, `quantum-atlas-ai/qatlib`, `arxiv_meta`, `dmilosch.github.io`, etc. — none resolves Open Problem 1); `"QIC9.1-2-5"` -> `1` unrelated survey DOI list.
4. **Live OpenAlex Header (`W1572495953`):**
   - `cited_by_count=48`, `updated: 2026-12-11` (unchanged from Gate 1/2; `cites:` endpoint returned HTTP 429; note Gate 1 already inspected `46/48` OA titles and S2 `38/38` is now completely closed).
5. **Web Search (`google_search`, 2 queries):**
   - `"TR08-067" OR "QIC9.1-2-5" "QMA" "finite" OR "tradeoff" OR "witness"`, `"On Perfect Completeness for QMA" "Open Problem" "finite" OR "2^Q" OR "T"` -> `0` prior resolutions.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `OpenAlex` `cites:W1572495953` endpoint returned HTTP 429 (`2` OA-only citers beyond Gate 1's `46/48` titles remain uninspected; `S2` `38/38` is fully closed).
- `arXiv:2506.15551` HTML returned HTTP 404 (published *PRL* 136, 180601, 2026: infinite-counter `QMA = QMA_1`, orthogonal by title/abstract).
- Exact continuous-gate caveat (`AUDIT.md` §3). Not peer-reviewed and not Lean-checked.
