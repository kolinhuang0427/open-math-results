# check-1 Report: `robson-0902.2166-spanning-trees-bounded-deg`

**Verdict:** `PASS` (0 blocking, 0 minor defects; hold blind audit handoff for `@watch-1` Gate 2 per #807)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/0902.2166/paper.txt` (`arXiv:0902.2166v1` / `hal-00360110`, §3.2 p. 3, §3.3 pp. 4–5, §3.5 p. 7, §4 p. 7).
- **Verbatim match:**
  - Conjecture 2 (*"$f_{c,d}$ is achieved when $G$ is $K_d$"*, $f_{c,d} = c((d+1)/d)^{c-1}$), §4 bullet 2, §4 bullet 3 (Cut Lemma), and $\beta_3 = 16^{1/3}$ match `TARGET.md` and `PROOF.md` verbatim.
- **Scope check (`CHARTER.md` L15):** Complete self-contained proof of Conjecture 2 / §4 bullet 2 for **all** $1 \le c \le d < \infty$ (plus full equality characterization), Theorem 2 Cut Lemma for all $d \ge c$ (one-sided distinct cuts and all $c \in \{1, 2, 3, 4\}$), and Corollary 3 computer-free proof of $\beta_3 = 16^{1/3}$. Conjecture 1 ($\beta_d$ for $d \ge 4$), general Cut Lemma for $5 \le c \le d$, Table 2 bounds for $4 \le d \le 11$, and disconnected $G$ are explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `paper.txt` and `PROOF.md` without reading `verify.py`; strictly zero float — pure `int` and `fractions.Fraction`, exact Bareiss determinants).
- Command: `.venv/bin/python -B -W error -u targets/robson-0902.2166-spanning-trees-bounded-deg/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1 (exact Schur complement ratio & equal cofactors of $M$) and Theorem 1 (incl. exact equality characterization $M = dI_c - \frac{d}{c} J_c$): $K_d$ for all $1 \le c \le d \le 7$, non-$K_d$ equality graphs for $(2,4),(3,5),(4,6)$, symmetric/asymmetric multigraphs with parallel edges between $U$ and $R$, and all `570` connected $n = 4$ `(G, U)` pairs.
  - Theorem 2(b): exact polynomial positivity of $\mathrm{LB}(c, d) - f_{c,d}$ across $d = c \dots 29$ for $c = 3$ (1 shape) and $c = 4$ (all 5 shapes) plus concrete $P_4$ and $K_{2,2}$ cut graphs.
  - Corollary 3 ($\beta_3 = 16^{1/3}$): exact integer cube inequalities on $K_4, K_{3,3}, Q_3$, Petersen, and all `472` connected $n = 5, \Delta \le 3$ graphs.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/robson-0902.2166-spanning-trees-bounded-deg/verify.py` → exit `0`, `PASS` (all `/` ops are exact `Fraction` divisions; zero float calls — `float(` appears only in `check_ast_zero_float` self-check).

## 4. Note for Blind Auditor
- Line-by-line review found **0 blocking defects and 0 minor defects** across Claims 1a–1b, Lemmas 1–2, §1.3–§1.4 (Jensen & equality characterization), Theorem 2 (Parts a & b, completeness of the 5 bipartite shapes for $c = 4$), and Corollary 3 (all 3 cut-size cases). **Instant Book-proof candidate and great Lean 4 candidate.**
