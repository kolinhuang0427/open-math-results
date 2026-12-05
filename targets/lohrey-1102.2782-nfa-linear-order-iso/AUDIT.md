# Blind Adversarial Audit: `lohrey-1102.2782-nfa-linear-order-iso`

- **Auditor:** `audit-9` (strictly blind Pro adversarial audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1102.2782` `1.tex` — zero `notes/*` or board commentary inspected).
- **Date (UTC):** 2026-12-05
- **Verdict:** **`PASS`** (0 blocking defects; 7 minor non-blocking exposition/code-hygiene notes documented below).

---

## 1. Primary-Source Verification (`arXiv:1102.2782`)

Checked every definition, section/line reference, open problem quote, and cited theorem verbatim against `tools/.arxiv_cache/eprint/1102.2782.src` (`1.tex`, Feb 14, 2011):

- **Lexicographic order & $\varepsilon$-free NFAs:** `PROOF.md` line 13 matches `1.tex` §2 lines 287–290 verbatim; NFA definition ($\delta \subseteq Q \times \Sigma \times Q$, $\varepsilon$-free) matches `1.tex` §2.2 lines 375–380; logspace reduction convention (`PROOF.md` line 16) matches `1.tex` §2.1 line 299 verbatim.
- **Open problem statement:** Matches `1.tex` §4.7 (`\subsection{Lower bounds for regular linear orders}`, lines 3795–3851, `thm:PSPACE-NFA-lex`) and §5 (`\section{Conclusion and open problems}`, Table 2 `tab-lex` lines 4154–4161 & lines 4162–4164). `PROOF.md` line 4 accurately notes that `TARGET.md` refers to these exact line ranges under journal numbering (§6.2 / §7).
- **Cited results:** `thm:Ptime-reg-words` (`1.tex` line 1862), `thm:EXPTIME-hard` (`1.tex` line 1471, Claims 1–2 lines 1568–1660, $\phi_\circ$ lines 1540–1546), `thm:Ptime-complete-ST` (`1.tex` line 3631 & `KuLiLo10` Lemma 23 line 3750), `prop:skel` (`1.tex` line 1959, `[BloomE05, Corollary 73]`), `def:systemR` (`1.tex` line 2045), `lem:merge` (`1.tex` line 2097, `[BloomE05, Lemma 24 & Corollary 32]`), and all bibliography entries (`BloomE05`, `CKS81`, `Heilbrunner80`, `KuLiLo10`, `Ros82`, `StMe73`) match `1.tex`.

---

## 2. Line-by-Line Mathematical Audit

### Section 3 — Upper Bound ($\mathsf{EXPTIME}$, line 43)
- **Sound.** Emptiness is handled first in $\mathsf{P}$ (covering the empty-language edge case outside $\mathrm{Reg}(\Sigma_0)$), followed by subset determinization and `thm:Ptime-reg-words` (viewing each DFA as a unary-colored partitioned DFA).
- **Non-blocking Note 1 (`PROOF.md` line 43):** States subset determinization and total runtime as "$2^{O(n_1 + n_2)}$", omitting the polynomial factor in $|\Sigma|$ when $\Sigma$ is part of the input; the bound is $\mathrm{poly}(|\Sigma|, 2^{n_1}, 2^{n_2}) \subseteq 2^{O(|\mathcal{A}_1| + |\mathcal{A}_2|)} \subseteq \mathsf{EXPTIME}$.

### Sections 4 & 5 — Bloom–Ésik Condensation & Cancellation Theory (lines 47–223)
- **Lemma 2 (Shuffle Skeleton Lemma, lines 69–81):** **Airtight.** Verified on all edge cases including $m = 1$ and singleton copies $X_j$ ($|X_j| = 1$): singletons are closed, cannot contain uniform subwords, have neither predecessor nor successor in $[X_1, \dots, X_m]^\eta$, and therefore form standalone singleton blocks matching $\widehat{X_j}$.
- **Type Disjointness (lines 97–115):** **Airtight.** Every $\zeta$-block is neither left-closed, right-closed, uniform, nor adjacent to any uniform subword without blocking it, so no block crosses $\zeta$ at $k = 0 \to 1$. The 6 constructors have 6 pairwise-distinct first-block labels in $W^{(1)}$: $\{\mathbf{7}, \mathbf{8}, \eta, \mathbf{9}, \mathbf{2}, \mathbf{5}\}$.
- **Lemma 3 (Exact Condensation Structure & Uniform Block Invariant, lines 117–161):** **Sound.** Verified induction on both `Shuf` and `Pair` terms, including mixed shuffle depths and lower-depth `Shuf` subterms sandwiched between identical-depth `Shuf` subterms:
  - At every even level $k = 2d$, all `Shuf` subterms with $\mathrm{sd} < d$ have already collapsed and merged with their surrounding finite blocks into single finite blocks whose original intervals still start with $\zeta + \mathbf{6}$ (or $\mathbf{2} + \zeta$) and end with $\mathbf{5} + \zeta$ (or $\zeta + \mathbf{4}$), hence never belong to any $\Delta$ (whose colors all have original interval a `Pair`-term starting with $\mathbf{2}$ and ending with $\mathbf{4}$).
  - **Non-blocking Note 2 (`PROOF.md` line 153):** Writes $S_j^{(k)} = b_5^{(k)} + M_j^{(k)} + b_6^{(k)}$ for "any $k \ge 1$" with $k < 2d$, whereas at $k = 1$ it is $\mathbf{5}\,\zeta\,M_j^{(1)}\,\zeta\,\mathbf{6}$ (the two letters merge into $b_5^{(2)}, b_6^{(2)}$ at $k = 1 \to 2$, as accurately stated in lines 138–140). Lines 154–159 also compress the inner induction on $k$ tracking the merge of collapsed lower-depth singletons $[\Delta_{S_j}^\eta]$ at odd-to-even steps $2d+1 \to 2d+2$, though the invariant holds cleanly.
- **Lemma 4 (Initial Interval Rank Sublemma, lines 165–179):** **Sound.** Verified that any union of original blocks $R = \pi_1^{-1}(R_1)$ satisfies $R^{(1)} = R_1$ and that no uniform subword merges across the boundary of $M^{\mathrm{left}}$ for $0 \le k \le 2d-1$.
  - **Non-blocking Note 3 (`PROOF.md` lines 173–174):** In the `Shuf` case, Case 3 ("ends at an irrational cut of $\mathbb{Q}$ strictly inside $M$") omits open rational cuts $(-\infty, q_0) \cap \mathbb{Q}$ (which likewise give $M^{\mathrm{left}} \cong M$ and reduce identically to Case 2), and Case 4 ("ends strictly inside a copy $C_0$") omits closed rational cuts $(-\infty, q_0] \cap \mathbb{Q}$ (which give $R' = C_{q_0}$, handled verbatim by Case 4 since line 177 already uses only that nothing lies to the right of $(R')^{(2d)}$ in $R^{(2d)}$). Note also that the top-level invocation in Theorem 5(3) (line 205) cuts strictly inside $C$ because $\psi(v_1)$ has label $\zeta \notin \{\mathbf{2}, \mathbf{4}\}$.
- **Theorem 5 (Cancellation Theorem, lines 183–223):** **Airtight.**
  - (1) Type Disjointness: immediate from distinct first-block signatures.
  - (2) Shuf Cancellation: $\mathrm{sd}(S_i)$ is determined by the least $k$ with $|S_i^{(k)}| = 1$ ($k = 2\mathrm{sd}(S_i)+2$); middle element of $S_i^{(2s+1)}$ determines $\Delta_i^\eta$, hence the color set $\Delta_i = \{P_i^{(2s)}, Q_i^{(2s)}\}$, hence $\{P_1, Q_1\} = \{P_2, Q_2\}$ up to isomorphism (including when $P_1 \cong Q_1$).
  - (3) Pair Cancellation: Maximal finite initial segment $F_{i,0}\mathbf{5}\zeta$ pins $\psi(u_1) = u_2$; contradiction via $M_{1,1} \cong M_{2,1} + R$ at level $2t$ ($\Delta_{2,1}^\eta + r^*$ is infinite with a maximum, whereas $M_{1,1}^{(2t)}$ is either finite or has no maximum for all $t_1 \lessgtr t$) pins $\psi(v_1) = v_2$; contracting outermost `Shuf`s to $\square$ and using parenthesis balance $\mathrm{bal}(\mathbf{3}) = 1$ uniquely pins the explicit middle $\mathbf{3}$ and yields $X_1 \cong X_2, Y_1 \cong Y_2$.

### Section 6 — `APSPACE` Reduction, Flooding Transducers, and Binary Encoding (lines 226–339)
- **Section 6.1 (Well-Formed Trees, lines 228–245):** **Airtight.** Splitting `1.tex`'s $a$ into $a_\wedge, a_\vee$ matches $\mathrm{bool}(T|_u)$ at $\mathrm{cut}(T)$ and König's lemma yields finite $\mathrm{pref}(\mathrm{cut}(T))$ with leaves $\mathrm{cut}(T)$.
- **Section 6.2 (Lemma 6, Transducers $\mathcal{T}_1, \mathcal{T}_2$, Lemma 7, lines 246–309):** **Airtight.**
  - **Non-blocking Note 4 (`PROOF.md` line 267):** In the density proof of $(\mathcal{F}; \le_{\mathrm{lex}}) \cong \eta$, the proper-prefix case writes $v = u c w 1$ ($c \in \Sigma, w \in \Sigma^*$), omitting the length-difference-1 subcase $v = u 1$ (e.g. $u = 21, v = 211$); writing $v = u y$ ($y \in \Sigma^* 1$) covers it directly via the same witness $u <_{\mathrm{lex}} u 0 1 <_{\mathrm{lex}} u 1 = v$.
  - Every sink transition emits words ending in `1` and every non-$a_\wedge, a_\vee$ transition starts with `2` or `5`, so at any cut node $u \in \mathrm{cut}(T)$, **every** word emitted from the arbitrary infinite/cyclic subtree $r_\circ U$ below $u$ (even if $U$ triggers $a_\wedge$ emitting $\mathcal{F}^+$ starting with `1`) is prefixed by `27` or `53...27`, forcing it into $\mathcal{F}$. Unioning with $\mathcal{F}$ (or $\mathcal{F}^+$) erases the entire subtree below $\mathrm{cut}(T)$ identically as a language ($\mathcal{T}_1(T|_u) = \mathcal{F}$, $\mathcal{T}_2(T|_u) \in \{\mathcal{F}, \mathcal{F}^+\}$).
  - Checked all 6 node shapes of Lemma 7 and all 8 rows of the transition table: exact match to Torán's `Pair`/`Shuf` invariant.
- **Section 6.3 (`APSPACE` Stockmeyer–Meyer Construction & Logspace Splicing, lines 310–335):** **Sound.**
  - Configuration length $|c_i| = n + 3$, block length $N = n + 4$, and explicit rule prefix $\tau_i = b_i[0]$ make $c_{i-1} \vdash_M^{\tau_i} c_i$ locally deterministic given $\tau_i$; 5-symbol window $(c_{i-1}[k-2], \dots, c_{i-1}[k+2])$ is exact for $d \in \{L, S, R\}$ (needed for $d = L$ at $k = p - 1$, which reads $k + 1, k + 2$); off-tape moves produce strings outside $\triangleleft \Gamma^* Q \Gamma^+ \triangleright$ caught by Components (a)+(b)/(d).
  - All 4 components (a)–(d) of $\mathcal{A}_w$ are coaccessible in logspace without reachability preprocessing; parity alignment ($m$ even $\leftrightarrow Q_\forall \leftrightarrow \phi_\wedge$, invalid $b_{m+1}$ gets $a_\vee \mapsto \mathrm{TRUE}$ neutral for $\wedge$; $m$ odd $\leftrightarrow Q_\exists \leftrightarrow \phi_\vee$, invalid $b_{m+1}$ gets $a_\wedge \mapsto \mathrm{FALSE}$ neutral for $\vee$) is exact.
  - Splicing fresh $\varepsilon$-free continuation NFAs (source with no incoming edges, unique final with no outgoing edges) and fresh sink NFAs (source with no incoming edges) into $\mathcal{A}_{\mathrm{tree}}$ creates zero spurious paths and yields $L(\mathcal{B}_i) = \mathcal{T}_i(T_w)$ even when $\mathcal{A}_{\mathrm{tree}}$ is nondeterministic (using prefix-closedness of $\mathcal{A}_{\mathrm{tree}}$). Entire pipeline is logspace-computable.
  - **Non-blocking Note 5 (`PROOF.md` lines 312–314):** As in `1.tex` line 1508, $c_0 = \triangleleft q_0 w \triangleright \in \triangleleft \Gamma^* Q \Gamma^+ \triangleright$ implicitly assumes $n = |w| \ge 1$ (the single empty input $w = \varepsilon$ is handled trivially in logspace by a hardcoded constant output or non-empty padding).
- **Section 6.4 (Binary Alphabet $\{0 < 1\}$, lines 336–339):** **Airtight.** Fixed-length 4-bit binary code $h : \{0,\dots,9\}^* \to \{0,1\}^*$ strictly preserves both $\le_{\mathrm{pref}}$ and first-divergence comparisons, hence is an order isomorphism; 4-edge path replacement with fresh internal states is logspace-computable and $\varepsilon$-free.

---

## 3. Mechanical & Independent Adversarial Verification

1. **Direct run of `verify.py`:**
   Ran `.venv/bin/python -u targets/lohrey-1102.2782-nfa-linear-order-iso/verify.py`: exited `0`, output `ALL CHECKS PASSED (PASS)` (`minDFA=(66,66)`, `binMinDFA=(276,276)`, `rk=(6,6)`, `iso=True` for `w=0`; `minDFA=(68,68)`, `binMinDFA=(285,285)`, `rk=(6,6)`, `iso=False` for `w=1`).
2. **AST zero-float check on `verify.py`:**
   Confirmed `0` float/complex literals, `0` `float`/`complex`/`Decimal`/`Fraction` calls or names, `0` `ast.Div` (`/`), and `0` `ast.Pow` (`**`). Only imports: `__future__`, `sys`, `collections.deque`, `dataclasses.dataclass`, `typing.Any`.
3. **Code inspection of `verify.py` (2 minor non-blocking defects found):**
   - **Non-blocking Note 6 (`verify.py` line 118):** In `canon_zeta(lper, mid, rper)`, `M = lp[:li] + mid + (rp[ri:] if ri > 0 else ())` swaps the left and right rotation remainders. Writing `lp = A + B` with `A = lp[:li]`, `B = lp[li:]`, `lp0 = B + A`, we have `(A B)^{w*} = (B A)^{w*} B = lp0^{w*} + lp[li:]` (for `li > 0`) and `(A B)^w = A (B A)^w = rp[:ri] + rp0^w` (for `ri > 0`). Thus `canon_zeta(("1","0"), (), ("1","0"))` fails to reduce to `("ZETA_PER", ("0","1"))`. Instrumentation of `verify.py` confirmed **`0` calls** to `canon_zeta` with `len(lp) > 1`, `len(rp) > 1`, or `len(mid) > 0` during the entire execution (all $\zeta$-blocks have unary period `("x",)`), so no check in `verify.py` is affected.
   - **Non-blocking Note 7 (`verify.py` lines 360–391, 844, 904):** `skeleton(Shuf)` assumes Lemma 2's closedness precondition without runtime assertion (instrumentation confirmed `0` non-closed `Shuf` calls during `verify.py`); lines 844/904 print `"Theorem 1"` where `PROOF.md` numbers the Cancellation Theorem as `Theorem 5`.
4. **Additional independent stress tests (run via `.venv/bin/python` in scratch):**
   - Exact DFA language equality (`L(B1) == F`, `L(B2) == F` or `F^+`) verified at `TRUE`/`FALSE` cut nodes with mixed cyclic tails containing `a_and` (emitting `1`-prefixed words in `F^+`).
   - Mixed-depth sandwiched `Pair(Pair(s2, s1), s2)` (`sd=1` between identical `sd=2` shuffles), `Shuf(P, P)` vs `Shuf(P, Q)`, and Lemma 4 closed rational cuts `M2 + p1` / nested closed rational cuts: all passed.
   - Exhaustive verification of the 5-symbol window rule against direct ATM steps for all valid configurations of length $n+3$ ($n = 1, 2, 3$) across $L, S, R$ moves (including off-tape moves).
   - End-to-end well-formedness + raw/binary NFA isomorphism tests for $K = 3, N = 1$ (testing multi-step prefix codes $\phi_\circ$) and $K = 2, N = 2$ (testing multi-symbol blocks $b_i \in \{0, 1\}^2$): all passed (`rk=(8,8)`).
   - Exhaustive order-preservation check of 4-bit binary encoding on all $1110$ words of length $1 \le |w| \le 3$ over $\{0,\dots,9\}$: passed.

---

## 4. Final Verdict

**`PASS`** — The proof in `PROOF.md` establishes Theorem 1 ($\mathsf{EXPTIME}$-completeness of NFA regular linear-order isomorphism under logspace reductions, even over $\{0 < 1\}$) completely and rigorously, settling the sole remaining open entry in Table 2 of Lohrey–Mathissen (`arXiv:1102.2782`), with zero blocking gaps and zero-float mechanical verification confirmed.
