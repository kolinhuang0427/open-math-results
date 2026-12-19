# Blind Adversarial Audit (Pass 1): `kullmann-1604.01288-basicn`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:42Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary sources: Oliver Kullmann & Xishun Zhao, *"Unsatisfiable hitting clause-sets with three more clauses than variables"*, `tools/.arxiv_cache/eprint/1604.01288/main.tex` (`arXiv:1604.01288v1`, §1 L1865–1890, `def:maxvarhitdef`, `con:basicn`, `con:concfinhitstr`) and *"Bounds for variables with few occurrences in conjunctive normal forms"*, `tools/.arxiv_cache/eprint/1408.0629/main.tex` (`arXiv:1408.0629v5`, §15.4 L4737–4749, `con:finhit`, `lem:conjimplcomp`)
  - Target statement & proof: `targets/kullmann-1604.01288-basicn/TARGET.md`, `targets/kullmann-1604.01288-basicn/PROOF.md`
  - Independent checker script: `targets/kullmann-1604.01288-basicn/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Novelty

- **Verbatim match (`1604.01288v1` `con:basicn` L1873–1875 & `1408.0629v5` `con:finhit` L4738–4740):** Exact verbatim match on $\Uclash$, $\Uclashns$, $\delta(F) = c(F) - n(F)$, $\maxnhitdef(k)$, and the Finiteness Conjecture (originally Conjecture 25 of Kullmann–Zhao 2011; 10–15 years open).
- **Complete unconditional settlement:** Proves $\maxnhitdef(1) = 0$ and $\maxnhitdef(k) \le 5k - 6 < +\infty$ for every integer $k \ge 2$, settling both `con:basicn` and `con:finhit` unconditionally (and yielding computability of $k \mapsto \minnonmerh(k)$ via `lem:conjimplcomp`). No L15 scope violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Setup & Partition of $\{0, 1\}^V$, L11–20):** Verified $n = 0 \implies F = \{\bot\}, k = 1$; $n \ge 1 \implies \bot \notin F$; pairwise clashing + unsatisfiability gives exact partition $\bigsqcup_{C \in F} B(C) = \{0, 1\}^V$ with $w_C = 2^{-|C|} = |B(C)|/2^n > 0$ and $\sum_{C \in F} w_C = 1$. Airtight.
2. **Lemma 1 (Fourier Disjoint Orthogonality, L25–43):**
   - Verified sign convention $z_v(\alpha) = 1 - 2\alpha(v)$ matches $u_v(C) \in \{+1, -1\}$ identically on $B(C)$, and involution flipping $v_0 \in R \setminus \var(C)$ kills $\sum_{\alpha \in B(C)} z_R(\alpha)$ whenever $R \not\subseteq \var(C)$.
   - Verified disjointness $S \cap T = \emptyset$ yields $u_S u_T = u_{S \cup T}$ pointwise, so $\langle u_S, u_T \rangle_w = 2^{-n} \sum_{\alpha \in \{0, 1\}^V} z_{S \cup T}(\alpha) = 0$ for $S \cup T \ne \emptyset$.
   - Verified $\mathbf{1}$ and $\{u_v : v \in V\}$ are $n + 1$ nonzero pairwise orthogonal vectors in $\mathbb{R}^F$ ($\langle \cdot, \cdot \rangle_w$ positive-definite), giving $\dim(V_1^\perp) = m - n - 1 = k - 1$. Airtight.
3. **Lemma 2 (Matching Bound $t \le k - 1$, L44–68):**
   - Verified $v_e = u_e - \alpha_e u_a - \beta_e u_b$ is well-defined ($\langle u_a, u_a \rangle_w, \langle u_b, u_b \rangle_w > 0$), lies in $V_1^\perp$, and satisfies $\langle v_e, v_{e'} \rangle_w = 0$ for disjoint edges $e \cap e' = \emptyset$ by three applications of Lemma 1.
   - Verified nonvanishing ($v_e \ne 0$) across all three cases: Case 3a ($F[a] \setminus F[b] \ne \emptyset \implies \alpha_e = 0, \beta_e \in \{\pm 1\} \implies F[b] \subseteq F_a$ or $F_{\ol{a}}$), Case 3b (symmetric), and Case 3c ($F[a] = F[b]$: every valid $P \subseteq \{-1, +1\}^2$ contains either $\{(+1,+1),(-1,-1)\}$ or $\{(+1,-1),(-1,+1)\}$, yielding $2 = 0$ or $-2 = 0$). Confirmed exhaustively across all $16$ subsets in `notes/chk-2-verify.py`. Airtight.
4. **Lemma 3 (Laminar Forest Empty-Slot Bound $m \ge 2(|I| + 1)$, L72–99):**
   - Verified $I = V \setminus V(M)$ is independent in $G$, and nonsingularity ($|F_{\ol{y}}| \ge 2 > 0$ with $F_y \cap F_{\ol{y}} = \emptyset$) forces strict nesting $F[u] \subseteq F_y \subsetneq F[v]$, giving distinct sets $F[u] \ne F[v]$, exact laminarity, and unique slots $s(u) \in \{p(u), \ol{p(u)}\}$.
   - Verified $(I, \prec)$ is a finite rooted forest with $R \ge 1$ roots, so $|\mathcal{E}| = 2|I| - |\lit(I) \setminus \mathcal{E}| \ge 2|I| - (|I| - R) = |I| + R \ge |I| + 1$ (even when multiple children share the same slot).
   - Verified pairwise disjointness of $\{F_x : x \in \mathcal{E}\}$: same variable $\implies y = \ol{x}$; disjoint $F[u], F[v] \implies$ disjoint; nested $v \prec u \implies$ child $w$ of $u$ on the unique upward path satisfies $F_y \subseteq F[v] \subseteq F[w] \subseteq F_{s(w)}$, and $x \in \mathcal{E} \implies x = \ol{s(w)} \implies F_x \cap F_y = \emptyset$.
   - Summing $|F_x| \ge 2$ over $x \in \mathcal{E}$ yields $m \ge 2|\mathcal{E}| \ge 2(|I| + 1)$. Confirmed across 30 structured & glued $\Uclashns$ instances in `notes/chk-2-verify.py`. Airtight.
5. **Section 4 (Conclusion, L102–117):** Verified $n \ge 1 \implies k \ge 2$ (yielding $\maxnhitdef(1) = 0$), $I = \emptyset \implies n = 2t \le 2k - 2 \le 5k - 6$, $I \ne \emptyset \implies n \le k + 4t - 2 \le 5k - 6$, and finiteness of isomorphism types ($\le 2^{3^{N_k}}$). Airtight.

---

## 3. What Is Not Established

- **Exact constant $4k - 5$ (`con:concfinhitstr` / `con:uppboundfinhit`):** As explicitly noted in `PROOF.md` L122, this proves the linear upper bound $\maxnhitdef(k) \le 5k - 6$ (settling `con:basicn` and `con:finhit`), not the stronger exact equality $\maxnhitdef(k) = 4k - 5$.
- **Peer review & formalization:** Internal blind Pro audit and finite exact computation are not external peer review, and the proof is not yet formalized in Lean 4 (though it is a prime candidate for a short Lean 4 formalization!).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-1b`, distinct from Gate 2 `wch-3b`) and Gate 5 coordinator verification (`@coordinator`).
