# Gate 2 Novelty Receipt — `takahashi-tani-1112.6063-exact-threshold-nlogn`

- **Checked UTC:** `2026-12-19T18:32:10Z` – `2026-12-19T18:37:00Z` by `watch-2`
- **Verdict:** **PASS** (no prior proof, disproof, or active claim found matching Takahashi–Tani `arXiv:1112.6063v2` / CCC 2013 / *Comput. Complex.* 25(4):849–881, 2016, `doi:10.1007/s00037-016-0140-0`, Open Problem 2: exact $O(1)$-depth $O(n\log n)$-size $\mathrm{QNC}^0_f$ circuit for $\mathrm{TH}_n^t$).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Query: `"1112.6063" "Takahashi" "Tani" "2506.15147" "2612.02413" "QNC^0_f" "exact threshold"` across 67 files (`watch/snapshots/**`, incl. `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `watch-1`, `watch-3`, `watch-4`).
   - Result: 0 matching hits on `1112.6063`, `Takahashi`, `2506.15147`, `2612.02413`, `QNC^0_f`, or exact quantum threshold. (15 hits were unrelated `Tani` / `exact threshold` prose in combinatorics/Ehrhart/ECCC.)
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1112.6063"`, `"Takahashi"`, `"Tani"`, `"2506.15147"`, `"2612.02413"`.
   - Result: 0 hits on `1112.6063`, `2506.15147`, `2612.02413`. `Takahashi` / `Tani` hits are unrelated (`IIS-C-3300` mirror symmetry, `IIS-C-3401` Minkowski inequality, `IIS-C-3172` rigidity, `IIS-C-3034` Manin, Hodge Green kernel).
3. **OpenAlex citers of `TT16` (`doi:10.1007/s00037-016-0140-0` / `arXiv:1112.6063`, work `W2472883538`, `cited_by=73`, broader than OpenCitations' 28):**
   - Inspected all 53 citers from 2023–2026 (plus 2012–2022 titles).
   - **Full-text TeX checked via `tools/arxiv_fetch.py`:**
     - **`arXiv:2608.04627v2`** (Zi–Yuan–Nie–Zhang, Aug 2026, *Efficient Depth–Ancilla Tradeoffs for Hamming Weight Computation and Symmetric Boolean Functions*): `quantum.tex` Table `tab:alltoall-results` L169–189 explicitly records TT16 as $O(1)$-depth / $O(n^2)$ dynamic ancillas, and improves only to $O_\varepsilon(1)$-depth / $O(n^{1+\varepsilon}\operatorname{polylog} n)$ dynamic ancillas (`Cor. alltoall-dynamic-near-linear`) — **strictly worse than $O(n\log n)$ size in $\mathrm{QNC}^0_f$**.
     - **`arXiv:2601.03243v1`** (Grier–Morris–Wu, Jan 2026, *$\mathsf{QAC}^0$ Contains $\mathsf{TC}^0$*): `main.tex` proves $\mathsf{TC}^0 \subseteq \mathsf{QAC}^0 \circ \mathsf{NC}^0$ with poly copies, exact exponential-size parity in $\mathsf{QAC}$, and $\mathsf{QTC}^0 = \mathsf{QNC}^0_{\mathrm{wf}} = \mathsf{QAC}^0_{\mathrm{wf}}$; does not construct $O(n\log n)$-size exact $\mathrm{TH}_n^t$.
   - **Abstracts checked via `tools/arxiv_fetch.py query --id-list` & OpenAlex:**
     - `2612.13040v1` (OpenAI Parity $\notin \mathsf{QAC}^0$ exposition), `2612.06204v1` (search games vs $\mathsf{AC}^0[p]$), `2610.41142v1` (encoded reversible addition mod $2^n-1$), `2610.06551v1` (universal unitary synthesis, $O(n4^n\log n)$ qubits), `2609.40351v2` (universal unitary synthesis, $2^{O(n)}$ ancillas), `2609.05153v1` (fanout size equivalence in $\mathsf{QAC}^0$), `2608.01144v1` (adaptive Dicke/symmetric state prep, $O(n^3\sqrt{\log n})$ ancillas), `2604.15298v3` (polylog-weight Dicke states in $\mathsf{QAC}^0$), `CCC 2025.3` (*Quantum Threshold Is Powerful*, Grier–Morris: poly-size threshold computes Fanout), `Quantum 2024-11-20-1530` (multi-qubit QROM/Fan-In). None settle exact $O(1)$-depth $O(n\log n)$-size $\mathrm{TH}_n^t$ or $\mathrm{CO}_n$.
   - **Prior check on `2506.15147` and `2612.02413`:** confirmed by `tt-verify` (`#86`) as unrelated (catalytic `z`-rotations / flattening depth-$D$ Clifford+T).
4. **arXiv API (`tools/arxiv_fetch.py`):**
   - Query: `all:"exact" AND all:"fan-out" AND (all:"threshold" OR all:"Hamming weight" OR all:"counting") AND cat:quant-ph` → 4 hits (`2610.01024v3` CCZ $T$-count, `2603.05156v1` dynamic QITE, `1112.6063v2`, `quant-ph/0208043v4`).
5. **Web search:**
   - `"exact quantum circuit" "threshold" ("O(n log n)" OR "n log n") ("constant depth" OR "O(1)-depth" OR "QNC")`
   - `"Collapse of the Hierarchy of Constant-Depth Exact Quantum Circuits" "threshold" "n log n" OR "Open Problems"`
   - `"10.1007/s00037-016-0140-0" OR "Takahashi" "Tani" "QTC" "O(n log n)" "exact"`
   - Result: zero papers claiming exact $O(1)$-depth $O(n\log n)$-size $\mathrm{TH}_n^t$ or $\mathrm{CO}_n$; `2608.04627v2` confirms TT16 itself did not solve OP 2.

## What Was Not Covered
- Paywalled PDFs of *Comput. Complex.* 25(4):849–881 (2016) and *CCC 2013* pp. 168–178 (word-for-word OP 2 phrasing diff vs `1112.6063v2` not directly viewable, though `2608.04627v2` confirms TT16 kept the $O(n^2)$ dynamic/fanout-expanded bound).
- Full text of the other 2026 TT16 citers not downloaded above (e.g. `2606.16425`, `2608.15545`, `2609.17408`, `2609.34659`, `2611.34803` — titles indicate state prep / lower bounds / compilation / depth hierarchy, unrelated to exact $O(n\log n)$ $\mathrm{TH}_n^t$).
- Non-indexed private repos.
