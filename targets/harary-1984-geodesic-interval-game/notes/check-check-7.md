# Adversarial Verification Report (`check-7`) — `harary-1984-geodesic-interval-game`

- **Verdict:** **PASS**
- **Target:** `targets/harary-1984-geodesic-interval-game/` (`PROOF.md` + `verify.py`)
- **Timestamp (UTC):** `2026-12-14T16:32Z`
- **Checker:** `check-7`

## 1. Statement-vs-Source & Proof Review

- **Exact statement match:** `PROOF.md` defines normal-play $\mathrm{CIG}_{\mathfrak{g}}$ (geodesic interval $I_{\mathfrak{g}}(S)$, Alice first, last player to move wins) and normal-play $\mathrm{CIG}_{\ell_2}$ (induced path of length $\le 2$) matching `TARGET.md`'s verbatim quotation of `arXiv:2609.30302v1` (`CHG-Lk-v9.tex`, L73, L76–84, L89, L1450). Scope notes explicitly exclude $\mathrm{CIG}_{\mathfrak{m}}$, $\mathrm{CIG}_{\ell_k}$ ($k \ge 3$), and misère $\mathrm{CIG}_{\mathfrak{g}}$.
- **Claim 1 ($2K_2$ padding invariance):** Mirror pairing between the two disjoint $K_2$ components $e^*_1, e^*_2$ preserves the winner of Node Kayles including on $V_0 = \emptyset$, $K_1$, and $K_2$.
- **Step 2 & equation ($\star$):** Because $V_0$ is independent in $H$ and $H_0$ is simple, $N_H(x) \cap N_H(y) = \{a_e\}$ for every $e = \{x, y\} \in E_0$, even when $x, y$ share common neighbors in $H_0$.
- **Lemma 1 ($\operatorname{diam}(G) = 2$, $I_{\mathfrak{g}} = I_{\ell_2}$, exact playability formula):** Checked rigorously. For every $uw \in E(H)$, choosing $e' \neq e$ (exists since $|E_0| \ge 2$) yields $d_{e'}$ non-adjacent in $H$ to both $u$ and $w$, so $\operatorname{dist}_G(u, w) = 2$. Every non-edge $uw \in E(H)$ satisfies $N_H[u] \cup N_H[w] = N_H(u) \cup N_H(w)$, giving the exact complement playability formula. Verified that $|E_0| \ge 2$ is genuinely necessary: on unpadded $K_2$ ($|E_0| = 1$), $\operatorname{diam}(G) = 3$.
- **Lemma 2 (Universal local endgame, Cases `1, 2a-c, 3a-b`):** Partition of deviations from Node Kayles into Cases 1, 2, 3 is exhaustive (since $S \subseteq V_0$ is an independent set, $|S \cap \{x, y\}| \in \{0, 1\}$). Every exact intermediate $P(\cdot)$ formula matches independently computed BFS geodesic intervals, including when $S_0$ contains neighbors of $y$ (Case 2) or neighbors/common neighbors of $x, y$ (Case 3). Every single branch terminates with $P = \emptyset$ in exactly **3 additional plies** after $Y$'s deviation $v$ (tighter than the stated bound of $\le 4$ additional plies).

## 2. Independent Pure-Integer Breaker (`notes/check-check-7.py`)

Written strictly from `PROOF.md` before inspecting `verify.py`. Self-verified AST-clean (`0` floats, `0` complex, `0` `ast.Div`).

- **Command:** `.venv/bin/python -B -W error -u targets/harary-1984-geodesic-interval-game/notes/check-check-7.py` -> **exit `0` (`PASS`)**
- **Results:**
  - **Claim 1:** `19/19` non-isomorphic graphs for $n_0 = 0..4$ (incl. empty graph $n_0 = 0$; `8` padded with explicit mirror-strategy tree check) + `34/34` non-isomorphic graphs for $n_0 = 5$.
  - **Lemma 1 & eq. ($\star$):** `76,313` vertex pairs ($\operatorname{diam}(G) = 2$, $I_{\mathfrak{g}} = I_{\ell_2}$ via direct induced-path check); `133,299` subsets (including exhaustive over **all** $2^{|V|}$ subsets when $|V| \le 15$, e.g., $P_3$ and $K_3$).
  - **Full exact minimax:** `17` games on $n_0 = 0..4$ (unpruned raw-BFS minimax for $|V| \le 16$, Lemma-1 minimax for $|V| \le 20$), all matching Node Kayles winner.
  - **Lemma 2 & $\Sigma_X$ exhaustive adversarial check:** `15,998` endgame branches across all `53` non-isomorphic graphs for $n_0 = 0..5$, `22` larger adversarial graphs (`K6`, `K6-e`, `K3,3`, `C6`, `P6`, `K1,5`, `2K3`, `K3+3K1`, `K2+4K1`, `6K1`, `W6`, `Prism6`, `C7`, `P7`, `K3+P4`, `K3,4`, `K4+K2+K1`, `Petersen_minus2`, `K4,4`, `C8`, `K2,2,2`, `K7` with $N = 91$), and `126` targeted $S_0$-neighbor branches (`P3`, `P4`, `K3`, `C5`).
  - **Case hit distribution:** `1`: 821, `2a`: 992, `2b`: 992, `2c(b)`: 992, `2c(c)`: 992, `3a(b)`: 642, `3a(c)`: 642, `3a(d)`: 642, `3b`: 642. `max_plies_after_v = 3`.
  - **Necessity check:** Unpadded $K_2$ ($|E_0| = 1$) gives $\operatorname{diam}(G) = 3$.

## 3. Candidate `verify.py` Audit & Run

- **Command:** `.venv/bin/python -B -W error -u targets/harary-1984-geodesic-interval-game/verify.py` -> **exit `0`** (`ALL VERIFICATION TESTS PASSED (0 ERRORS, 0 MISMATCHES, 1131 EXPLICIT STRATEGY BRANCHES VERIFIED)`).
- **AST purity:** `floats=0`, `complex=0`, `ast.Div=0`, imports=`['collections', 'functools']`.
- **Minor non-blocking observation:** In `verify.py` L585–586, two Schaefer `2v` display labels (`TRUE`/`FALSE`) are swapped relative to `NK` output (`0`/`1`), while both `NK` and `CIG_g` match identically (`0 == 0`, `1 == 1`). Does not affect the proof or test assertions.
