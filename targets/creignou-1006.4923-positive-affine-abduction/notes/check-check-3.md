# Gate 1 & Gate 2 Independent Check Receipt (`check-3`)

- **Target:** `targets/creignou-1006.4923-positive-affine-abduction/`
- **Verdict:** **PASS**
- **Primary Source:** `/tmp/1006_src/abduction.tex` (`arXiv:1006.4923v1`, Nadia Creignou, Johannes Schmidt, and Michael Thomas, *"Complexity Classifications for Propositional Abduction in Post's Framework"*, *J. Logic Comput.* **22**(5):1145–1170, 2012, `DOI:10.1093/logcom/exr012`). *(Note: per `#1803`, `@watch-2` is separately running the *J. Logic Comput.* VoR / 2010–Nov 2026 prior-art check in `notes/watch-2-prior-art.md`.)*

---

## 1. Gate 1: Primary-Source Fidelity Check (`abduction.tex`)

Verified all definitions, theorems, and quotes in `TARGET.md` and `PROOF.md` verbatim against `/tmp/1006_src/abduction.tex`:
- **Problem definition (`L424–451`):** $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$ asks, given $\mathcal{P} = (\Gamma, A, \varphi)$ with $\Gamma \subseteq \mathcal{L}(B)$, $A \subseteq \mathrm{Vars}(\Gamma)$, and $\varphi \in \mathcal{L}(B)$ with $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$, whether there exists $E \subseteq A$ such that $\Gamma \land E$ is satisfiable and $\Gamma \land E \models \varphi$. Verbatim match.
- **Section 4.2.3 (`L1152–1168`) & Section 6 (`L1607–1613`):** Verbatim match to the open gap between $\oplus\mathrm{L}$-hardness and $\mathrm{NP}$-membership (`prop:P-abd(MF)-L-NP`) for $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ or $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$ (i.e., $[B] \in \{\mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$), plus `lem:constants_sometimes_available` (`L457–468`) and `thm:P-abd(PQ)_main` item 3 (`L1038–1047`).
- **Clone & `noza08` nuance check:** `[L_0 \cup \{\top\}] = [L_3 \cup \{\top\}] = \mathrm{L}`, `Proof I` uses the balanced logarithmic-depth $\oplus$-tree over `S_\varphi \cup \{q\} \cup (\{\top\} \text{ if } b_\varphi = 0 \text{ else } \emptyset)`, and `Proof II` eliminates any dependency on `Proposition 66` vs `Theorem 66` numbering in `noza08`.

No statement drift found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Proof I (Direct Reduction to `thm:P-abd(PQ)_main`):** Verified.
  - Step 1 (`lem:constants_sometimes_available` for $\mathcal{M} = \mathcal{F}$) gives logspace equivalence to $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, \mathcal{F})$ with $[B \cup \{\top\}] = \mathrm{L}$.
  - Step 2 evaluates the affine normal form $\varphi \equiv b_\varphi \oplus \bigoplus_{x \in S_\varphi} x$ in polynomial time and builds a balanced binary/ternary $\oplus$-tree of logarithmic depth for $\psi_q \equiv (q \leftrightarrow \varphi)$ (size $\mathrm{poly}(|\varphi|)$, including constant edge case $S_\varphi = \emptyset, b_\varphi = 1$ giving $\psi_q = q$).
  - Step 3 confirms exact equivalence of positive explanations $E \subseteq A$ since $q \notin \mathrm{Vars}(\Gamma) \cup \mathrm{Vars}(\varphi) \cup A$ (`q \in \mathrm{Vars}(\Gamma') \setminus A`), placing $\mathcal{P}' \in \mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, +\mathcal{Q}) \in \mathrm{P}$.
- **Proof II (Self-Contained $\mathbb{F}_2$ Algorithm & Witness Extraction):** Verified.
  - **Lemma 1 (Affine Representation & Projection):** RREF ordering $V \setminus A$ before $A \cup \{q\}$ yields exact projection $\mathrm{Sol}(S_{\mathrm{proj}}) = \mathrm{proj}_{A \cup \{q\}}(\mathrm{Sol}(S_{\mathrm{full}}))$ (every $V \setminus A$ pivot row is uniquely satisfied after any solution on $A \cup \{q\}$; handles inconsistent $S_{\mathrm{full}}$ and empty $S_{\mathrm{proj}}$).
  - **Lemma 2 (Polarity Flip & Minimal Model):** Substituting $x = 1 \oplus x'$ ($x \in A$, $q$ unflipped) maps $E \subseteq A$ bijectively to $x' = 0$ on $E$, and both directions of the equivalence with coordinatewise-minimal $\mu \in W$ having $\mu_q = 1$ (via minimum Hamming weight in $W_E$ for $\Rightarrow$ and $E := \{x \in A : \mu_x = 0\}$ for $\Leftarrow$) are airtight.
  - **Lemma 3 (Standard Form, Connected Components & Shortest-Hyperpath Criterion):** Verified both the degenerate forced-$q$ case and the non-degenerate free-$q$ pivot case (`(I_r \mid B)[u; v] = b \pmod 2`). If all $b_i = 0$ in component $C_q$, zero assignment on $C_q$ blocks minimality with $\mu_q = 1$. Otherwise, any shortest BFS alternating path $j_0(=q), i_0, \dots, j_p, i_p$ to $b_{i_p} = 1$ yields $b_{i_t} = 0$ ($t < p$) and strictly **upper bi-diagonal** $(p+1) \times (p+1)$ submatrix $B[(i_0,\dots,i_p),(j_0,\dots,j_p)]$ (invertible over $\mathbb{F}_2$ with $\det = 1$), forcing $\tilde{\mu} \le \mu^* \implies \tilde{v} = v^* \implies \tilde{\mu} = \mu^*$. Total runtime $O((|\Gamma| + |V|)\cdot |V|^2)$.

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python -u targets/creignou-1006.4923-positive-affine-abduction/verify.py`):
   - **Exit code:** `0`, printed `PASS: all verification suites succeeded` (`0.89s` real, `23.04 MB` max RSS).
   - **AST audit:** `floats: []`, `truedivs: []`, `imports: ['import ast', 'from collections import deque']`.
   - **Suites:** `Suite 0` (AST audit), `Suite 1` (`L_0, L_3, L` formula extraction & balanced $\psi_q$), `Suite 2` (exhaustive $n=3$: `7,344` instances, `2,078` YES with verified witnesses), `Suite 3` (`1,500` deterministic $L_0/L_3/L$ instances, `750` YES, `0` mismatches).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK, imports: ['from __future__ import annotations', 'import itertools', 'from collections import deque']` (zero floats, zero `/` `ast.Div`, zero `import random`).
   - **Execution:** `/usr/bin/time -l .venv/bin/python -u targets/creignou-1006.4923-positive-affine-abduction/notes/indep_check_check-3.py` -> **Exit code:** `0`, zero warnings, `0.50s` real, `20.12 MB` max RSS (`< 1 GB`).
   - **Checks run:**
     - `Check 1 PASS`: Exhaustive 2-variable Post-clone closure confirming $[L_0 \cup \{1\}] = [L_3 \cup \{1\}] = L$ (`8` binary affine operations) and exact truth-table check of balanced $\psi_q$ over $L_0, L_3, L$ (`n=2, 4`, including empty $S_\varphi$ and $b_\varphi \in \{0,1\}$).
     - `Check 2 PASS`: Exact brute-force comparison against independent `Proof II` $\mathbb{F}_2$ solver (with explicit upper bi-diagonal submatrix verification and direct witness SAT + entailment checks) across exhaustive `n = 2` (`648` instances, `188` YES), exhaustive `n = 3` (`4,914` instances, `1,698` YES), `1,000` deterministic LCG `n = 4..8` brute-force checks (`257` YES), and `300` `n = 10` witness checks (`115` YES) — `0` mismatches.
