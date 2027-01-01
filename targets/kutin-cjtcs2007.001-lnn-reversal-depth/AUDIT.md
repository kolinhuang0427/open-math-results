# Blind Adversarial Audit: `kutin-cjtcs2007.001-lnn-reversal-depth`

- **Verdict:** `PASS` *(Complete, self-contained, and mathematically airtight proof of both $\mathrm{size}(P_n) = n^2 - 1$ for all $n \ge 1$ and $\mathrm{depth}(P_n) = 2n + 2$ for all $n \ge 3$, settling the verbatim open problem in Kutin–Moulton–Smithline 2007 §8 p. 16. Zero blocking or mathematical defects; three minor non-blocking editorial polish notes are recorded in §4.)*
- **Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)
- **Primary source verified:** S. A. Kutin, D. P. Moulton, and L. M. Smithline, *Computation at a Distance*, *Chicago Journal of Theoretical Computer Science* **2007**, Art. 1, pp. 1–17 (`doi:10.4086/cjtcs.2007.001`, `arXiv:quant-ph/0701194`), `distance-d.tex` (`L60–120`, `L540–745`, `L1215–1260`).

---

## 1. Executive Summary

[PROOF.md](PROOF.md) resolves the 2007 open question of Kutin, Moulton, and Smithline (*"For $n \ge 3$, the optimal depth for reversal is either $2n + 1$ or $2n + 2$. Which is correct?"*) completely and affirmatively: for every $n \ge 3$, the optimal ancilla-free linear nearest-neighbor (LNN) CNOT depth of the $n$-wire reversal matrix $P_n \in \mathrm{GL}_n(\mathbb{F}_2)$ is **$2n + 2$**, and for every $n \ge 1$, its optimal LNN CNOT size is **$n^2 - 1$**.

Every step — Bruhat decomposition uniqueness (`Proposition 1`), $\mathrm{BN}$-pair length bounds and $P_n$-conjugation (`Proposition 2`), the bipartite support graph component-split penalty (`Lemma 1`), the universal size lower bound (`Part 1`, §4), and the Cut-Pairing Reduction with KMS Lemma 5.2 (`Part 2`, §5) — was audited line by line and confirmed mathematically sound without gap, circularity, or hidden assumption.

---

## 2. Detailed Line-by-Line Mathematical Audit

1. **Primary-source fidelity & conventions ([PROOF.md](PROOF.md) §1 vs `distance-d.tex`):**
   - Verbatim open question (`distance-d.tex:L1233–1234`, §8 p. 16) and §5.2 conjecture (`L648–650`) match [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) identically.
   - Gate set (adjacent CNOTs $\langle i \rangle \oplus= \langle i \pm 1 \rangle$, no ancillas, no single-qubit/SWAP primitives), parallelism (vertex-disjoint adjacent gates per time-slice), and reversal matrix $P_n$ match `distance-d.tex:L60–120`.
   - Row-vector vs KMS column-vector bijection (`§1.1`, `L14–21`): verified exact via transposition ($M_{\mathrm{row}}^T = M_{\mathrm{KMS}}$, $U_i^T = D_i$, $I_n^T = I_n$, $P_n^T = P_n$), preserving size, depth, and $G(M)$.
   - KMS Figure 8 explicit schedule (`§5`, `L143`): verified 1-to-1 against `distance-d.tex:L562–579`, yielding size $(n+1)(n-1) = n^2 - 1$ for all $n \ge 2$, depth $3$ at $n = 2$, and depth $2(n+1) = 2n + 2$ for all $n \ge 3$.
2. **Bruhat decomposition & $\mathrm{BN}$-pair step bounds ([PROOF.md](PROOF.md) §2, `Propositions 1–2`):**
   - `Proposition 1` (`L37–43`): Bottom-to-top leftmost-pivot Gaussian elimination over $\mathbb{F}_2$ produces $E X = Y = W_w U'$ with $E, U' \in B_U$ (unitriangular over $\mathbb{F}_2$). Uniqueness via bottom-left submatrix ranks $\mathrm{rank}(X_{[r..n-1],[0..c]}) = \#\{r' \ge r : w(r') \le c\}$ is invariant under left- and right-multiplication by $B_U$ and recovers $w(r)$ uniquely via first differences in $r$.
   - `Proposition 2` (`L48–62`): All $\mathbb{F}_2$ identities verified directly: $D_i = U_i S_i U_i$, $S_i U_i = U_i D_i$, $b = b' U_i^\alpha$ with $b'_{i,i+1} = 0$, $S_i b' S_i \in B_U$, $W_w^{-1} U_i W_w = I_n + E_{w(i), w(i+1)}$, $W_w^{-1} D_i W_w = I_n + E_{w(i+1), w(i)}$, and all three cases ($\alpha = 0$; $\alpha = 1, w(i) < w(i+1)$; $\alpha = 1, w(i) > w(i+1)$) give $D_i M \in B_U W_{w \circ s_i} B_U \cup B_U W_w B_U$, hence $\Delta \ell_U \in \{-1, 0, +1\}$. Conjugation identity $P_n U_i P_n = D_{n-2-i}$ verified entrywise, yielding (2) for $\ell_L(X) = \ell_U(P_n X P_n)$.
3. **Key Lemma — Component-split penalty ([PROOF.md](PROOF.md) §3, `Lemma 1`):**
   - **Part (1) (`L78–86`):** Invertibility ensures every component of $G(M)$ and $G(M')$ contains at least one row and one column. Components avoiding rows $\{i, i+1\}$ coincide identically in $G(M)$ and $G(M')$ (using $M = D_i M'$), so $c(M), c(M') \in \{k+1, k+2\}$ and $\Delta c \in \{-1, 0, +1\}$. Disjoint supports $C_A \cap C_B = \emptyset$ prevent cancellation in $r_{i+1} = r_i + r'_{i+1}$, giving the exact iff characterization $c(D_i M) = c(M) + 1 \iff$ rows $i, i+1$ lie in distinct components of $G(D_i M)$.
   - **Part (2) (`L88–114`):** Checked every subcase and boundary ($n = 2$, $i = 0$, $i = n - 2$):
     - *Phase 1 ($r = n - 1, \dots, i + 2$; empty at $i = n - 2$):* Descending induction maintains both invariants across all three subcases ($K_r = A$, $K_r = B$, $K_r \notin \{A, B\}$).
     - *Phase 2 (steps $r = i + 1$ and $r = i$):* Since $C_A \cap C_B = \emptyset$, $c_A \ne c_B$, $Q_{i, c_A} = Q_{i+1, c_B} = 0$, and $Q_{i+1, c_A} = Q_{i, c_B} = 1$. Both Case 2a ($c_A < c_B \implies w' = w$, $\ell_U(M') = \ell_U(M)$) and Case 2b ($c_B < c_A \implies w' = w \circ s_i$ removing inversion $(c_A, c_B)$, $\ell_U(M') = \ell_U(M) - 1$) yield identical rows $Q'_r = Q_r + Q_{r, c_A} Q_{i+1} + Q_{r, c_B} Q_i \pmod 2$ for all $r < i$ entering Phase 3 (empty at $i = 0$). Thus $\Delta c + \Delta \ell_U \le 1$ under $D_i$.
   - **Part (3) (`L117`):** Immediate by applying (1) and (2) to $P_n M P_n$ with $D_{n-2-i}$.
4. **Part 1 — $\mathrm{size}(P_n) \ge n^2 - 1$ ([PROOF.md](PROOF.md) §4, `L121–139`):**
   - Trivial at $n = 1$; for $n \ge 2$, commuting vertex-disjoint gates within each slice serializes $R$ without changing size or computed matrix.
   - Telescoping $c(I_n) = c(P_n) = n$ gives $m_+ = m_-$. Every cut $k \in \{0, \dots, n - 2\}$ must fire (since $(P_n)_{0, n-1} = 1$), yielding $n - 1$ distinct first-firing indices $t_k$. Just before $t_k$, $M_{t_k - 1}$ is block-diagonal across cut $k$, so rows $k, k+1$ lie in distinct components of $G(M_{t_k - 1})$; applying `Lemma 1` in reverse via $M_{t_k - 1} = g_{t_k} M_{t_k}$ gives $c(M_{t_k}) = c(M_{t_k - 1}) - 1$, hence $m_+ = m_- \ge n - 1$.
   - Summing $\Delta \Phi = \Delta \ell_U + \Delta \ell_L \le 1 - \mathbf{1}[\Delta c = +1]$ over $t = 1, \dots, L$ gives $n^2 - n \le L - m_+ \implies L \ge n^2 - 1$ (and $a + b \ge m_+ \ge n - 1$).
5. **Part 2 — $\mathrm{depth}(P_n) = 2n + 2$ for $n \ge 3$ ([PROOF.md](PROOF.md) §5, `L141–179`):**
   - Empty-slice padding reduces depth $\le 2n + 1$ to $T = 2n + 1$.
   - Wire contention (`§5.1`): $g_i + g_{i+1} \le T = 2n + 1$ ($0 \le i \le n - 3$).
   - KMS Lemma 5.2 (`§5.2`): Self-contained row-vector proof verified exact (all four block-rank changes equal $q = \min(k+1, n-1-k)$, and the first gate on cut $k$ leaves either $W$ or $Z$ at full rank, forcing $g_k \ge 2q + 1$).
   - Cut-Pairing Contradiction (`§5.3`): All three cases exhaust $n \ge 3$ with disjoint full coverage of $\{0, \dots, n - 2\}$ and exact slack:
     - Case 1 ($n = 2r + 1$, $r \ge 1$): $\mathrm{size}(R) \le 4r^2 + 3r = (n^2 - 1) - r < n^2 - 1$ (e.g., $n = 3$: $7 < 8$; $n = 5$: $22 < 24$).
     - Case 2 ($n = 2r$, $r = 2m$, $m \ge 1$): $\mathrm{size}(R) \le 4r^2 - r - 1 = (n^2 - 1) - r < n^2 - 1$ (e.g., $n = 4$: $13 < 15$).
     - Case 3 ($n = 2r$, $r = 2m + 1$, $m \ge 1 \implies r \ge 3$): $\mathrm{size}(R) \le 4r^2 - r + 1 = (n^2 - 1) - (r - 2) < n^2 - 1$ (e.g., $n = 6$: $34 < 35$).
   - Excess-threshold remark (`§1.2`, `L29`) verified exact in all three cases.

---

## 3. Verifier Audit, Independent Spot-Check, and Novelty Spot-Check

1. **Verifier ([verify.py](verify.py)):** Executed verbatim under `.venv/bin/python -u -B -W error` (with `signal.alarm(30)`) across `PYTHONHASHSEED=1, 2, 3`: exit code `0` (`0.33s`, `NO_PYCACHE=OK`), byte-identical output:
   - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=8614`
   - `KMS_FIG8_ALL_OK n=2..12`
   - `BN_AND_CONJUGATION_OK n=2..8`
   - `EXHAUSTIVE_GL3 n_mats=168 edges=672 min_depth=8 min_size=8 splits_2a=30 splits_2b=30 ALL_OK`
   - `EXHAUSTIVE_GL4 n_mats=20160 edges=120960 min_depth=10 min_size=15 splits_2a=2196 splits_2b=2196 ALL_OK`
   - `RANDOM_PHASE12_OK n=5..9 splits_2a=271 splits_2b=329 arb_edges=1600 arb_splits=17`
   - `KMS_LEMMA52_AND_CUT_PAIRING_OK n=3..200`
   - `ALL_KUTIN_REVERSAL_CHECKS_PASSED`
   Manual code review confirms genuine pure-integer arithmetic (`+`, `-`, `*` only), zero tautologies, zero circularity, and zero silent skips.
2. **Independent adversarial spot-check:** Independently verified `Proposition 1` uniqueness (bottom-left submatrix ranks vs elimination for $n \in \{2, 3, 5, 7, 10\}$) and `Lemma 1` on $n = 10$ 4-component matrices at boundary cuts $i = 0$ and $i = 8$ for both $D_i$ and $U_i$ (`D0: 173`, `D8: 167`, `U0: 173`, `U8: 167` splits — `100%` pass).
3. **Novelty & hygiene spot-check:** OpenAlex citation graph for `10.4086/cjtcs.2007.001` (`W4243006797`, 61 citers, incl. 2026 papers `arXiv:2610.37045` on $6d - 4$ remote transpositions and `arXiv:2611.40889` on all-to-all depth-3 NP-completeness) and web checks confirm no prior general-$n$ proof of $\mathrm{size}(P_n) = n^2 - 1$ or $\mathrm{depth}(P_n) = 2n + 2$. [PROOF.md](PROOF.md) passes full markdown/KaTeX hygiene (`0` absolute file-URI links, `0` internal identifiers, balanced display-math `24` and inline-math `1426`, valid relative links to [TARGET.md](TARGET.md) and [verify.py](verify.py), explicit disclaimer).

---

## 4. Non-Blocking Editorial Polish Notes (Optional)

1. **`Lemma 1(3)` wording ([PROOF.md](PROOF.md) `L74`):** Consider adding the explicit clause *"and $c(U_i M) = c(M) + 1$ if and only if rows $i$ and $i + 1$ lie in distinct connected components of $G(U_i M)$"* to `Lemma 1(3)`'s statement (already proved by `L117` via $P_n$-conjugation and cited in §4 `L131`).
2. **Coauthor list on `arXiv:2612.39560` ([PROOF.md](PROOF.md) `L186`):** `arXiv:2612.39560` (*Shallow Cliffords and stabilizer states on the line*) has four authors: T. Goubault de Brugière, A. Javadi-Abhari, T. Cam, and **S. Martiel**.
3. **Sync [TARGET.md](TARGET.md) `Verification` section (`L45–55`):** `TARGET.md` still reflects an earlier screening verifier (`zero imports`, `OK: all exact pure-integer checks passed`, `n = 3..8`), whereas the promoted [verify.py](verify.py) imports `ast, signal, sys`, covers `n = 2..12` / $\mathrm{GL}_3(2)$ / $\mathrm{GL}_4(2)$ / `n = 3..200`, and prints `ALL_KUTIN_REVERSAL_CHECKS_PASSED` (matching [PROOF.md](PROOF.md) `L187`).
