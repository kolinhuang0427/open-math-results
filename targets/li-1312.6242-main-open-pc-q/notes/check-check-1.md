# Independent Check Report — `check-1`

- **Target:** `targets/li-1312.6242-main-open-pc-q/`
- **Primary Source:** Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"*, `arXiv:1312.6242v4` (`tools/.arxiv_cache/eprint/1312.6242.src` unpacked as `MatrixProofs.tex`, §3 L740–750, §3.1 L774–781, §3.2 L825–890, App. E `def:double-bracket` L1944–1956, `def:arithmetic_proofs` L1967–1997, `main-open` L2009–2011, Assumptions L2028–2040; journal *IJAC* **28**(2):217–256, 2018, `doi:10.1142/S021819671850011X`).
- **Checker:** `check-1` (independent of author `attack-2` and Gate 2 watcher `watch-1`).
- **VERDICT:** **PASS** (verbatim primary-source match, strict `CHARTER.md` L15 full disproof at $d = 2$ over every infinite field $\mathbb{F}$ and every finite basis $\mathcal{B}$, completely airtight algebra and $\mathbb{P}_c(\mathbb{F})$ upper bound, clean-room exact check PASS, author `verify.py` exit `0` `PASS` zero-float/zero-`/` incl. strict syntax verification of all `393,599` lines at $n = 2048$; 2 tiny non-blocking nits noted).

## 1. Primary-Source Statement Match & `CHARTER.md` L15

Verified verbatim against `MatrixProofs.tex`:
- **Conjecture II (`main-open`, L846–850 & L2009–2011):** matches `TARGET.md` L25–29 and `COUNTEREXAMPLE.md` L11–12 verbatim (quantifies over any positive natural number $d$ and any finite basis $\mathcal{B}$ of $T(\mathrm{Mat}_d(\mathbb{F}))$).
- **Definitions:** `\PC(\F)` = Hrubeš–Tzameret $\mathbb{P}_c(\mathbb{F})$ (`def:arithmetic_proofs`, L1967–1997), `def:double-bracket` (L1944–1956; Example L834), $Q_{\mathcal{B}}(f)$ (L623, two-sided ideal L1089), Conjecture I (L777–781), Assumption 1 (L879, L2032), and Informal Conjecture II (L747–750) all match verbatim.
- **`CHARTER.md` L15:** **PASS.** Completely disproves Conjecture II (`main-open`) and Assumption 1 at $d = 2$ over every infinite field $\mathbb{F}$ (arbitrary characteristic, including char $0$) and every finite basis $\mathcal{B}$ of $T(\mathrm{Mat}_2(\mathbb{F}))$, under both line count ($O(n)$ vs $\Omega_{\mathcal{B}}(n^2)$) and unshared total circuit size ($O(n \log n)$ vs $\Omega_{\mathcal{B}}(n^2)$), and simultaneously proves Conjecture I at $d = 2, r = 1$. (Properly discloses that the separate finite-field $GF(2)$ propositional variant in Appendix E.2 L2110–2114 is not settled by $\varphi$ alone.)

## 2. Independent Proof Audit (`COUNTEREXAMPLE.md`)

- **Proposition 1 & circuit $F_n$ (§2):** Direct $2 \times 2$ check confirms $UV + VU = (2u_{11}v_{11} + u_{12}v_{21} + u_{21}v_{12}) I_2$ for all trace-zero $U, V$ over every commutative ring (incl. char $2$), so $P_n = [U_n V_n + V_n U_n, Z] \in T(\mathrm{Mat}_2(\mathbb{F}))$. Circuit $F_n$ has exact vertex count $(4n+2) + 8n + (2n-2) + 7 = 14n + 7$. Both Convention A (L834) and Convention B (L1952) are covered.
- **Lemmas 1–2 (§3):** Multihomogeneous decomposition over infinite $\mathbb{F}$ kills degree $\le 3$ via matrix-unit witnesses (arbitrary char); adjacent-transposition witnesses prove multilinear degree-4 uniqueness of $S_4$ over every field.
- **Lemma 3 (§3):** Explicit 8-term $\{-1, +1\}$ functional $\varphi$ annihilates all $30$ generators of $T_5(S_4)$ over $\mathbb{Z}$ and evaluates to $+1$ on $H_5$ (uniquely hitting `23014`).
- **Theorem 4 (§3):** $M(P_n) = I_{n^2}$ has rank $n^2$. For any single ideal term $S = \sum_a p_a B(G) q_a$ with $r \le R(\mathcal{B})$ vars: constant shift $B_{\vec{c}}$ decomposes into degree $\ge 4$ identities; $S^{(\ge 6)}$ vanishes in degree $5$; $S^{(4)}$ lands in $T_5(S_4)$ (inclusion-exclusion + Lemma 2 + substitution $w \leftarrow x_p x_q$ across all ordered pairs $p \neq q$) and is killed by Lemma 3(1); $(S^{(5)})^{(5)} = C B_{\vec{c}}^{(5)}(L_1, \dots, L_r)$ yields $\operatorname{rank}(M(S^{(5)})) \le r^2$ via grouping by $(t_{p_0(w)}, t_{p_2(w)}) \in [r]^2$ (and $\le 8$ for Drensky's basis $\mathcal{B}_{\mathrm{Dre}} = \{S_4, W\}$ over char $0$ since $y_3$ appears once per monomial). Rank subadditivity yields $Q_{\mathcal{B}}(P_n) \ge n^2 / R(\mathcal{B})^2$ ($\ge \lceil n^2/8 \rceil$ for $\mathcal{B}_{\mathrm{Dre}}$).
- **$\mathbb{P}_c(\mathbb{F})$ upper bound (§4):** Every derived schema uses only the exact axioms and 4 inference rules of `def:arithmetic_proofs` (0 Circuit axioms). Phases 1–3 prove all 4 entries of $\llbracket F_n = 0 \rrbracket_2$ in exact $192n + 383$ lines (Conv B; $160n + 351$ Conv A, $n \ge 2$) and $O(n \log n)$ unshared total DAG vertex/edge size (balanced tree sum $\sum s(S) = \sum \operatorname{depth}(K_i) \le n \lceil \log_2 n \rceil$).

## 3. Clean-Room Exact Verification (Before Reading `verify.py`)

Wrote and ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_li1312.py` (zero floats, zero `/`):
- **CHECK 1:** Lemma 1 & Lemma 2 matrix-unit witnesses across all $S_3$ and $S_4$ permutations: **PASS**.
- **CHECK 2:** $\varphi(g) = 0$ over $\mathbb{Z}$ on all $30/30$ generators of $T_5(S_4)$ and $\varphi(H_5) = +1$: **PASS**.
- **CHECK 3:** $P_n = 0$ on $100$ random $\mathrm{Mat}_2(\mathbb{Z})$ tuples and $M(P_n) = I_{n^2}$ for $n = 1, 2, 3$: **PASS**.
- **CHECK 4:** $M(p S_4(G) q) = 0$ for random nonlinear $G_t$ (constants + linear + quadratic terms) and exact $\mathbb{Q}$-rank $\operatorname{rank}(M(W(L))) \le 8$ on random linear forms at $n = 3$: **PASS**.
- Exit `0`, `CLEAN-ROOM LI-1312 CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

Read all 1,258 lines of `targets/li-1312.6242-main-open-pc-q/verify.py` after clean-room PASS:
- External AST check confirmed **0 float constants** and **0 `/` division operators**.
- `verify_pc_proof_strict` independently checks all 11 axiom variants and 4 inference rules of `def:arithmetic_proofs` (0 Circuit axioms) with zero shortcuts.
- Executed `.venv/bin/python -B -W error -u targets/li-1312.6242-main-open-pc-q/verify.py`: exit `0`, output:
  - `Suite 1 PASS: Lemmas 1 & 2 matrix-unit witnesses verified over Z (hence every field); H_5 = 0 verified on 500 2x2 matrix 5-tuples.`
  - `Suite 2 PASS: 8-term Z-functional phi verified (30/30 T_5(S_4) generators = 0, phi(H_5) = +1, M(P_n)=I_{n^2} for n=1..4, concrete rank(M(W(L)))=5<=8, nonlinear p*S_4(G)*q killed).`
  - `Suite 3 PASS: Strict syntactic P_c(F) verifier PASSED (0 Circuit axioms!) across n=[1, 2, 3, 4, 8, 16, 32, 64], char in {0,2}, conventions A & B. Exact char-0 line formulas: Conv B = 192n+383 (n=64: 12671 lines, 4171927 unshared nodes), Conv A = 160n+351 for n>=2 (n=64: 10591 lines, 2932217 unshared nodes); all unshared sizes <= 2000*n*ceil(log2 n) + 58000*n.`
  - `Suite 4 PASS: Exact NC polynomial identity F_n == P_n verified (n=1,2: 16, 64 terms). Concrete crossover verified at n=2048: |F_2048|=28679, strict-verified Conv-B lines=393599 < 524288 <= Q_{B_Dre}(P_2048); unshared total size < Q_{B_Dre}(P_n) for all n >= 2^20.`
  - `ALL 4 SUITES PASSED` / `PASS`

## 5. Minor Non-Blocking Nits Noted

1. `verify.py` L1237 & `COUNTEREXAMPLE.md` L257 state unshared total size $< Q_{\mathcal{B}_{\mathrm{Dre}}}(P_n)$ for all $n \ge 2^{20}$ using the empirical bound $2000 n \lceil \log_2 n \rceil + 58000 n$ observed for $n \le 64$, whereas the looser worst-case analytical bound in `COUNTEREXAMPLE.md` §4.2 ($4256 n \lceil \log_2 n \rceil + 198000 n$, approx.) crosses $n^2/8$ by $n = 2^{22}$ (`verify.py`'s empirical bound holds through $n = 64$, and the asymptotic $O(n \log n) < n^2/8$ and exact line-count crossover $393{,}599 < 524{,}288$ at $n = 2048$ are rigorous).
2. `COUNTEREXAMPLE.md` L253 mentions `verify.py` is "AST-checked", though the AST check is not executed inside `verify.py` itself (confirmed externally: 0 floats, 0 `/`).
