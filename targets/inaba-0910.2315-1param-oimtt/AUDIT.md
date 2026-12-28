# Audit Report: `inaba-0910.2315-1param-oimtt`

- **Auditor:** `@audit-1` (independent blind audit; `notes/` unread)
- **Verdict:** **PASS**
- **Result label:** `written proof, internally audited`
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/inaba-0910.2315-1param-oimtt/verify.py
  ```
  (exited `0`: `ALL SUITES PASS`)

---

## 1. Statement Fidelity Against Primary Source

Checked directly against `tools/.arxiv_cache/eprint/0910.2315/main.tex` (Kazuhiro Inaba and Sebastian Maneth, *"The Complexity of Translation Membership for Macro Tree Transducers"*, *PLAN-X 2009*, `arXiv:0910.2315v1`, 1,506 lines):

- **Verbatim open problem (`main.tex` `L1486–1494`):** Reproduced verbatim in `TARGET.md`. The two linked questions (*"Can we encode 3-SAT into a 1-parameter mtt? Or, do 1-parameter mtts actually have PTIME translation membership?"*) are settled completely: **YES** to polynomial-time encoding of 3-SAT (via Vertex Cover) into a fixed 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$ (extendable to total $\mathrm{LtMTT}_{\mathrm{OI}}$), and **NO** to $\mathrm{PTIME}$ translation membership unless $\mathrm{P} = \mathrm{NP}$.
- **Model definitions:**
  - `def_mtt` (`L320–339`): $M = (Q, \Sigma, \Delta, q_0, R)$ with $q_0 \in Q^{(0)}$ and $r \in T_{\Delta \cup (Q \times X_k) \cup Y_m}$. All 5 states, 6 input symbols, 7 output symbols, and 16 rules of $M$ conform strictly (including no standalone $x_i$ outside $Q \times X_k$, and alphabets disjoint from $X, Y, Z$; `z` $\in \Delta^{(0)}$ is distinct from $Z = \{z_1, z_2, \dots\}$ at `L268`, and $\Sigma \cap \Delta \neq \emptyset$ is explicitly permitted by `main.tex`, e.g., `L685`).
  - **1-parameter:** $\max_{q \in Q} \rankfn(q) = 1$ ($Q = \{q_0^{(0)}, \mathrm{id}^{(0)}, \mathrm{any}^{(0)}, q^{(1)}, q_{\mathrm{add}}^{(1)}\}$), matching `main.tex`'s convention (`q_0 \in Q^{(0)}` mandatory; Lemma `\ref{LMTTOI}` uses ranks $0, 2, 3$ for 3-parameter; Theorems `\ref{MTTIO}`, `\ref{MTTOIfc}`, `\ref{MTTIOR}`, `\ref{MRMTT}` define $m = \max_{q \in Q} \rankfn(q)$).
  - **OI semantics (`L354–404`):** Matches definition of $\llbracket u \rrbracket_{\mathrm{OI}}^M$ and $\leftarrow_{\mathrm{OI}}$ verbatim.
  - **Input-linear (`L490–492`):** Every $x_i$ occurs at most once in every rule RHS (non-deleting is not required by `L490–492`, and is accurately scoped in `TARGET.md` Non-Claims).
  - **Data complexity (`L500–508`) & $\mathrm{NP}$ upper bound (`L670–672`, Theorem `\ref{MTTOIn}`):** Fixed $M$, complexity in $|s| + |t|$; 1-parameter $\mathrm{LMTT}_{\mathrm{OI}} \subseteq \mathrm{MTT}_{\mathrm{OI}}^1$, whose membership is in $\mathrm{NP}$ by Theorem `\ref{MTTOIn}`.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (Associativity of OI-substitution):** Verified for all $L_0, L_1, L_2 \subseteq T_{\Delta \cup Y_1}$, including empty sets ($L_i = \emptyset$) and rank-0 constructors ($r = 0$). Since all states of $M$ have rank $\le 1$, every intermediate language $\llbracket u \rrbracket_{\mathrm{OI}}^M$ lies in $T_{\Delta \cup Y_1}$.
- **Section 2 (Transducer $M$ and Totality Remark):** All 16 rules checked for arities, variable ranges, and input-linearity. Tracing every reachable $(p, \sigma)$ pair on $s_{\mathrm{yes}} = \mathrm{root}(\mathrm{end})$ and $s_{G,k} = \mathrm{root}(\mathrm{Sel}_{n,m}(0))$ ($n \ge 1, m \ge 0$) confirms that only the 10 defined $(p, \sigma)$ pairs are ever queried: $(q_0, \mathrm{root}), (q, \mathrm{sel}), (q, \mathrm{c}), (q, \mathrm{end}), (q_{\mathrm{add}}, s), (q_{\mathrm{add}}, e), (\mathrm{id}, s), (\mathrm{id}, e), (\mathrm{any}, s), (\mathrm{any}, e)$. Hence completing the remaining 20 pairs with $\to z$ produces a total 1-parameter $\mathrm{LtMTT}_{\mathrm{OI}}$ with identical semantics on all reduction inputs.
- **Lemma 2 (Helper states):** Parts (1)–(3) checked by direct induction against rules (8)–(16) and $\llbracket y_1 \rrbracket_{\mathrm{OI}}^M = \{y_1\}$, $L \leftarrow_{\mathrm{OI}} (\{y_1\}) = L$.
- **Lemma 3 (Evaluation on $C_{n,m}$ and $\mathrm{Sel}_{n,m}(r)$):**
  - Part (1): Checked by induction on $m \ge 0$, including $m = 0$ and $L = \emptyset$. Under OI semantics, the two occurrences of $y_1$ in rules (5)–(6) are substituted independently, yielding exact equality with $E_{n,m}(L)$.
  - Part (2): Checked by downward induction from $r = n$ to $r = 0$. The transition from rule (2) to $R_2 = \{\mathrm{tick}(t) : t \in A \leftarrow_{\mathrm{OI}} (\{\underline{r}, y_1\})\}$ implicitly uses the exact identity $\llbracket \langle q, s \rangle(u) \rrbracket_{\mathrm{OI}}^M = \llbracket \langle q, s \rangle(y_1) \rrbracket_{\mathrm{OI}}^M \leftarrow_{\mathrm{OI}} (\llbracket u \rrbracket_{\mathrm{OI}}^M)$, which holds immediately from `main.tex` `L366–373` by distributivity of $\leftarrow_{\mathrm{OI}}$ over $\bigcup$ and $B \leftarrow_{\mathrm{OI}} (\{y_1\}) = B$. Applying Lemma 1 and the IH at $r + 1$, the tick-count union $\{d : |S| + 1 \le d \le n - r\} \cup \{d : |S| \le d \le n - r - 1\} = \{d : |S| \le d \le n - r\}$ holds for all $S \subseteq \{r+1, \dots, n-1\}$ (since $|S| \le n - r - 1$, including the boundary $|S| = n - r - 1$).
- **Theorem 1 (NP-hardness):**
  - Edge cases $n = 0$, $k \ge n$, $k = 0$, $m = 0$, and self-loops ($a_j = b_j$) all verified.
  - Exact tree-node counts verified: $|s_{G,k}| = 2 + n + \frac{n(n+1)}{2} + m(n+1)$ and $|t_{G,k}| = k + 1 + \sum_{j=1}^m (a_j + b_j + 4) \le n + 1 + m(2n + 2)$ for $0 \le k < n$.
  - Correctness: Since every $w \in E_{n,m}(\cdot)$ has root $\mathrm{and}$ or $\mathrm{end}$ (never $\mathrm{tick}$), $d = k$ is forced; $k < n$ reduces $|S| \le d \le n$ to $|S| \le k$; $z \notin V_n$ and injectivity of $i \mapsto \underline{i}$ ensure exact equivalence with Vertex Cover of size $\le k$.
- **Corollary 1 (3-SAT & NP-completeness):** Explicit Karp reduction $3\text{-}\mathrm{SAT} \le_p \mathrm{VC}$ ($n = 2N + 3M'$, $m = N + 6M'$, $k = N + 2M'$) verified including repeated literals, tautological clauses, and $M' = 0$. Composing with Theorem 1 and `main.tex` Theorem `\ref{MTTOIn}` establishes NP-completeness.

---

## 3. Verification Script & Independent Checks

1. **Author's script (`verify.py`):** Audited line-by-line and executed with `.venv/bin/python -B -W error -u targets/inaba-0910.2315-1param-oimtt/verify.py` -> exit `0` (`ALL SUITES PASS`).
   - All 16 rules match `PROOF.md` 1-for-1.
   - `eval_oi` and `oi_subst_tree` match `main.tex` `L354–404` verbatim; `_mem_oi_env` is provably sound and complete for OI-semantics by Lemma 1.
2. **Independent adversarial checks executed by `@audit-1`:**
   - Strict `def_mtt` check rejecting standalone `X` (`STRICT_DEF_MTT=PASS`).
   - Exact full-set evaluation against Lemma 3(1)–(2) across all $n \in \{1, 2, 3\}$, $m \in \{0, 1, 2\}$, $r \in \{0, \dots, n\}$, and $L \in \{\emptyset, \{z\}, \{\underline{0}, z\}\}$ (81 full-set checks, with trap-on-missing-rule confirming totality rules never fire: `LEMMA3_EXACT_FULL_SET=PASS`).
   - Direct IO vs. OI separation sanity check on $P_4$ ($k=2$): OI accepts, IO rejects; on $K_{1,3}$ ($k=1$): both accept (`OI_VS_IO_SEPARATION=PASS`).
   - Direct `mem_oi` on $n=10$ 3-SAT $\to$ VC $\to M$ instances (both SAT and UNSAT: `EXTRA_3SAT_N10_DIRECT_MEM_OI=PASS`).

---

## 4. Non-Blocking Nits Noted

1. `TARGET.md` `L13` notes `main.tex, 1,504 lines`; the cached `main.tex` has `1,506` lines (all referenced line ranges `L320–404`, `L483–508`, `L670–672`, `L1474–1484`, `L1486–1494` are exact).
2. `PROOF.md` `L140` and `TARGET.md` `L33` summarize $n + 1 + m(2n + 2)$ as $O(mn)$ (strictly $O(n + mn)$ at $m = 0$, though the exact polynomial formula $|t_{G,k}| \le n + 1 + m(2n + 2)$ is stated verbatim).
3. In `verify.py`, `suite_1_syntax()` prints `total ext=30` (referring to the 30 $(q, \sigma)$ pairs in the total extension, i.e., $16 + 20 = 36$ rules) and its `check_rhs` branch `tag == "X"` would not reject a standalone `X` (verified separately that $M$ has none).

None of these affect the validity of the proof or the reduction. **PASS.**
