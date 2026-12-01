# Independent Gate 1 + Gate 2 Verification Receipt (`check-1`)

**Target:** `targets/jiraskova-0907.5072-dfa-positional-addition/`
**Primary Source:** `tools/.arxiv_cache/eprint/0907.5072.src` -> `e16_jiraskova.tex` (Jirásková & Okhotin, *DCFS 2009* / *JALC* 2010, `arXiv:0907.5072v1`)
**Checker:** `check-1`
**Verdict (Pass-2):** **PASS** (Gate 1 verbatim fidelity + Part I complete/partial DFAs including `PROOF.md` `L79–81` `(1,1)`-last liveness fix + Part II all-$k \ge 2$ base-$k$ prefix-trie simulation + `verify.py` Suites 1–6 + `notes/indep_check_check-1.py` 5/5 checks + AST hygiene all pass with `0` blocking defects)

---

## 1. Gate 1 — Statement & Definition Fidelity (`e16_jiraskova.tex`)

- **Open problem quote (`TARGET.md` L16 vs `e16_jiraskova.tex` L1192–1202):** Verbatim match.
- **Automata & operation definitions (`e16_jiraskova.tex` L146–195, L272–287, L311–323, L349–485):**
  - $\Sigma_k = \{0, 1, \dots, k-1\}$, positional value $\bm{(}a_{\ell-1}\cdots a_0\bm{)}_k = \sum_{i=0}^{\ell-1} a_i k^i$, addition $K \boxplus^R L = (K^R \boxplus L^R)^R$ (least-significant digit first).
  - Note: `e16_jiraskova.tex` L354 has a minor source typo writing $L(A) \cap \mathtt{0}\Sigma_k^* = \emptyset$ (duplicated in `TARGET.md` L18 as $\Sigma_k^* \setminus \mathtt{0}\Sigma_k^*$), whereas LSD-first addition $(K^R \boxplus L^R)^R$ and Lemma 1 (`e16_jiraskova.tex` L380–475) require no *trailing* zero ($L(A), L(B) \subseteq \Sigma_k^* \setminus \Sigma_k^* \mathtt{0}$). `PROOF.md` enforces the stricter condition $L \subseteq \Sigma_k^+ \setminus \Sigma_k^* \mathtt{0}$ for both Theorems 1 and 2.
  - Theorem 1 covers $k \ge 200$ (`g_k^{part}(m,n) >= 2^{2mn}`, `g_k(M,N) >= 2^{2(M-1)(N-1)}`, $\log_2 g_k(M,N) = (2+o(1))MN$ as $M,N \to \infty$); Theorem 2 (`#1858`) covers **every** fixed base $k \ge 2$ ($\log_2 g_k(M,N) = \Theta_k(MN)$ for $\boxplus^R$).

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (Parts I & II)

### Part I (Theorem 1, $k \ge 200$)
- **Witnesses $A_m, B_n$, Sum NFA $C$, Lemma 1, Reachability & Lemma 2:** All 240 `(a, b, c)` triples for $k \ge 200$, $Q^A/Q^B$ exclusion for `12, 95`, full-NFA isolation, complete-DFA `2^{2(M-1)(N-1)}`, and `(2+o(1))MN` asymptotics (`M,N -> \infty`) are verified sound.
- **Stage 3 `(1,1)`-last partial-DFA liveness fix verified (`PROOF.md` `L79–81`, `verify.py` `L258–264`, `L424`):** Stage 3 now explicitly orders `(1, 1)` **last** whenever `(1, 1) \notin S_0`, so $x_{(\emptyset,\emptyset)}$ ends on `2`, entering `(A, 1, 0), (B, 1, 0) \in F` (live, cannot be $\bot$ in a partial DFA, while still rejecting all $y_{(p, q, c)}$). `verify.py` L424 directly asserts `(reached[0][1] & acc_mask) != 0` at `(2, 2)` and `(2, 3)`.

### Part II (Theorem 2, All Fixed Bases $k \ge 2$)
- **Digit table $D_A^*, D_B^*$ (`L93–104`):** For $k \in \{2, \dots, 199\}$ and minimal $L \ge 2$ with $K = k^L \ge 650$, $K - 440 \ge 210 > 166$ and $\alpha_1 > \alpha_0 = K - 220 \ge K/2 \ge k^{L-1}$. Checked all 9 regime products of $D_A^* \times D_B^* \times \{0, 1\}$: target set $T^* = \{22, 18, 16, 2, 60, K-440, K-419\}$ hits exclusively the intended roles, and $d_{\mathrm{acc},0}^*, d_{\mathrm{acc},1}^* \notin D_A^* \cup (D_A^*+1) \cup D_B^* \cup (D_B^*+1) \pmod K$.
- **Prefix-trie DFAs $A'_r, B'_s$ & complete $\widetilde{A}'_r, \widetilde{B}'_s$ (`L106–109`):**
  - Accepting state $\mathsf{acc}_A$ (resp. $\mathsf{acc}_B$) is distinct from hub `1`, has no outgoing non-sink transitions, and is entered only on role `5` ($\alpha_0, \alpha_1 \ge k^{L-1}$, so $L$-th digit is nonzero). Thus $L(A'_r), L(B'_s) \subseteq \Sigma_k^+ \setminus \Sigma_k^* 0$.
  - State counts satisfy $m' \le r + 11(L-1)r + 1 < 11Lr$ (complete $M' \le 11Lr + 2$) and $n' \le s + 13(L-1)s + 1 < 13Ls$ (complete $N' \le 13Ls + 2$).
- **Block-boundary simulation & Myhill–Nerode bound (`L111–127`):**
  - On the **partial-DFA** Sum NFA $C'$ (for $L(A'_r) \boxplus^R L(B'_s) = L(\widetilde{A}'_r) \boxplus^R L(\widetilde{B}'_s)$), during every macro-block $\beta(d)$ ($d \in \{22, 18, 16, 2, 60\}$), $\mathsf{acc}_A$ and $\mathsf{acc}_B$ are unreachable, so $Q^{A'} = Q^{B'} = \emptyset$ and all active states at block boundaries lie strictly in $P \times Q \times \{0, 1\}$ (no internal trie states occupied).
  - Note on complete-DFA Sum NFA vs partial-DFA Sum NFA: if one constructs $C'$ directly from the complete DFAs $\widetilde{A}'_r, \widetilde{B}'_s$, dead-sink states `(AB, sink_A, ...)` / `(A, sink_A, 0)` appear in $\delta$, which never accept and leave the Myhill–Nerode classes unchanged; `PROOF.md` L113 properly builds $C'$ from the partial DFAs $A'_r, B'_s$ (equal language).
  - Suffix $y'_{(p, q, c)} = \beta(22)^{(1-p)\bmod r}\beta(18)^{(1-q)\bmod s}\beta(d_{\mathrm{acc}, c}^*)\mathtt{1}$ uniquely reaches $(\mathsf{acc}_A, \mathsf{acc}_B, 1)$ after $\beta(d_{\mathrm{acc}, c}^*)$ iff $(p', q', c') = (p, q, c)$, then transitions on $\mathtt{1}$ to $q_{\mathrm{acc}} \in F_{C'}$.
  - Complete-DFA padding (`L127`): $r = \lfloor(M-2)/(11L)\rfloor \ge M/(22L)$ for all $M \ge 22L + 2$ and $s = \lfloor(N-2)/(13L)\rfloor \ge N/(26L)$ for all $N \ge 26L + 2$, giving $g_k(M, N) \ge 2^{2rs} = 2^{\Omega_k(MN)}$ and $\log_2 g_k(M, N) = \Theta_k(MN)$.

---

## 3. Verification Runs & AST Hygiene

1. **Independent verifier (updated before inspecting updated `verify.py`):** `notes/indep_check_check-1.py`
   - Command: `.venv/bin/python -u targets/jiraskova-0907.5072-dfa-positional-addition/notes/indep_check_check-1.py`
   - Result: Exit `0`, `ALL CHECKS PASSED`:
     - `[1/5]`–`[3/5]` Part I checks (`k=200..500`, semantics, full-NFA isolation, `(2,2)` & `(2,3)` reachability).
     - `[4/5]` Exhaustive Part II macro-digit table `T*` for **every** $k \in \{2, \dots, 199\}$.
     - `[5/5]` End-to-end digit-by-digit full base-$k$ NFA $C'$ simulation across all $256$ subsets for `k = 2` (`L = 10, K = 1024`) and `k = 3` (`L = 6, K = 729`) — verified both exact hub states on partial-DFA $C'$ and full Myhill–Nerode separation on complete-DFA $C'$.
2. **Existing verifier:** `verify.py`
   - Command: `.venv/bin/python -u targets/jiraskova-0907.5072-dfa-positional-addition/verify.py`
   - Result: Exit `0`, **Suites 1–6 PASS**, `ALL VERIFICATION SUITES PASS`.
3. **AST hygiene audit (both files):**
   - `verify.py`: `lines=693 floats=[] divs=[] float_calls=[] random=[]`
   - `notes/indep_check_check-1.py`: `lines=569 floats=[] divs=[] float_calls=[] random=[]`
