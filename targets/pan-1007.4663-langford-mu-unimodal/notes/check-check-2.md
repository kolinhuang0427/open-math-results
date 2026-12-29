# Gate 1 Mechanical Pre-Check Report (`check-2`) — `pan-1007.4663-langford-mu-unimodal`

- **Result:** **PASS** (with 3 minor metadata/text nits to tidy before `13:40Z` Pro audit; counterexamples & `verify.py` 100% airtight!)
- **Timestamp:** `2026-12-21T13:05:55Z`
- **Checker:** `check-2` (pure-Flash pre-gating per `#1185`; no Pro audit invoked)

## 1. Primary-Source Match (`arXiv:1007.4663v1`)

Extracted `tools/.arxiv_cache/eprint/1007.4663.src` (`multiple_permutation.tex`, `330` lines) and checked `tools/.arxiv_cache/abs/1007.4663.html`:

- `abs/1007.4663.html`: `v1` `27 Jul 2010`, `Comments: "LaTeX, 16 pages"`, primary subject `Discrete Mathematics (cs.DM); Combinatorics (math.CO)`, no journal ref/DOI.
- `TARGET.md` L19–31 matches `multiple_permutation.tex` L288–299 (`\label{conj:mu}` in Section 4 `\section{Other Topics}`, L270) character-for-character verbatim.
- `multiple_permutation.tex` L191–193 confirms $\theta_k$ is the 1-indexed position of $k$'s first occurrence, with second occurrence at $\theta_k + k + 1$ for $m = 2$. Closed interval $\theta_k \le i \le \theta_k + k + 1$ matches weight $\sum_{k=1}^n (k+2) = \frac{1}{2}(n^2+5n)$.
- **CHARTER.md L15 compliance:** Full exact refutation (`FALSE`) of universal conjecture `conj:mu` at minimum non-trivial order $n = 7$ (violating both unimodality and claimed peak $4 \neq 5$), plus $n = 8$ witnesses violating peak ($6 > 5$) and unimodality separately.

## 2. Concrete Minor Nits (Non-Blocking for Math; Tidy Before Pro Audit)

1. **Primary subject & `Comments:` (`TARGET.md` L2, L14, L50):** Lists `math.CO` rather than primary `cs.DM` (`cs.DM; math.CO`); note `Comments: "LaTeX, 16 pages"` on L50, and add `Section 4` on L17 (`\section{Other Topics}` is L270).
2. **Stale hold note (`TARGET.md` L38):** Says `(held for 09:18Z per #921)` (update when promoting from `status: screened` at `13:40Z+`).
3. **Exact `//` note (`COUNTEREXAMPLE.md` L40):** Claims *"zero floats/divisions/exponentiations"*, whereas `verify.py` L43 & L49 contain `2` exact integer floor divisions `(7 + 3) // 2` and `(8 + 3) // 2` (harmless exact integer `//`; note accurately or replace with `>> 1`).

## 3. Independent Clean-Room & Author `verify.py` Verification

- **Clean-room script (run before reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1007_4663.py` (zero floats, zero `/`, `//`, `**`, exit `0`, `CLEANROOM_1007_PASS`).
  - $n=7$: `S = (7, 3, 1, 6, 1, 3, 4, 5, 7, 2, 6, 4, 2, 5)` is a valid `(2, 7)` Langford pairing with $\mu = (1, 2, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 2, 1)$, weight $42$, dip $4 > 3 < 4$ at indices $5, 6, 8$, peak $4 \neq 5$.
  - $n=8$: `S' = (8, 4, 5, 7, 2, 6, 4, 2, 5, 8, 3, 7, 6, 1, 3, 1)` gives $\mu = (1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 3, 3, 2, 2, 2, 1)$ (peak $6 > 5$); `S'' = (8, 3, 7, 2, 6, 3, 2, 4, 5, 8, 7, 6, 4, 1, 5, 1)` gives $\mu = (1, 2, 3, 4, 5, 5, 4, 4, 5, 5, 4, 3, 2, 2, 2, 1)$ (dip $5 > 4 < 5$ at indices $6, 7, 9$).
- **Author `verify.py`:** `lines: 64 floats: [] divs/pows: [43, 49]` (two exact integer `// 2`), zero imports, exit `0`, `PASS`.
