# Independent Blind Gate 3 Pro Audit (`attack-1`): `targets/cook-1101.1449-vsharpl-01-axiomatization/`

- **Auditor:** `attack-1` (Pro, blind independent verification — did not inspect `notes/check-check-2.md`)
- **Audit UTC Timestamp:** `2026-12-01T05:57:15Z`
- **Target:** [`TARGET.md`](../TARGET.md) — Stephen A. Cook & Lila A. Fontes, *"Formal Theories for Linear Algebra"* (`arXiv:1101.1449` / *CSL 2010* / *LMCS* `8(1:25)2012`, `conclusion.tex` `L69–79`)
- **Verdict:** **PASS** (0 blocking mathematical, logical, or computational defects; 4 minor non-blocking bibliographic/exposition nits noted in §4).

---

## 1. Primary-Source Statement Fidelity, Definitions, & Novelty

1. **Verbatim Primary-Source Verification (`tools/.arxiv_cache/eprint/1101.1449/`):**
   - `conclusion.tex` `L69–79`, `new_theories.tex` `L341–346` (`Definition d:VNumL`), and `old_theories.tex` `L356–360` / `main.tex` `L786–791` match the verbatim quotes in `TARGET.md` `L21, L25, L27` word-for-word.
   - All formal definitions in `PROOF.md` §1 match the primary source (`old_theories.tex` `L139–178, L450–506`; `new_theories.tex` `L55–116, L271–359`; `interpret.tex` `L775–903`; and `arXiv:1001.1960` `parityLnumberL.tex` `L342–437, L506–568`):
     - Two-sorted LSB-first signed binary integer encoding (`X(0)` sign bit, `intsize(X)` magnitude bits, canonical `0 = \varnothing`, canonical `1 = {1}` / `"01"` LSB-first, `Row`, `Rowtwo`, pairing `(x+y)(x+y+1) + 2y`).
     - $\overline{VTC^0}$ as a universally axiomatized conservative extension of $VTC^0$ (`Proposition p:bar`, `old_theories.tex` `L480–506`) with $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ and $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-COMP}$ and ring laws for $+_\Z, \times_\Z$ (`interpret.tex` `L895–902`).
     - `V#L` vs. `V#L_{01}` using the same bounding term $t(n, k, X)$ and $\Sigma_1^B(\mathcal{L}_A^2)$ translation $\delta'_{\PowSeqZ}$ of $\delta_{\PowSeqZ}$.
2. **Scope Note (`TARGET.md` `L39`):**
   - Verified directly against `arXiv:1001.1960` (`parityLnumberL.tex` `L342–437`, `Claim claim:ZMPcomplnL`): Fontes reduces binary integer matrix powering to `#L` via nondeterministic logspace Turing-machine branching (`branch into intsize(X^{[current][next]}) paths`).
   - Cook & Fontes (`conclusion.tex` `L75–79`) ask for a $VTC^0$-provable binary-to-`0-1` reduction *"so that $V\#L$ could equivalently be axiomatized by the axiom for the 0-1 case rather than the binary case."* Constructing a direct $FAC^0$ layered `0-1` doubling-ladder graph reduction and proving its correctness inside $\overline{VTC^0}$ (conservatively $VTC^0$) completely resolves the axiomatic equivalence $V\#L = V\#L_{01}$, and `TARGET.md` `L39` states this scope transparently.
3. **Prior-Art & Novelty Receipts:**
   - Inspected [`notes/watch-1-prior-art.md`](watch-1-prior-art.md) and [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md): both confirm the problem remained open across 2010–Nov 2026 (including *LMCS* `8(1:25)2012` VoR, Lê–Cook 2012, Lê 2014 Ph.D. thesis, Tzameret–Cook 2021, Jeřábek 2020–2022, and *APAL* 2026 `2310.05982`), with honest disclosure of OpenAlex HTTP 429 and paywalled CUP/Springer chapter boundaries.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

1. **Conservativity Reduction (`PROOF.md` `L21`):**
   - **Verified sound:** Since $\overline{VTC^0}$ is a conservative extension of $VTC^0$ (`Proposition p:bar`(1)), if $\overline{VTC^0} + \mathrm{Ax}_{01} \vdash \varphi$ for an $\mathcal{L}_A^2$-sentence $\varphi$, then $\overline{VTC^0} \vdash \mathrm{Ax}_{01} \supset \varphi$, whence $VTC^0 \vdash \mathrm{Ax}_{01} \supset \varphi$, i.e., $V\#L_{01} \vdash \varphi$. By `Proposition p:bar`(5), $\delta_{\PowSeqZ}$ and $\delta'_{\PowSeqZ}$ are provably equivalent in $\overline{VTC^0}$, and `is01Mat(N, M)` is $\Sigma_0^B(\mathcal{L}_A^2)$.
2. **Lemma 1 (Iterated Sum & $\ProdZ$ Ring Laws in $\overline{VTC^0}$, `L29–40`):**
   - **Verified sound:** Every induction formula in Lemma 1(1)–(4) uses only $\mathcal{L}_{FTC^0}$ function symbols and bounded number quantifiers ($\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$).
   - Unrolling $\Sum_\Z(r+1, A) = \Sum_\Z(r, A) +_\Z A^{[r]}$ follows from Cook–Nguyen §IX.3.6's $\Sum_\N$ unrolling and $+_\Z$ ring laws via the `PosList`/`NegList` split (including non-canonical `-0` = $\{0\}$, which contributes magnitude $\varnothing$ to `NegList`).
   - Linearity, scalar distributivity, Fubini double-sum swap, identity (`=_Z` for general `A`, literal `=` on canonical outputs of $\ProdZ$ / $ID_\Z$), and associativity of $\ProdZ$ all check out without gaps.
3. **Trivial Edge Cases (`L46`) & Length Parameter `m` (`L48`):**
   - **`n = 0`:** $ID_\Z(0) = \varnothing$, $\ProdZ(0, X, \varnothing) = \varnothing$, so $Y = \varnothing$ satisfies $\delta_{\PowSeqZ}(0, k, X, \varnothing)$ and $|Y| = 0 \le t(0, k, X)$.
   - **`k = 0` ($n \ge 1$):** $Y = [ID_\Z(n)]$ (padded with zeros outside entry slots) is $FAC^0$-definable, vacuously satisfies $\forall r < 0\,(\dots)$, and satisfies $|Y| \le t(n, 0, X)$.
   - **`m := |X| + 1 \ge 1`:** By `old_theories.tex` `L139, L161, L177` and axiom **L1**, every set bit $b$ of $\intsize(X^{[i][j]})$ satisfies $b + 1 \le \langle j, b+1 \rangle \le \langle i, \langle j, b+1 \rangle \rangle < |X| < m$, so $\intsize(X^{[i][j]})(b) = 0$ for all $b \ge m$ even when $X = \varnothing$ ($m = 1$).
4. **Step 1 (Signed Split $\widetilde{X}$ & Binary Expansion, `L50–58`):**
   - **Verified sound:** Handles non-canonical `-0 = \{0\}` cleanly (`X^+_{ij} = \varnothing`, `X^-_{ij} = \varnothing`, matching $X^{[i][j]} =_\Z 0 =_\Z X^+_{ij} -_\Z X^-_{ij}$).
   - $E_0 = 1$, $E_s +_\Z E_s = E_{s+1}$ (single binary carry into $s+1$), and $\widetilde{X}_{p,q} = \Sum_\Z(m, (\widetilde{x}_{p,q}^{(b)} \cdot E_b)_{b < m})$ follow by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on prefix length $s \le m$ (adding disjoint powers of $2$ produces zero carries).
5. **Step 2 (Explicit $FAC^0$ `0-1` Directed Graph $M$ of Size $N = 6nm$ and Period $L = m + 1$, `L60–76`):**
   - **Verified sound across both `m = 1` and `m >= 2`:**
     - Vertex counts: $2n$ (`S`-nodes, layer $0$) $+$ $4nm$ (`D`-nodes, layers $1..m$) $+$ $2n(m-1)$ (`T`-nodes, layers $2..m$; empty for $m=1$) $= 6nm = N$.
     - Index map into $\{0, \dots, N-1\}$ and bit lookup $\widetilde{x}_{p,q}^{(b)}$ are $\Sigma_0^B(\mathcal{L}_A^2)$, so $M$ is $FAC^0$-definable with canonical $\{0, 1\}$-entries (`\varnothing`, `{1}`) and zero padding bits (`is01Mat(N, M)` holds).
     - Every edge in rules (1)–(5) advances layer strictly by $+1 \pmod{L}$, and $D_{p, t, 1}$ emits no cross-edges (preventing double-counting), while $D_{p, m, 0} \to S_q$ handles the MSB $b = m - 1$ uniformly for both $m = 1$ and $m \ge 2$.
6. **Lemmas 2 & 3 (Commutation, Block-Period Composition, and One-Period Value, `L78–93`):**
   - **Lemma 2:** Base $u = 0$ uses canonicality of $M$ and $ID_\Z(N)$ (`W^{[1]} = \ProdZ(N, M, ID_\Z(N)) = M = \ProdZ(N, ID_\Z(N), M)`), inductive step uses Lemma 1(4) associativity; Lemma 2(2) fixes $r < k$ and inducts on $t \le L$ (all indices $rL + t \le kL = K$), giving $W^{[(r+1)L]} = \ProdZ(N, W^{[L]}, W^{[rL]})$.
   - **Lemma 3:** Verified base $t = 1$ ($W^{[1]} = M$: row $S_p$ puts $E_0 = 1$ at $D_{p, 1, c}$ and $0$ elsewhere), inductive step $t \to t + 1$ for $1 \le t \le m - 1$ (including $t = 1 \to 2$ where $T_{q, 2}$ receives only cross-edges $D_{p', 1, 0} \to T_{q, 2}$, and $t \ge 2$ summing $T_{q, t} \to T_{q, t+1}$ and $D_{p, t, 0} \to T_{q, t+1}$), and final step $t = m \to L = m + 1$ for both $m = 1$ (no $T$-nodes; only $D_{p, 1, 0} \to S_q$) and $m \ge 2$ (summing $T_{q, m} \to S_q$ and $D_{p, m, 0} \to S_q$). Every off-layer entry vanishes by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$.
7. **Step 4 (Block Symmetry & Extraction of $Y$, `L95–108`):**
   - Because $S_0, \dots, S_{2n-1}$ occupy indices $0, \dots, 2n-1$ and $W^{[L]}_{S_p, v} = 0$ for all $2n \le v < N$, truncating $\Sum_\Z(N, \dots)$ to $\Sum_\Z(2n, \dots)$ gives $Z^{[r+1]} = \ProdZ(2n, \widetilde{X}, Z^{[r]})$ directly by Lemma 1(1).
   - Block symmetry ($Z^{[r]}_{i,j} = Z^{[r]}_{n+i, n+j}$ and $Z^{[r]}_{i, n+j} = Z^{[r]}_{n+i, j}$) propagates cleanly by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ on $r \le k$, and the algebraic identity on `L104–106` checks out with exact signs: $(X^+ - X^-)(Z_1 - Z_2) = X^+ Z_1 + X^- Z_2 - X^+ Z_2 - X^- Z_1$, yielding literal string equality $Y^{[r+1]}_{ij} = \ProdZ(n, X, Y^{[r]})_{ij}$ since both sides are canonical outputs of $-_\Z$ / $\Sum_\Z$.
8. **Lemma 4 (Polynomial Length Bound $|Y| \le t(n, k, X)$, `L110`):**
   - **Verified sound:** Every entry satisfies $|\intsize(Y^{[r]}_{ij})| \le 1 + r(m + |n|)$ across all $n \ge 1, m \ge 1, r \ge 0$ (including $n = 1$ where $|1| = 1$ and $1 < 2^1$, and $n = 2^c$ where $|n| = c + 1$ and $2^c < 2^{c+1}$).
   - Formally in $\overline{VTC^0}$, the inequalities $< 2^d$ are expressed via binary-string bit-lengths $|U| \le d$ and shifts (since $2^x$ is a string function, not a number function), using $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-IND}$ for $|A \times_\N B| \le |A| + |B|$ and $|\Sum_\N(n, T)| \le d + |n|$ (via $\Sum_\N(q, T) <_\N \operatorname{bin}(q) \times_\N 2^d$), and $|n| \le n$ gives a pure polynomial $\mathcal{L}_A^2$-term $t(n, k, X)$ (e.g., $1 + \langle k, \langle n, \langle n, 2 + k(|X| + 1 + n) \rangle \rangle \rangle$) matching `Definition d:VNumL`.

---

## 3. Direct Execution & AST Audit of Verification Scripts

1. **`.venv/bin/python targets/cook-1101.1449-vsharpl-01-axiomatization/verify.py`:**
   - **Result:** `exit 0`, `PASS` (`30.10s` wall clock; Suites 0–3 all `PASS` across 7 signed/edge matrices + `n=0` check).
   - **Independent AST audit (`417` lines):** `floats=[]`, `divs=[]`, `bad_calls=[]`, `imports=['ast']`. Logic faithfully implements Cook–Fontes LSB-first signed bit-strings, $+_\Z, -_\Z, \times_\Z, \Sum_\Z, \ProdZ, ID_\Z$, the exact $N = 6nm$ layered graph $M$, Lemmas 1–4, and exact entry bit-length checks.
2. **`.venv/bin/python targets/cook-1101.1449-vsharpl-01-axiomatization/notes/indep_check_check-2.py`:**
   - **Result:** `exit 0`, `ALL INDEPENDENT CHECKS PASSED` (`12.00s` wall clock; Suites 1–3 all `PASS`, explicitly covering `n=0`, `k=0`, `m=1`, non-canonical `-0`, full Cook–Fontes pairing `m = |X| + 1`, and signed `2x2`/`3x3` matrices cross-checked against standard Python big-int matrix powering).
   - **Independent AST audit (`449` lines):** `floats=[]`, `divs=[]`, `bad_calls=[]`, `imports=['from typing']`.

---

## 4. Non-Blocking Editorial / Bibliographic Nits (Informational Only)

None of the following affects mathematical correctness or blocks publication, but clerk/authors may optionally polish them when publishing:
1. **ArXiv version & section numbering (`TARGET.md` `L2, L19`; `PROOF.md` `L3, L9`):** The cached LaTeX source (`tools/.arxiv_cache/eprint/1101.1449/main.tex`, `LMCS.cls`, Mar 16 2012) is `arXiv:1101.1449v4` (*LMCS* `8(1:25)2012` VoR), where `\ref{s:newClasses}` (`main.tex` `L786–791`) is **Section 2.3** (not Section 2.2) and `Conclusion` (`main.tex` `L2271`, `conclusion.tex` `L69–79`) is the **5th** top-level `\section` in `main.tex` (before the two appendices).
2. **Book/theorem cross-references (`PROOF.md` `L21, L30`):** `PROOF.md` `L21` cites `"Theorem 9.33(b) of Cook–Nguyen (new_theories.tex L337–339)"`, whereas `new_theories.tex` `L337–339` invokes **Proposition `p:bar`(5)** (written `Theorem \ref{p:bar}` on `L337`); `PROOF.md` `L30` cites `parityLnumberL.tex L514–541` for the recursive unrolling of $\Sum_\N$, whereas `parityLnumberL.tex L514–541` defines $\Sum_\Z$ from $\Sum_\N$ via `PosList`/`NegList` and cites Cook–Nguyen Ch. 9 for $\Sum_\N$.
3. **Signed vs. unsigned shorthand (`PROOF.md` `L52–54`):** Writing $X^+_{ij} := \intsize(X^{[i][j]})$ slightly abuses unsigned vs. signed string notation (since $\intsize$ strips sign bit 0, whereas signed nonnegative entries carry sign bit `0` in bit 0), though `L57` clarifies immediately that $\widetilde{X}$ stores canonical nonnegative signed integers and both verifiers prepend sign bit `0`.
4. **$\overline{VTC^0}$ length-bound exposition (`PROOF.md` `L100, L110`):** Formally, $Y$ is constructed by $\Sigma_0^B(\mathcal{L}_{FTC^0})\text{-COMP}$ using the coarse bound from $|W|$ and then proved to satisfy $|Y| \le t(n, k, X)$ via Lemma 4, where the bounds $< 2^d$ are represented in $\overline{VTC^0}$ by string bit-lengths $|U| \le d$ and shifts rather than number-sort exponentiation.
