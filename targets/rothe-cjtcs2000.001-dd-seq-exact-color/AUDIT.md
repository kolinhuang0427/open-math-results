# Independent Audit Report (Round 1) — `rothe-cjtcs2000.001-dd-seq-exact-color`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects, `1` cosmetic page-citation nit `N1`)
- **Verification command (finite computational sanity checks on the clause gadget, `A_0^{good}` / `B_0^{bad}` gadgets, disjoint-union lemma, monotone-parity reduction, and Wagner's lemma; main result is the written complexity-theory proof in `PROOF.md`):**
  ```bash
  .venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-exact-color/verify.py
  ```
  (exit `0`; `AST_CLEAN_OK`, `CLAUSE_GADGET_OK patterns=4 assignments=18`, `GADGETS_OK bases=4 prefix_orders=8`, `DISJOINT_UNION_LEMMA_OK pairs=3`, `MONOTONE_PARITY_OK d=1..3 t=0..2d`, `WAGNER_LEMMA_OK m=0..3 preds=6`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `13be2aebdc16ff89df51bc4cd56387d983ce171cadae31463bd00e9437273d4b` |
| `PROOF.md` | `ed91877aaaa72d23e19d0abb0ae5d543310dca5bcd3fadb967c6fd5f7ef81252` |
| `verify.py` | `8b8c53834e19f436c67734af1d74b196b135aba28def9ced802bc9bca844d08e` |
| Publisher VoR `cj00-01.pdf` (*CJTCS* 2000, Art. 1, 18 PDF pp. incl. `i–ii`, `143,235` B) | `8a494ddcea23e27c0d29092980e7952874c107ed16c5dc39ef4b0a0b46ee11b2` |

---

## 2. Primary Source Fidelity (*CJTCS* 2000, Art. 1, `doi:10.4086/cjtcs.2000.001`)

Independently downloaded and visually inspected all 18 PDF pages of the VoR (`https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf`, `8a494ddc...`) and Crossref metadata (`doi:10.4086/cjtcs.2000.001`, issued `2000`, `update-to`/`updated-by: None`, `is-referenced-by-count: 1`):

- **Verbatim Open Question (§3, numbered p. 14 / PDF p. 16):** Verified word-for-word against the VoR PDF.
- **Definitions & Conventions (§2–§3, numbered pp. 3–5 / PDF pp. 5–7):**
  - Undirected simple graphs without reflexive edges; disconnected graphs / disjoint unions explicitly allowed (§2, numbered p. 3).
  - `SEQ` greedy coloring and `DD` decreasing-degree nondeterministic ordering with **existential** tie-breaking (*"restricted to those input graphs on which the sequential algorithm applied to some `DD` vertex ordering finds a solution"*, numbered pp. 4–5 / PDF pp. 6–7) match `PROOF.md` §1 verbatim.
  - Scope note (exact recognition $r = 1$ for `DD-SEQ` under existential tie-breaking; non-claim on $r > 1$, `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, and universal/deterministic tie-breaking) is honest and exact.

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

1. **Lemma 1 (Disjoint Unions):** $\chi(G_1 \sqcup G_2) = \max(\chi(G_1), \chi(G_2))$ and $\mathrm{dd}(G_1 \sqcup G_2) = \max(\mathrm{dd}(G_1), \mathrm{dd}(G_2))$, via restriction of any $\pi \in \mathrm{DD}(G_1 \sqcup G_2)$ ($\ge$) and degree-sorted merge of optimal $\pi_1, \pi_2$ ($\le$), noting color-invariance on disjoint components. Holds including empty graphs. **Sound.**
2. **Lemma 2 (Graph Join):** $\chi(G_1 \oplus G_2) = \chi(G_1) + \chi(G_2)$. **Sound.**
3. **Lemma 3 (Self-Contained Proof of Wagner's Characterization of $\mathrm{P}^{\mathrm{NP}}_{\parallel}$):**
   - Prepending fixed $q_0 = (z_0)$ guarantees $d = m + 1 \ge 1$ and $c = |S^*| \in \{1, \dots, d\}$ (cleanly covering $m = 0$ and all-UNSAT queries).
   - Both $P_{2k-1}(x, k)$ and $P_{2k}(x, k)$ are uniformly in $\mathrm{NP}$ and reduce via Cook–Levin + Tseitin in deterministic polynomial time to 3-CNF formulas $\varphi_1, \dots, \varphi_{2d}$.
   - Verified monotonicity ($P_{2k} \implies P_{2k-1}$ and $P_{2k+1} \implies P_{2k}$) and exact parity ($t = 2c - 1$ iff $x \in L$, $t = 2c$ iff $x \notin L$, checking boundary cases $m=0$, $c=1$, $c=d$). **Sound.**
4. **Lemma 4 (Chromatic-Gap 3-SAT Reduction):**
   - Verified empty-clause ($K_4$), no-clause ($K_3$), and padded-3-CNF cases (6 fresh clause vertices $a_1, b_1, w_1, a_2, b_2, w_2$ prevent multi-edges even under repeated literals).
   - Checked all 7 satisfying literal colorings ($\chi = 3$), soundness of 3-colorability ($\chi = 3 \implies \varphi \in \mathrm{SAT}$), and all 13 clause edges under the universal 4-coloring $(a_1, b_1, w_1, a_2, b_2, w_2) = (3, 4, 1, 3, 4, 1)$ ($\chi \le 4$ always). Always $|V(F)| \ge 3$ and $\max \deg \ge 2$. **Sound.**
5. **Upper Bound (§3.1):** $n = 0$ accepted immediately; for $n \ge 1$, $2n$ parallel $\mathrm{NP}$ queries $Q_k$ ($\chi(G) \le k$) and $R_k$ ($\mathrm{dd}(G) \le k$) for $1 \le k \le n$ determine exact $\chi(G)$ and $\mathrm{dd}(G)$ in $\mathrm{P}^{\mathrm{NP}}_{\parallel}$. **Sound.**
6. **Lower Bound (§3.2):**
   - Joins $B_0 = \bigoplus_{j=1}^d F_{2j-1}$, $A_0 = \bigoplus_{j=1}^d F_{2j}$ satisfy $\chi(A_0) - \chi(B_0) = 1$ (odd $t$) or $0$ (even $t$), with $\chi(B_0), \chi(A_0) \ge 3$ and $\max \deg \ge 2$.
   - **Gadget 1 ($A_0^{\mathrm{good}}$):** $A_1 = A_0 \oplus K_2$ equalized to degree $\Delta_A \ge 4 > 1$ via $O(|V(A_0)|^2)$ degree-$1$ leaves. Verified $\chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$, validity of $\pi_A = (p, q, V_1, \dots, V_{\chi(A_0)}, \text{leaves}) \in \mathrm{DD}(A_0^{\mathrm{good}})$, induction showing $V_j$ receives colors in $\{3, \dots, j+2\}$, and leaf colors $\in \{1, 2\}$, giving $\mathrm{dd}(A_0^{\mathrm{good}}) = \chi(A_0) + 2$. **Sound.**
   - **Gadget 2 ($B_0^{\mathrm{bad}}$):** $B_1 = B_0 \oplus (K_{3,3} - M)$ with $M = \max(D_B + 6, m_B + 2) \ge 8$ and $O(m_B^2)$ degree-$1$ leaves enforcing strict degree hierarchy $\deg(a_1)=\deg(b_1)=M+3 > \deg(a_2)=\deg(b_2)=M+2 > \deg(a_3)=\deg(b_3)=M+1 > \deg(v)=D_B+6 > 1$. Verified $\chi(B_0^{\mathrm{bad}}) = \chi(B_0) + 2$; verified that **every** $\pi \in \mathrm{DD}(B_0^{\mathrm{bad}})$ forces $a_1, b_1 \mapsto 1$, $a_2, b_2 \mapsto 2$, $a_3, b_3 \mapsto 3$, forbidding $\{1, 2, 3\}$ on all of $V(B_0)$ and hence forcing $\ge \chi(B_0) + 3$ colors; verified matching upper bound via $\pi_B$. **Sound.**
   - **Combination:** $H = B_0^{\mathrm{bad}} \sqcup A_0^{\mathrm{good}}$ has polynomial size $O(|V(B_0)|^2 + |V(A_0)|^2)$, $\chi(H) = \chi(A_0) + 2$, and $\mathrm{dd}(H) = \max(\chi(B_0)+3, \chi(A_0)+2)$, so $\mathrm{dd}(H) = \chi(H) \iff \chi(A_0) = \chi(B_0) + 1 \iff t$ odd $\iff x \in L$. **Sound.**

---

## 4. Verification Script Audit (`verify.py`)

Audited all 505 lines of `verify.py` and executed `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-exact-color/verify.py` (exit `0`, `ALL_CHECKS_PASSED`). Exact integer/set arithmetic (AST-audited, zero floats/divisions), literal `SEQ` and exhaustive `all_dd_orderings` implementation, exact clause-gadget truth-table verification over all 4 literal-repetition patterns (18 assignments), exhaustive $8 \times |V(B_0)|!$ prefix/permutation check of `B_0^{bad}` on `K3, C5, W4, K4`, exact disjoint-union lemma check, monotone-parity check for $d=1..3, t=0..2d$, and exhaustive Wagner lemma check for $m=0..3$ across 6 predicates. No vacuous checks or bugs found.

---

## 5. Non-Blocking Cosmetic Nit

- **N1 (Page-number reference to `DD-SEQ-3-Colorability`):** `TARGET.md:17` cites `cj00-01.pdf pp. 5–6` and `PROOF.md:7, 23` cite `§3, pp. 5–6` / `§3, p. 6`. In `cj00-01.pdf`, `DD` and nondeterministic tie-breaking are defined on **numbered p. 4 (PDF p. 6)** and Proposition 1 (`DD-SEQ-3-Colorability`) appears on **numbered p. 5 (PDF p. 7)** (numbered p. 6 / PDF p. 8 is Figure 1 and Lemma 2).
