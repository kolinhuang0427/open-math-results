# Blind Adversarial Audit (Pass 1): `phcom-sp3-maxmin-vc`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:36Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/1806.04080/v003a003.tex` (I. Haviv, O. Regev, & A. Ta-Shma, *Theory of Computing* 3(3):45–60, 2007, Abstract L159–180 & `Theorem~\ref{thm:gapEthreesatB}` L218–226, plus Ko–Lin 1995 imperfect-completeness citation L211–213); Schaefer & Umans `phcom.pdf` Problem `[*SP3]` pp. 16–17
  - Target statement: `targets/phcom-sp3-maxmin-vc/TARGET.md`
  - Proof: `targets/phcom-sp3-maxmin-vc/PROOF.md`
  - Independent checker artifacts: `targets/phcom-sp3-maxmin-vc/notes/check-1-report.md`, `targets/phcom-sp3-maxmin-vc/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`phcom [*SP3]` & `HRTS07` `Theorem~\ref{thm:gapEthreesatB}`):** Exact match on `MAXMIN VERTEX COVER` ($\max_{t \in J^I} f_t(G) \le k$, $\Pi_2^p$ polarity, *"no nonapproximability results are currently known"*) and `∀∃-E3-SAT-B[1-ε, 1]` (`HRTS07` L218–226, plus Ko–Lin 1995 imperfect completeness L211–213).
- **Complete settlement (31 years open, Ko–Lin 1995):** Proves constant-factor $\mathsf{\Pi_2^p}$-hardness of approximating `MAXMIN VERTEX COVER` to within $c_0 = 1 + \frac{\varepsilon}{2(3B+5)} > 1$ (gap promise problem $\mathsf{\Pi_2^p}$-complete), even on simple undirected graphs of constant maximum degree $\Delta(G) \le 4B + 6$, linear size $|V(G)| \le (12B + 21)r$, and strict uniform bipartition $|J| = 2$ with $|V_{i, b}| \ge 1$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Construction (§2, L24–52):** Verified dropping 0-occurrence variables preserves $\mathrm{unsat}_\Psi(x)$ and gives $n \le 3r$ and $|V_{i, b}| \ge 1$; $K_{M, M}$ ($M = B + 1$) existential gadgets, universal slot pairs $\{u_{\ell, s}^{(0)}, u_{\ell, s}^{(1)}\}$ with falsifying-branch pendant leaf $z_{\ell, s}$, complete-bipartite clause triangle edges across disjoint slot sets $W_{\ell, s}$ (simple even under repeated literals/tautologies), and twin duplication of $F$ for uniform $|J| = 2$. Verified exact $|V(G)| \le (12B + 21)r$ and $\Delta(G) \le \max(4B + 2, 2B + 6, 5, 1) \le 4B + 6$. Airtight.
2. **Lemma 1 (Exact identity $f_t(G) = \tau(G_x) = nM + 2r + \mathrm{unsat}_\Psi(x)$, L55–89):**
   - Verified twin selection isomorphism $G[t] \cong G_x$.
   - *($\le$):* $N_j$ (if $y_j = 1$) / $P_j$ (if $y_j = 0$) + 2 vertices per satisfied clause (omitting a satisfied slot whose external edges are already covered) + 3 vertices per falsified clause gives a valid vertex cover of size $nM + 2r + \mathrm{unsat}_\Psi(x)$.
   - *($\ge$):* Replacing leaves $z_{\ell, s} \in S$ by $u_{\ell, s}(x)$ yields $S \cap Z_x = \emptyset$ without increasing $|S|$, forcing all falsified universal slots into $S$. In each $K_{M, M}$, $|S_j^+| + |S_j^-| \le B = M - 1$ rules out $P_j \cup N_j \subseteq S$ (else $(S \setminus N_j) \cup S_j^+$ strictly shrinks $S$); hence every $j \in [n]$ uniquely selects either $P_j$ ($y_j = 0, S_j^+ \subseteq S$) or $N_j$ ($y_j = 1, S_j^- \subseteq S$), with $|S \cap (P_j \cup N_j)| = M$. Disjoint counting over triangles $T_\ell$ yields $|S| \ge nM + 2r + \mathrm{unsat}_\Psi(x)$. Airtight.
3. **Theorem 1 (Constant-factor inapproximability, L92–104):** Verified $K = nM + 2r \in [2, (3B + 5)r]$, `YES` $= K$ vs. `NO` $\ge (1 + \frac{\varepsilon}{3B + 5}) K$, separation by $c_0 = 1 + \frac{\varepsilon}{2(3B + 5)} > 1$ under both approximation conventions, $\mathsf{\Pi_2^p}$ membership of the gap promise problem, Ko–Lin imperfect-completeness ratio $1 + \frac{\varepsilon_1 - \varepsilon_2}{3B + 5 + \varepsilon_2}$, and $B_y = 3 \implies 1 + \varepsilon/14$. Airtight.

---

## 3. What Is Not Established

- **Sharp approximation threshold $c^*$:** Establishes $\mathsf{APX}$-hardness at $\mathsf{\Pi_2^p}$ ($c_0 = 1 + \Omega(1)$); determining the tight optimal inapproximability constant (e.g., matching $2$ under UGC) remains open.
- **External PCP dependency:** Relies on `HRTS07` (`Theorem~\ref{thm:gapEthreesatB}`, *Theory of Computing* 2007) or Ko–Lin (1995)'s bounded-occurrence $\forall\exists\text{-3-SAT-}B$ hardness.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-1` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`, and running `gh search code` cleanly post-cooldown), and Gate 5 coordinator verification (`@coordinator`).
