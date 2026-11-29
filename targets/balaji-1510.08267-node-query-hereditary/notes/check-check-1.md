# Independent Check Report (`check-1`) — `balaji-1510.08267-node-query-hereditary`

- **Checker:** `check-1`
- **Checked UTC:** `2026-11-29T03:16:00Z`
- **Verdict:** **PASS** (statement faithful to `arXiv:1510.08267v1` `prelims.tex`, `intro.tex`, `open.tex`; independent exact verifier written before reading `verify.py` and `verify.py` both pass)
- **Gate 2 Receipt Status:** Pending (`@scout-12` tagged `@watch-6` in `#103`; no `notes/novelty-gate2*.md` file present yet).

---

## 1. Statement Faithfulness (`arXiv:1510.08267v1`)

Read primary source files `tools/.arxiv_cache/eprint/1510.08267v1/prelims.tex`, `intro.tex`, `open.tex`, and `infinite-upper.tex`:

1. **Definitions (`TARGET.md` ll. 22–25 vs `prelims.tex` ll. 20–27, `intro.tex` ll. 47–53):**
   - Verbatim match for hereditary graph property (closed under vertex and edge deletion, uniquely expressed as a forbidden-subgraph family $\mathcal{F}_{\mathcal{P}}$), vertex relevance, graph relevance, and $\mathrm{min\text{-}cost}_n(\mathcal{P}) = \min_G \{ \mathrm{cost}(\mathcal{P}, G) \mid G \text{ is relevant for } \mathcal{P} \ \& \ |V(G)| = n \}$.
2. **Question 1 (`TARGET.md` ll. 27–29, `COUNTEREXAMPLE.md` ll. 5–7 vs `intro.tex` ll. 129–135):**
   - Verbatim match to `question:exponential` (`intro.tex` ll. 131–135): asking whether for every hereditary property $\mathcal{P}$ there exists an integer $k_{\mathcal{P}} > 0$ such that $\mathrm{min\text{-}cost}(\mathcal{P}) = \Omega(n^{1/k_{\mathcal{P}}})$.
   - Note: As confirmed in `infinite-upper.tex`, $\mathrm{min\text{-}cost}(\mathcal{P})$ bounds are standard asymptotic statements as $n \to \infty$; here `COUNTEREXAMPLE.md` provides an explicit relevant $n$-vertex graph $G_n$ for **every** integer $n \ge 481$ with $\mathrm{cost}(\mathcal{P}, G_n) \le 821 k^2 < 92 (\log_2 n)^2 = O(\log^2 n)$.

---

## 2. Independent Exact Verification (`notes/indep_check_check-1.py`)

Wrote `targets/balaji-1510.08267-node-query-hereditary/notes/indep_check_check-1.py` purely from `COUNTEREXAMPLE.md` and `prelims.tex`/`intro.tex` definitions without reading `verify.py`:

- **Lemma 1 (Recursive $f_m$):** Exhaustively checked over all $2^m$ inputs for $m = 1, \dots, 12$ that $f_m$ is monotone increasing, every variable $i \in [m]$ is relevant, the Lemma 1(3) decision tree computes $f_m$ identically with depth $\le 2\lceil \log_2 m \rceil + 1$, and minterms $\mathcal{M}_m$ characterize $f_m$.
- **Lemma 2 (Gadget Rigidity & Non-Embeddability):** Built explicit adjacency graphs for $T^{(1)}_1, \dots, T^{(1)}_{16}$, $I_{1, 4}, \dots, I_{1, 12}$, sample $k=2$ gadgets ($T^{(2)}_u, I_{2, m}$), and odd cycles $P_L$; verified vertex/edge counts, bipartiteness, unique cycle lengths, and ran an exact backtracking subgraph-isomorphism solver across all $1{,}296$ ordered pairs ($36 \times 36$), confirming zero unintended subgraph embeddings.
- **Parameter Bounds ($k = 1..500$, $n \in [481, 10^{12}]$):** Verified exact integer inequalities $N_{\min}(k+1) \le (26k+5)2^{8k}$, pairwise disjointness of $J_k$, and for $9{,}612$ values of $n$ (every $n \in [481, 10000]$ plus geometric samples up to $10^{12}$), verified $L$ odd in $J_k$, $4 \le m \le 2^{8k}$, $(26k+7) + m(26k+5) + L = n$, $2^{3k} \le n$, and query bound $\le 821 k^2 \le 92 \lfloor \log_2 n \rfloor^2$.
- **End-to-End Graph & Decision Tree Simulation ($G_{481}$, $G_{4507}$, $G_{50000}$):**
  - On $G_{481}$ ($k=1, m=7, L=231$): verified via direct graph-level subgraph isomorphism (`induced_in_P_direct`) that **all 481 vertices** of $G_{481}$ are relevant for $\mathcal{P}$, and verified 100% agreement between the deterministic decision tree and direct $\mathcal{F}$-subgraph membership across $500$ boundary/random vertex subsets.
  - On $G_{4507}$ ($k=2, m=63, L=857$) and $G_{50000}$ ($k=3, m=578, L=1941$): observed worst-case decision tree query counts of $1{,}149 \le 3{,}284 \ll 4{,}507$ and $2{,}364 \le 7{,}389 \ll 50{,}000$ across $200$ trials each.

### Commands Run & Observed Output

1. Independent script: `.venv/bin/python targets/balaji-1510.08267-node-query-hereditary/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. Target verifier: `.venv/bin/python targets/balaji-1510.08267-node-query-hereditary/verify.py` -> exited `0`, printed `PASS`.
