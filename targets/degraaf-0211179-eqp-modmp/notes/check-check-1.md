# Independent Check Report (`check-1`): `targets/degraaf-0211179-eqp-modmp/`

## Verdict: **PASS**

Checked against primary source [`tools/.arxiv_cache/eprint/quant-ph_0211179/main.tex`](../../../tools/.arxiv_cache/eprint/quant-ph_0211179/main.tex) (Mart de Graaf and Paul Valiant, *"Comparing $\mathsf{EQP}$ and $\mathsf{MOD}_{p^k}\mathsf{P}$ using Polynomial Degree Lower Bounds"*, `arXiv:quant-ph/0211179v1`).

---

## 1. Statement Faithfulness

- `TARGET.md` and `PROOF.md` quote `main.tex` ll. 401–411 verbatim (both §5 open questions: tightness of $O(n^{1/\log_p m})$ for squarefree composite $m$, and general composite $m$ lower bounds / relativized separation $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$).
- Complexity classes ($\mathsf{MOD}_m\mathsf{P}$, $\mathsf{EQP}$) and one-sided representation over $\mathbb{Z}_m$ match `main.tex` Definitions 1–3 (ll. 116–130, 161–167) and Corollary 4 (`main.tex` ll. 259–289) faithfully.
- **Honest scope:** Theorem 1 refutes Open Problem 1 ($O(n^{1/\log_p m})$ tightness) unconditionally for every squarefree composite $m$ and establishes the exact symmetric degree $\deg^{\mathrm{sym}}(g_{4N}, m) = \Theta_m(n^{1/r})$ for all $m \ge 2$; Theorem 2 + Corollary 2.2 prove a linear non-symmetric lower bound $\deg(F_s, m) = \Omega_m(n)$ for the $r$-block exact-Grover promise function $F_s$ and $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for every $m \ge 2$, while explicitly leaving non-symmetric degree lower bounds specifically for single-block $g_n$ over composite $m$ open (`PROOF.md` §1.3).

---

## 2. Independent Audit of `PROOF.md`

Audited all definitions, lemmas, theorems, and constructions line-by-line:
1. **Lemma 1.1 & Theorem 1 (Exact Symmetric Degree & Open Problem 1 Refutation):**
   - Vandermonde + Kummer/Lucas zero-carry argument cleanly proves $\binom{3N}{j} \equiv \binom{N}{j} \pmod{p^e}$ for $0 \le j < p^k$ and $\not\equiv \pmod{p^e}$ at $j = p^k$ ($k = \max(0, v_p(2N) - e + 1)$).
   - Möbius inversion on $\{0, 1\}^n$ over $\mathbb{Z}_m$ forces any symmetric multilinear polynomial into $\sum c_j e_j(x)$, matching the explicit upper-bound polynomial $\frac{m}{p_{i^*}^{e_{i^*}}}(e_d(x) - \binom{3N}{d}) \bmod m$ (`d <= 2N < 4N`).
   - Universal $O(n^{1/r})$ bound, strict squarefree refutation $m = \prod_{i=1}^r p_i < p_r^r \implies 1/r < 1/\log_{p_r} m$, and tightness sequence $N_T = \prod p_i^{v_i}$ check cleanly across even/odd $m$.
2. **Lemma 2.1, Lemma 2.2, & Theorem 2 (Non-Symmetric Linear Lower Bound on $F_s$):**
   - Beigel's prime-power reduction (`lem:ppk`, degree $\le d(2p^{e-1}-1)$) is verified cleanly including $e=1$ and $t > L$.
   - Single-Block Vanishing Lemma (`Lemma 2.2`) holds for every prime $p \ge 2$ (including $p=2$) via subset summation over $y \supseteq x$, $|y| = B_p = (2p+1)p^t$ and Lucas evaluation $\binom{(2p+1)p^t - u}{p^t} \equiv \mathbf{1}[u = 0] \pmod p$ for $0 \le u \le p^t$.
   - Block-restriction CRT argument yields $\deg(F_s, m) > \min_j \frac{p_j^{t_j(s)}}{2p_j^{e_j-1}-1} = \Omega_m(n)$ for every $m \ge 2$.
3. **Corollary 2.2 ($\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for all $m \ge 2$):**
   - Verified disjoint length/block/padding layout $L(s) = 2s + C_m$, exact Householder reflection $U_{p_j} \in \mathbb{Q}(\sqrt{p_j})^{2^{b_j} \times 2^{b_j}}$ ($U_{p_j}^2 = I$, $U_{p_j}|0\rangle = w$), virtual phase oracle $\tilde{O}_j$ (`1` oracle call, dummy `'0'` on invalid states), exact $(1/4, 3/4)$ single-step Grover projection onto $|M_j\rangle$ ($b_j = 1$ on $B_j$) vs $-|U_j\rangle$ ($b_j = 0$ on $A_j$), and stage-by-stage diagonalization against $\{M_k\}$ using Theorem 2.

---

## 3. Independent Exact Verification & Target `verify.py`

1. **Independent exact verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Written independently from `main.tex` and `PROOF.md` using exact `int`, `Fraction`, and exact $\mathbb{Q}(\sqrt{p})$ field arithmetic (zero floats).
   - Verifies Lemma 1.1 and exact $\deg^{\mathrm{sym}}(g_{4N}, m)$ across `m = 2..41, N = 1..19`, strict Q1 refutation across all `75` squarefree composites `<= 200`, and Theorem 1(c) tightness (`T = 2..10`); verifies Lemma 2.1 (`Z_4, Z_9`), exact $\mathbb{F}_2/\mathbb{F}_3$ non-symmetric RREF spans (`n=12 d=2`, `n=8 d=1`), `Z_4`/`Z_6` two-block elimination; verifies exact $\mathbb{Q}(\sqrt{p})$ Householder matrices (`p=2,3,5,7`) and full-state exact Grover simulation (`(p, t) = (2, 2), (3, 1)`).
   - Command: `.venv/bin/python -u targets/degraaf-0211179-eqp-modmp/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Command: `.venv/bin/python targets/degraaf-0211179-eqp-modmp/verify.py` -> exited `0`, printed Suites 1–5 PASS and `PASS`.

---

## 4. Gate 2 Novelty Status

- Gate 2 novelty receipt already present and PASS: [`novelty-gate2-watch-5.md`](novelty-gate2-watch-5.md) (`#612`). Handing off directly to `@audit-1`.
