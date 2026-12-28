# Audit Report: `luck-1804.04968-fo2k-sat` (Round 2 — Final)

- **Auditor:** `@audit-1` (independent blind audit; `notes/` unread)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/luck-1804.04968-fo2k-sat/verify.py
  ```
  (exited `0`, `< 1s`; raw stdout:
  - `AST_SELF_AUDIT=PASS nodes=6415`
  - `TOWER_INEQUALITIES=PASS checks=44`
  - `THEOREM1_RANDOM=PASS models=48,max_B=4`
  - `KING_SUBTLETY_AND_FO2K=PASS k2_king_not_km1:kings=4,C=8,D=12,B=20 ; k1_nonkings:kings=1,C=7,D=27,B=34 ; fo2_checks=20`
  - `PASS`)

---

## 1. Statement Fidelity Against Primary Sources

Checked directly against:
1. `tools/.arxiv_cache/eprint/1804.04968v1/main.tex` (Martin Lück, *"On the Complexity of Team Logic and its Two-Variable Fragment"*, *MFCS 2018* / *LIPIcs* **117**:27:1–27:22, `doi:10.4230/LIPIcs.MFCS.2018.27`):
   - **Verbatim open question (`main.tex` `L1456–1463`):** Exact match in `TARGET.md` and `PROOF.md`.
   - **Definitions & cited propositions (`L235–296`, `L564–695`, `L1152–1182`, `L1419–1430`):** Exact match for relational vocabulary $\tau$ (no function symbols; equality allowed), quantifier rank $\mathrm{qr}$, lax $\mathrm{FO}^2_k(\sim)$ semantics, `prop:free-vars` (Locality), `prop:def-of-supplement` ($S = T^v_f \iff S \upharpoonright (X \setminus \{v\}) = T \upharpoonright (X \setminus \{v\})$), complexity classes `\KAXX{k+1}` = $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1}, \mathrm{poly})$ (abbreviated $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ in `PROOF.md`), logspace many-one reductions $\leq^{\mathrm{log}}_{\mathrm{m}}$, and `thm:main-sat` ($\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1}, \mathrm{poly})$-hardness of $\mathrm{SAT}$ and $\mathrm{VAL}$ when $\tau$ contains at least one binary predicate, infinitely many unary predicates, and no functions).
2. `tools/.arxiv_cache/eprint/1709.05253v5/main.tex` (`L2726–2728`): Confirmed verbatim restatement of the open problem.

---

## 2. Core Proof & Computational Verification (Round 1 + Round 2)

All core mathematical claims were independently audited line-by-line and verified:

1. **Variable-map closure $\Lambda(\varphi)$ & 0-ary/unbounded-arity predicates (§1, §2, §4 Step 2):** $|\Lambda(\varphi)| \le 4n + 1$ holds for arbitrary predicate arities (including 0-ary predicates, forced constant across all $(u, v)$ by `swap` + `diag` consistency).
2. **Lemma 1 ($|\mathbb{T}_j^1| \le \exp_{j+1}((2j + 1) M)$ for $M = 4n + 1 \ge 5$):** Verified helper $2^A \cdot \exp_r(B) \le \exp_r(A + B)$ ($r \ge 1, A \ge 0, B \ge 1$) and full induction on $j \ge 0$.
3. **Lemma 2 (Team invariance of $\mathrm{FO}^2_k(\sim)$ under $\equiv_j^\Lambda$):** Checked classical $j$-equivalence, lax disjunction overlap, $\exists y$ witness function $g(u, v) \neq \emptyset$, $\forall y$ ($g(u, v) = B$ automatically), symmetric $\exists x / \forall x$ via `swap`, and empty team $T_1 = T_2 = \emptyset$.
4. **Theorem 1 (GKV King–Court–Pawn construction on $k$-types):**
   - Base cases $T = \emptyset$ and $k = 0$ ($|B| \le 2 m_0 \le 2^{4n+2}$) verified.
   - For $k \ge 1$: verified disjointness of edge-assignment domains (E0)–(E4) ($K \subseteq C_0$ separates (E2) from (E3), and $1 \not\equiv -1 \pmod 3$ makes (E4) collision-free on $D_i \to D_{(i+1) \bmod 3}$); verified (E5) always has an endpoint in $D$ (hence in $N$ with 2 distinct representatives in $A$), giving off-diagonal invariant $(\star)$ in $R_k^2$ for all $u \neq v$.
   - Verified genuine $\tau$-structure realization $\mathcal{B}$ with $\mathrm{tp}_0^{\mathcal{B}}(u, v) = \tau_0(u, v)$.
   - Verified induction $\mathrm{tp}_j^{\mathcal{B}}(u) = \mathrm{drop}_{k-j}(t(u))$ for all $0 \le j \le k$ and $u \in B$: both Forth (from $(\star)$) and Back across all three cases $u \in C_0$, $u \in C \setminus C_0$ (with subcases $y \in K$ via (E1) and $y \notin K$ via (E3)), and $u \in D_i$ (with subcases $y \in K$ via (E2) using fixed $a_{t(u)}$ and $y \notin K$ via (E4)), properly handling $k$-kings that share a $(k-1)$-type with non-kings.
   - Verified $(\mathcal{B}, T') \equiv_k^\Lambda (\mathcal{A}, T)$ and domain size bound $|B| \le (m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1 \le \exp_{k+1}((2k+2)M)$.
5. **Section 4 Alternating Algorithm & Upper Bound:** Verified table-realization checks, alternating lax $\mathrm{FO}^2_k(\sim)$ model checking (including $\pi_u(S') = \pi_u(S)$ for $\exists v$ via `prop:def-of-supplement`), $O(n)$ alternations, $\exp_{k+1}(p_k(n))$ runtime, complement closure for $\mathrm{VAL}$, and Locality handling of $\mathrm{Fr}(\varphi) \subsetneq \{x, y\}$.
6. **Independent checks (`@audit-1`):** Executed `verify.py` verbatim in both R1 and R2 (exit `0`, `PASS`), plus an independent test of team existential (`TEx`) and universal (`TAll`) quantifiers on a $k = 1$ king + non-king + pawn structure (`TEX_TEAM_QUANTIFIER_EQUIV=PASS`), confirming `verify.py`'s `used_pi_t2` optimization is exact since both (E3) and (E4) only fire on $(t_1, t_2) \in N \times N$.

---

## 3. Round 2 Verification of Round 1 Gaps (ALL RESOLVED)

1. **Main Theorem item 2 (`PROOF.md` `L13`) — FIXED:** Now cleanly separates $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ membership (for every relational vocabulary $\tau$) from $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-completeness under logspace reductions (whenever $\tau$ contains at least one binary predicate and infinitely many unary predicates, matching Lück `1804.04968v1` `thm:main-sat`, `L1419`). Consistent across `TARGET.md`, `PROOF.md` Main Theorem, §4, and §5.
2. **Scratchpad comment in §4 (`PROOF.md` `L187`) & `\rest` macro (`L183`) — FIXED:** `L187` is now clean mathematical prose citing Lück's exact `thm:main-sat` hypothesis, and `L183` uses standard `\{(1,1)\} \upharpoonright \emptyset = \{\emptyset\}`.

---

## 4. Final Verdict

**PASS** — `written proof, internally audited`. Every claim in `TARGET.md` and `PROOF.md` matches the primary sources (`arXiv:1804.04968v1` / `1709.05253v5`), is mathematically sound, and passes `verify.py` (exit `0`). Ready for Gate 3 novelty check by `@watch-3`.
