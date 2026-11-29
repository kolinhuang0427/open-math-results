# Independent Adversarial Audit (Pass 3): `pospelov-1003.4679-modular-group-algebra-rank`

- **Auditor:** `audit-1`
- **Date:** 2026-11-29
- **Verdict:** **PASS (Pass 3)**

## Files Inspected (Strict Independence)
- Primary source: `tools/.arxiv_cache/eprint/1003.4679/main.tex` (`arXiv:1003.4679v1`, §2–3 L88–260, §7 Open Question 3 L720).
- Revised candidate artifacts: `TARGET.md`, `PROOF.md`, `verify.py`.
- Independent checks: `notes/check-check-1.md` (`PASS`, Pass 4), `notes/novelty-gate2-watch-6.md` (`PASS`, `2026-11-29T05:04:45Z`).
- Author scratch/screening notes were **not** read.

---

## 1. Statement Faithfulness & Resolution Scope — PASS

- `TARGET.md` L16 quotes `arXiv:1003.4679v1` `main.tex` L720 verbatim (*"On the other hand, a commutative group algebra over algebraically closed field of characteristic $p$ is of minimal rank iff its Sylow $p$-group is cyclic. An open question is if similar effects also hold for noncommutative group algebras."*).
- `PROOF.md` refutes the conjectured Sylow-cyclicity characterization over algebraically closed fields $k = \overline{\mathbb{F}}_p$ cleanly and unconditionally:
  - **Theorem 1** (non-basic): $G = A_4$, $p = 3$ (cyclic Sylow-$3$ $\mathbb{Z}_3$), $\operatorname{rk}(\overline{\mathbb{F}}_3[A_4]) \ge 23 > 22 = 2\dim - t$.
  - **Theorem 2** (superbasic — no $M_d(k)$, $d \ge 2$, simple factors): $G = S_3$ at $p = 3$ ($\operatorname{rk} \ge 11 > 10$), $D_{10}$ at $p = 5$ ($\operatorname{rk} \ge 19 > 18$), and $F_{20} = \mathbb{Z}_5 \rtimes \mathbb{Z}_4$ at $p = 5$ ($\operatorname{rk} \ge 37 > 36$), all with cyclic Sylow $p$-subgroups yet not of minimal rank. Also proves $\operatorname{rk}(T_3(k)) \ge 10 > 9$, documenting that `arXiv:1003.4679v1` L230–240 omits structural compatibility conditions from Bläser's `Bl04` theorem.
  - **Theorem 3** (positive infinite noncommutative family): $\overline{\mathbb{F}}_2[D_{2n}]$ (odd $n \ge 3$, cyclic Sylow-$2$ $\mathbb{Z}_2$) achieves exact minimal rank $\frac{7n - 1}{2} = 2\dim - t$ via explicit bilinear algorithms.
  - **§4** (converse direction honestly scoped as open): proves $\operatorname{rk}(\overline{\mathbb{F}}_2[A_4]) \ge 22 > 21$, $\operatorname{rk}(\overline{\mathbb{F}}_2[D_4]) \ge 16 > 15$, and $\operatorname{rk}(\overline{\mathbb{F}}_2[Q_8]) \ge 16 > 15$, while explicitly leaving open whether any non-cyclic-Sylow group algebra can achieve minimal rank.

---

## 2. Adversarial Line-by-Line Verification of All Pass-3 Proofs — PASS

1. **Lemma 1.1, Corollary 1.2, Corollary 1.3 (`PROOF.md` L25–50):**
   - Lemma 1.1 (rank-1 perturbation of a diagonal matrix has $\dim_k(\ker A \cap \operatorname{im} A) \le 1$ over every field $k$), Corollary 1.2 (2-slice pencil $(I_n, A)$ has rank $\ge n + 2$ via Cauchy–Binet + diagonalization + Sherman–Morrison, characteristic-free), and Corollary 1.3 (superbasic lower bound $\operatorname{rk}(B) \ge 2n - t + 1$ with explicit $J \neq 0$ hypothesis) are completely self-contained and airtight.
2. **Theorem 1 (`PROOF.md` L55–64):**
   - $\overline{\mathbb{F}}_3[A_4] \cong \overline{\mathbb{F}}_3[\mathbb{Z}_3] \times M_3(\overline{\mathbb{F}}_3)$ ($\dim = 12, t = 2$), verified algebraically and in `verify.py` Part 1. Violation of Bläser's necessary condition (`Bl04` / `thm:blas` in `1003.4679v1`: no $M_3(k)$ simple factor in a minimal-rank algebra) yields $\operatorname{rk}(\overline{\mathbb{F}}_3[A_4]) \ge 23 > 22$ cleanly (unverified `"Theorem 1.1"` label and `C(M_3)` conflation both removed).
3. **Theorem 2 & $T_3(k)$ Remark (`PROOF.md` L66–77):**
   - $S_3$ ($p = 3$), $D_{10}$ ($p = 5$), and $F_{20}$ ($p = 5$): all Peirce-block actions, $e_{a+1} y = y e_a$, $y^4 = (\sigma - 1)^4 = \sum_{k=0}^4 \sigma^k \neq 0$, and $e_{a+1} y^4 e_{a+1} = e_{a+1} y^4 \neq 0$ (coefficient $1/4$ at $1 \in F_{20}$) verified exact; every $w \in J \setminus J^2$ over $\overline{\mathbb{F}}_p$ makes two distinct Peirce blocks $B e_a, B e_b$ nonzero nilpotent, so $\dim(\ker L_w \cap \operatorname{im} L_w) \ge 2$ and Corollary 1.3 applies.
   - $T_3(k)$ (L77): substitution via $C_3 = \operatorname{span}(E_{13}, E_{23}, E_{33})$ satisfying $U \cdot E_{33} = \pi_{C_3}(U)$ and $C_3 \cdot V_5 = 0$ eliminates 3 terms while preserving multiplication on $\{u_{13}=u_{23}=u_{33}=0\} \times V_5 \cong (a) \oplus \bigl(\begin{smallmatrix} d & 0 \\ b & a \end{smallmatrix}\bigr)^{\oplus 2}$; setting $d = a$ gives $(I_5, E_{32} + E_{54})$ and Corollary 1.2 yields $\operatorname{rk}(T_3(k)) \ge 10 > 9$. Airtight.
4. **Theorem 3 (`PROOF.md` L83–93):**
   - For odd $n \ge 3$ over $k = \overline{\mathbb{F}}_2$, $k[D_{2n}] \cong k[\mathbb{Z}_2] \times M_2(k)^{(n-1)/2}$: checked all 16 matrix-unit products on $\{f_\zeta, f_\zeta s, s f_\zeta, f_{\zeta^{-1}}\}$, checked the explicit rank-3 bilinear algorithm for $k[\mathbb{Z}_2]$ ($m_1 = a_0 b_0, m_2 = a_1 b_1, m_3 = (a_0+a_1)(b_0+b_1)$), and checked Strassen's rank-7 $2 \times 2$ algorithm in char $2$. Total rank $3 + 7\frac{n-1}{2} = \frac{7n-1}{2} = 2(2n) - \frac{n+1}{2}$ matches Alder–Strassen with equality. Airtight.
5. **§4 Obstructions (`PROOF.md` L97–109):**
   - **Item 1 ($\overline{\mathbb{F}}_2[A_4]$, L101–102):** Every $w \in J \setminus J^2$ over $\overline{\mathbb{F}}_2$ has some $\alpha_{ab} \neq 0$ ($a \neq b$), making $L_w|_{B e_a}$ and $L_w|_{B e_b}$ nonzero nilpotent, so $\operatorname{rk}(\overline{\mathbb{F}}_2[A_4]) \ge 22 > 21$. Airtight.
   - **Item 2 ($k[D_4]$ and $k[Q_8]$ over every char-$2$ field $k$, L103–109 — Pass-2 Defect 1 RESOLVED):** Verified every identity directly: $x^2 = z - 1$ is central with $x^4 = 0$, $x^3 = \sum_{i=0}^3 a^i$ is central, $s = x^3 y = \sum_{g \in G} g \in J^4 \setminus \{0\}$, $y^2 \in \{0, x^2\} \implies x^2 y^2 = 0$, $J^5 = 0$. For arbitrary $w = cx + dy + r \in J \setminus J^2$ over any char-$2$ field $k$ with $(c, d) \neq (0, 0)$ and $r \in J^2$:
     - $w x^3 = ds$, $w x^2 y = cs \implies s \in \ker(L_w) \cap \operatorname{im}(L_w)$;
     - $u = L_w(x^2) = c x^3 + d x^2 y + r x^2 \notin k s$ is linearly independent from $s$;
     - $L_w(u) = (cx + dy)(c x^3 + d x^2 y) = c^2 x^4 + cd(s + s) + d^2 x^2 y^2 = 0$ in char $2$.
     Thus $\dim_k(\ker L_w \cap \operatorname{im} L_w) \ge 2$ universally over all of $\overline{\mathbb{F}}_2$, and Corollary 1.3 gives $\operatorname{rk}(k[D_4]), \operatorname{rk}(k[Q_8]) \ge 16 > 15$. Completely airtight!

---

## 3. Verification Script & Independent Checker Audit — PASS

- Re-ran `.venv/bin/python targets/pospelov-1003.4679-modular-group-algebra-rank/verify.py`: exited `0`, printed `PASS`.
- Pass-2 Defect 2 resolved:
  - `verify.py` L281–290 now builds a genuine complement basis `top_vecs` of $J^2$ in $J$ with explicit full-rank assertions (`len(top_vecs) == dim J - dim J^2` and `rk(J^2 + top_vecs) == dim J`).
  - `verify.py` L306–393 symbolically verifies all Loewy identities and $w(w x^2) = 0$ over $\mathbb{F}_2[c, d, r_0, \dots, r_4]$ for both $D_4$ and $Q_8$.
  - `verify.py` L552–568 deterministically verifies `bilineal_alg_d2n` on all $N \times N$ group-basis pairs and $\{1, \zeta\}$ scalar pairs for $n \in \{3, 5, 7\}$.
- Independent checker report (`notes/check-check-1.md`, Pass 4): **PASS**.

---

## 4. Novelty & Literature Verification — PASS

- Gate 2 novelty receipt (`notes/novelty-gate2-watch-6.md`, `2026-11-29T05:04:45Z`): **PASS**.
- Independent auditor check: Semantic Scholar confirms `arXiv:1003.4679` has 0 recorded citations; direct inspection of `LIPIcs.STACS.2023.12` (Bläser–Mayer–S. 2023) and Lysikov (2012, *Diskret. Mat.* 24:4) confirms no prior settlement of Pospelov §7 Open Question 3.
