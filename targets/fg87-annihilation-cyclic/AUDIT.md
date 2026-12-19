# Audit Report: `fg87-annihilation-cyclic`

## Verdict: **VERIFIED (PASS)**

The proof in [`PROOF.md`](PROOF.md) is **mathematically complete, self-contained, and correct**. It settles all four open problems posed in Demaine & Hearn (*Games of No Chance 3*, 2009, `arXiv:cs/0106019v2`, pp. 9–10, `sanitized.tex` L726–744) — originally arising from Fraenkel & Yesha (1979) and Fraenkel & Goldschmidt (1987) — on simple, loopless, arc-disjoint ($E_1 \cap E_2 = \emptyset$) directed graphs with structurally zero reachable same-type collisions (so both collision conventions `ST=COLLIDE` and `ST=BLK` define identical game graphs):

1. **Theorem 1:** 2-type impartial cyclic `Annihilation` is $\mathsf{EXPTIME}$-complete (all five outcome formulations: $\mathsf{N}$, $\mathsf{P}$, $\mathsf{D}$, $\mathsf{N} \cup \mathsf{D}$, and $3$-way classification).
2. **Theorem 2:** 2-type impartial cyclic `Hit` is $\mathsf{EXPTIME}$-complete (all five formulations).
3. **Theorem 3:** 2-type impartial cyclic `Remove` is $\mathsf{EXPTIME}$-complete (all five formulations).
4. **Theorem 4:** 2-type impartial acyclic (DAG) `Remove` is $\mathsf{PSPACE}$-complete (with $E_1 \cup E_2$ strictly acyclic).

No mathematical gaps, missing transitions, parity errors, or unverified dependencies were found. Only two tiny, non-blocking editorial/test-coverage notes are listed in Section 5.

---

## 1. Primary Source & Problem-Statement Verification

Verified directly against the arXiv TeX sources of `arXiv:cs/0106019v2` (`sanitized.tex` L726–744) and `arXiv:0802.3513v1` (`report.tex` L96–138):

- **Verbatim match:** `sanitized.tex` L726–744 defines 2-type impartial `Annihilation`, `Remove`, and `Hit` identically to `PROOF.md` §1 and explicitly leaves open cyclic `Annihilation`, cyclic `Hit`, and both acyclic and cyclic `Remove` (beyond NP-hardness from Fraenkel–Yesha 1979).
- **Same-type collision conventions:** `sanitized.tex` L729 (`ST=COLLIDE`) and `report.tex` L99–100 (`ST=BLK`) match `PROOF.md` §1 exactly, and every construction structurally maintains $|R \cap C_i| \le 1$, $R \subseteq \bigcup_i C_i$, and $|B| \le 1$, so no same-type collision is ever attempted in any reachable state.
- **Dependencies:** Relies solely on Chandra–Kozen–Stockmeyer (*J. ACM* **28**(1):114–133, 1981, `doi:10.1145/322234.322243`, Theorem 3.4: $\mathsf{APSPACE} = \mathsf{EXPTIME}$) and `TQBF` (Garey & Johnson 1979). Zero unrefereed preprint dependencies.

---

## 2. Line-by-Line Mathematical Audit

### Section 2 (Upper Bounds)
- **$\mathsf{EXPTIME}$ membership (cyclic `Annihilation`, `Hit`, `Remove`):** Each vertex holds at most one token, collisions strictly remove $\ge 1$ token, $|\mathcal{S}| \le (r+1)^n$ (and $\le (n+1)^n$ even for unbounded $r$), $\le n^2$ outgoing moves per configuration, and standard retrograde attractor BFS labels $\mathrm{Win} / \mathrm{Lose} / \mathrm{Draw}$ exactly in $O(n^2 (r+1)^n) \subseteq \mathsf{EXPTIME}$. **Airtight.**
- **$\mathsf{PSPACE}$ membership (DAG `Remove`):** Potential $\Lambda(R, B) = \sum_{u \in R \cup B} (n + 1 - \tau(u)) \in \{0, \dots, n^2\}$ strictly decreases by $\ge 1$ on every empty-move and every `Remove`-collision move, bounding play length by $n^2$ and recursive minimax space by $O(n^3) \subseteq \mathsf{PSPACE}$. **Airtight.**

### Section 3 (`WF-ABRM`, Lemma 1, Lemma 2)
- **Well-formedness & 3-way fixed-point semantics:** Guard conditions (i)–(iii) ensure every reachable configuration lies in $\mathrm{PV}(\mathcal{M})$, $W(\mathcal{M}) \cap L(\mathcal{M}) = \emptyset$ by induction on $t + s$, and $D(\mathcal{M}) = \mathrm{PV}(\mathcal{M}) \setminus (W \sqcup L)$ satisfies the stated closure properties.
- **Lemma 1 ($\mathsf{EXPTIME} \le_p \texttt{WF-ABRM}$):** Fixed single-tape polynomial-space ATM $M$ compiled into $m = \max(2, k \cdot p(n))$ registers via depth-$k$ `BRANCH` read trees, `EXISTS`/`FORALL` choice trees (handling $d = 0$ dead-ends and $d = 1$ direct jump to `BRANCH` write-chain head cleanly), and $k$-step `BRANCH`+`FLIP01`/`FLIP10` write chains. All three well-formedness guards hold, $|Q| = O(p(n))$, and rank induction gives exact equivalence. **Airtight.**
- **Lemma 2 (All 5 outcome formulations):** Verified `dualize`, `loop-on-reject` (`REJECT` $\mapsto$ `EXISTS(q, q)`), and `dual(loop-on-reject)` (`FORALL(q, q)`). Checked specifically that self-targeting `EXISTS(q, q)` and `FORALL(q, q)` preserve simplicity and looplessness in all three game constructions (control arcs pass through private auxiliaries $\mathrm{ex0}_q, \mathrm{ex1}_q, \mathrm{fa}_q$, and duplicate arcs `(fa_q, q)` are deduplicated cleanly). **Airtight.**

### Section 4 (Theorem 1 — Cyclic `Annihilation`)
- **Structural Invariant:** $E_1 \subseteq \bigsqcup_i (C_i \times C_i)$ while every $E_2$-arc has an endpoint outside $\bigcup_i C_i$, so $E_1 \cap E_2 = \emptyset$; simple, loopless, $|R \cap C_i| \le 1$, $|B| \le 1$, zero reachable same-type collisions. Every $E_1$-arc flips parity $X(R)$.
- **Lemma 3 (Endgame parity):** Induction on live-cell count $\mu(R)$ covers all red moves (including $a_j \to o_j / sp_j$ at $X = 0$ forcing another $a_k/b_k$ to exist for the opponent to kill to $sp_k$); Parts 2–3 follow in 1 ply. **Airtight.**
- **Lemma 4 (`WIN_BY_KILL`):** Checked all 6 exhaustive move classes from $\mathcal{I}_{\mathrm{ann}}(q_f, i)$ ($X = 1$, $a_i \in R$, $sp_j \in R$); induction on $\ell(R)$ closes cleanly. **Airtight.**
- **Proposition 5:** Verified all 7 instructions (`ACCEPT`, `REJECT`, `EXISTS`, `FORALL`, `BRANCH`, and all 4 plies of `FLIP01` / symmetric `FLIP10`) plus the explicit dual non-losing strategies for $D(\mathcal{M}) \implies \mathrm{Draw}$. **Airtight.**

### Section 5 (Theorem 2 — Cyclic `Hit`)
- **Odd-$m$ padding ($m \ge 3$):** Ensures canonical red Nim-sum $X(R(b)) = 1$ (and in Lemma 7, $m - 1$ even $\implies X(R) = 2$). Every $E_1$-arc changes $\gamma_{\mathrm{red}} \in \{0, 1, 2\}$.
- **Lemma 6 (Endgame Nim-sum):** Verified the key `Hit` collision invariance: when $B = \{v\} \subseteq C_j$ ($\gamma_{\mathrm{blue}} = 0$, out-degree $0$), a red move $(u, v) \in E_1$ colliding with blue removes blue ($\gamma_{\mathrm{blue}}$ stays $0$) and lands red on $v$, updating $X(R)$ and $\Psi(R, B)$ identically to moving onto an empty vertex. Strong induction on $\Psi(R, B)$ handles both $X \oplus \gamma_{\mathrm{blue}} \neq 0$ and the $4$-cycle subcases at $X \oplus \gamma_{\mathrm{blue}} = 0$ (dropping $g_3 \to g_0$, $g_2 \to g_1$, or $a_k/b_k \to sp_k$). **Airtight.**
- **Lemma 7 (`WIN_BY_KILL`):** Checked all 9 exhaustive move types from $\mathcal{I}_{\mathrm{hit}}(q_f, i)$ ($X = 2$). **Airtight.**
- **Proposition 8:** Verified all 7 instructions (including all 4 plies of `FLIP01` / `FLIP10`) and $D \implies \mathrm{Draw}$. **Airtight.**

### Section 6 (Theorem 3 — Cyclic `Remove` & Theorem 4 — DAG `Remove`)
- **Even-$m$ padding ($m \ge 2$):** Ensures canonical $X(R(b)) = 0$ (and in Lemma 10, $m - 1$ odd $\implies X(R) = 3$).
- **Lemma 9 (Endgame & Checkers):**
  - Part 1 ($B = \emptyset$ or $\{g_k\}$): completely disjoint sum, identical to Lemma 6.
  - Part 2 ($B = \{v\}, v \in \{z_j, o_j, sp_j\}$): arcs to all four $g_0..g_3 \implies \mathrm{Win}$.
  - Part 3 ($B = \{v\}, v \in \{a_j, b_j\}$): verified the critical red-suicide collision move! Only $(z_j, a_j)$ enters $a_j$ (and only $(o_j, b_j)$ enters $b_j$), so red suicide removes $\gamma_{\mathrm{red}} = 1$, changing $X: 3 \to 2$, immediately punished by $v \to g_2$. Every other red move changes $X: 3 \to X' \in \{0, 1, 2\}$, punished by $v \to g_{X'}$.
  - Part 4 ($B = \{\mathrm{chk}_{a_k}\}$ / $\{\mathrm{chk}_{b_k}\}$): $\mathrm{Lose} \iff X = 3 \text{ and } a_k \in R$ (since blue onto occupied $a_k$ removes blue leaving $B = \emptyset, X = 3 \in \mathrm{Win}$, while red moves cannot collide with $\mathrm{chk}_{a_k} \notin \bigcup C_i$ and flip $X \in \{0, 1, 2\}$, punished by $\mathrm{chk}_{a_k} \to g_{X'}$). **Airtight.**
- **Lemma 10 & Proposition 11:** Checked all 10 move types in Lemma 10 and all 7 instructions (incl. all 4 plies of `FLIP01`/`FLIP10`) in Proposition 11. **Airtight.**
- **Section 6.2 (Theorem 4 — DAG `Remove`):**
  - `TQBF` compiles to an acyclic `FLIP01`-only `WF-ABRM` (verified well-formedness of `q_br_i = BRANCH(i, q_flip_i, cur)`).
  - Deleting $b_j, \mathrm{chk}_{b_j}$ leaves 5-vertex DAG cells $C_j^{\mathrm{dag}}$ whose exact Sprague–Grundy values are $\gamma(sp2_j)=0$, $\gamma(z_j)=\gamma(o_j)=\gamma(sp_j)=1$, $\gamma(a_j)=2$.
  - Verified that every arc of $E_1 \cup E_2$ strictly advances along the global topological order $V_{\mathrm{ctrl}} \prec \{\mathrm{chk}_{a_j}\} \prec \{z_j\} \prec \{a_j\} \prec \{o_j, sp_j\} \prec \{sp2_j\} \prec g_3 \prec g_2 \prec g_1 \prec g_0$, and all moves in Lemmas 9–10 and Proposition 11 restrict verbatim. **Airtight.**

---

## 3. Independent Computational Verification

Before viewing `verify.py`, an independent pure-integer stdlib-only verifier (`audit_fg87_verify.py`, AST-verified `AST_BAD: []` with zero floats, zero complex numbers, zero `ast.Div`, executed under `python3 -B -W error -u`) was built from `PROOF.md` alone, checking simplicity, looplessness, $E_1 \cap E_2 = \emptyset$, zero reachable same-type collisions across the entire reachable configuration graph (proving `ST=COLLIDE == ST=BLK`), and exact retrograde outcome agreement:

1. **Lemma 1 end-to-end ATM compilation (`|Gamma| = 3, k = 2`):** Compiled a cyclic 3-symbol ATM exercising all three outcomes `{'W', 'L', 'D'}`, unused bit-code `11 -> G_REJ`, and $d = 0$ dead-ends (both $\exists$ and $\forall$) into `WF-ABRM` and verified exact match across `Annihilation`, `Hit`, and `Remove` (3/3 inputs × 3 games = 9/9).
2. **Theorem 1 (Cyclic `Annihilation`):** 40/40 random cyclic `WF-ABRM`s ($m = 2, 3$; `W=9, L=15, D=16`) + 18 Lemma 2 transforms (`dualize`, `loop-on-reject`, `dual(loop-on-reject)`) — 0 mismatches, 0 same-type collisions.
3. **Theorem 2 (Cyclic `Hit`, odd-$m$):** 25/25 random cyclic `WF-ABRM`s ($m = 2 \to 3, m = 3$; `W=14, L=7, D=4`) + 12 Lemma 2 transforms — 0 mismatches, 0 same-type collisions.
4. **Theorem 3 (Cyclic `Remove`, even-$m$):** 35/35 random cyclic `WF-ABRM`s ($m = 2, m = 3 \to 4$; `W=10, L=13, D=12`) + 12 Lemma 2 transforms — 0 mismatches, 0 same-type collisions.
5. **Theorem 4 (DAG `Remove` from `TQBF`):** 35/35 diverse `TQBF` instances ($n_v = 1, 2, 3$, including odd $n_v = 1 \to 2$ and $n_v = 3 \to 4$; `N=9, P=26`), verified against exact brute-force `TQBF` evaluation and strict Kahn topological acyclicity of $E_1 \cup E_2$ — 35/35 exact matches.

---

## 4. Audit of Author's `verify.py`

After the independent verifier passed, [`verify.py`](verify.py) was inspected, AST-audited (`VERIFY_AST_BAD: []` — pure integer stdlib, zero floats/complex/`ast.Div`), and executed under `python3 -B -W error -u`:

- Exited with code `0`, passing all 6 suites (`PASS`):
  - `[Suite 1]` Lemma 1 cyclic ATM $\to$ `WF-ABRM` $\to$ `Ann`/`Hit`/`Rem` (4 inputs, `['D', 'L']`).
  - `[Suite 2]` Lemma 2 all-5 outcome transforms (36 checks across `Ann`/`Hit`/`Rem`).
  - `[Suite 3]` Theorem 1 Cyclic `Annihilation` (65 random `W=24, L=20, D=21` + 2/3-bit counters, `ST=ANN` & `ST=BLK`).
  - `[Suite 4]` Theorem 2 Cyclic `Hit` odd-$m$ (25 random `W=7, L=4, D=14` + 2-bit counters, `ST=HIT` & `ST=BLK`).
  - `[Suite 5]` Theorem 3 Cyclic `Remove` even-$m$ (50 random `W=18, L=8, D=24` + 2-bit counters + $m = 3 \to 4$, `ST=REM` & `ST=BLK`).
  - `[Suite 6]` Theorem 4 Acyclic/DAG `Remove` from `TQBF` (40/40 `W=27, L=13`, strict Kahn DAG, `ST=REM` & `ST=BLK`).

---

## 5. Minor Non-Blocking Notes

1. **Zero-variable `TQBF` padding wording (`PROOF.md` §6.2, L382):** States *"adding one dummy variable if $n_v$ is odd or $n_v = 0$"*; for $n_v = 0$, *two* dummy variables are needed to obtain even $m = 2$ (as already implemented in `verify.py` L829; standard closed `TQBF` has $n_v \ge 1$).
2. **`verify.py` Suite 1 & Suite 6 coverage:** `verify.py` Suite 1 covers a binary-alphabet ATM with outcomes `['D', 'L']` and Suite 6 tests $n_v = 2$ QBFs; our independent audit verifier additionally confirmed a $|\Gamma| = 3$ ($k = 2$) ATM covering all three outcomes `{'W', 'L', 'D'}` plus $d = 0$ dead-ends and unused bit-codes, as well as odd-$n_v$ QBFs ($n_v = 1 \to 2$ and $n_v = 3 \to 4$).
