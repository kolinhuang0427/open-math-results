# Blind Audit Report — `targets/komarath-1503.00275-n5-m3-comparator`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects, 0 minor defects; preserve explicit $M_3$ scope caveat)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified verbatim against `tools/.arxiv_cache/eprint/1503.00275/lattice.tex` (`arXiv:1503.00275v2`, Komarath–Sarma–Sunil, 2015 / ICALP 2015 / *Information and Computation* 261(2):160–174, 2018):
- **Open problems (`lattice.tex` §7, L1459–1471):** Exact verbatim quote — explicitly proposes establishing a distributive-vs-non-distributive dichotomy between $\mathsf{CC}$ and $\mathsf{P}$ via $M_3\text{-}\mathsf{CC} = (N_5, a)\text{-}\mathsf{CC} = \mathsf{P}$ (using Birkhoff's $M_3$-$N_5$ theorem), and asks whether a lattice-structure dichotomy holds for skew comparator circuits.
- **Model definitions (`lattice.tex` §2–§3, Def. 1, Prop. 1, `thm:birkhoff`, `thm:L`):** Exact match on comparator circuits, wire DAGs, syntactic vs. semantic skewness, logspace uniformity, and completeness of $(L, z)\text{-}\mathsf{CCVP}$.
- **Scope honesty (`TARGET.md` L51–55, `PROOF.md` L213–217):** Transparently preserves the caveat that $(M_3, z)\text{-}\mathsf{CC}$ and $(M_3, z)\text{-}\mathsf{SkewCC}$ (between $\mathsf{CC}$ and $\mathsf{P}$) and unconditional complexity separations ($\mathsf{CC} \ne \mathsf{P}$, $\mathsf{L} \ne \mathsf{CC}$) remain open, while completely refuting $(N_5^k, z)\text{-}\mathsf{CC} = \mathsf{P}$ and the proposed Birkhoff distributive-vs-non-distributive dichotomies for both `CC` and `SkewCC`.

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `arXiv:1503.00275v2` (post-referee revision), sole OpenCitations citer `ITCS 2022` (`10.4230/LIPIcs.ITCS.2022.34`, Cavalar–Komarath–Lu, shrinkage/PRGs for Boolean comparator circuits — orthogonal), authors' publications, `watch/snapshots/`, and targeted web searches: **0 prior resolutions found** for $N_5$/$N_5^k$/$N_r$ collapse or $M_3$ skew lower bound / modular metric contraction.

---

## 3. Mathematical & Computational Audit — **PASS**

Every lemma and theorem in `PROOF.md` was verified line by line:

- **Lemma 1 (Algebraic decomposition on $N_r$, $r \ge 5$, L24–56):**
  - Verified $\alpha(y) = [y \ge a_1]$ and $\gamma(y) = [y \ge c]$ are exact lattice homomorphisms $N_r \to \{0, 1\}$ (principal filter / principal ideal complements).
  - Verified $\beta_\ell(y) = [y \ge a_\ell]$ ($2 \le \ell \le d$) satisfies $\beta_\ell(x \wedge y) = \beta_\ell(x) \wedge \beta_\ell(y)$ and $\beta_\ell(x \vee y) = \beta_\ell(x) \vee \beta_\ell(y) \vee (\alpha(x \vee y) \wedge \gamma(x \vee y))$ identically on $N_r \times N_r$, together with De Morgan duals (4) and exact 2-or-3-literal characterizations of every element $z \in N_r$ (5). **Airtight.**
- **Theorem 1 ($(D \times \prod_{j=1}^t N_{r_j}, z)\text{-}\mathsf{CC} = \mathsf{CC}$, L60–108):**
  - Lower bound $\mathsf{CC} \subseteq (L, z)\text{-}\mathsf{CC}$ for $|L| \ge 2$: exact for both $z \ne 0_L$ (append $(w_1, z)$) and $z = 0_L$ (De Morgan dual Boolean circuit).
  - Upper bound $(N_r, z)\text{-}\mathsf{CCVP} \le_m^{\log} \mathsf{CCVP}$: verified fresh prefix blocks $\mathcal{B}(\alpha, t), \mathcal{B}(\gamma, t)$ feeding $e_t$ into $\mathcal{B}(\beta_\ell)$ (and symmetrically $\bar{e}_t$ into $\mathcal{B}(\bar{\beta}_\ell)$), $O(m r_w)$ lines and $O(m^2)$ gates, $O(\log(r_w + m))$ workspace, and Birkhoff extension to $D \times \prod N_{r_j}$ (including $|D| = 1$). **Airtight.**
- **Theorem 2 ($(D \times \prod_{j=1}^t N_{r_j}, z)\text{-}\mathsf{SkewCC} = \mathsf{L}$, L111–158):**
  - Lower bound $\mathsf{L} \subseteq (L, z)\text{-}\mathsf{SkewCC}$: exact via $\mathsf{L} = \mathsf{coL}$ and `thm:L`.
  - Upper bound $(N_r, z)\text{-}\mathsf{SkewCC} \subseteq \mathsf{L}$: verified out-degree $\le 1$ on every $v \in V$ in $G_\alpha, G_\gamma, G_{\beta_\ell}$ (using distinctness $a_t \ne b_t$ after skipping self-gates $i_t = j_t$), verified Claims A & B hold under both **syntactic** and **semantic** skewness (since $G_h \setminus \{s\}$ and $G_{\beta_\ell} \setminus \{s\}$ are subgraphs of the wire DAG, unused subgraphs cannot interfere with wires reaching $w_1^{\mathrm{fin}}$), and verified explicit non-recursive $O(\log(r_w + m))$-space evaluation. **Airtight.**
- **Theorem 3(a) ($\mathsf{CC} \subseteq (M_3, z)\text{-}\mathsf{SkewCC}$ for all $z \in M_3$, L166–199):**
  - Hand-verified all 10 gates on all 4 input pairs $(u, v) \in \{0, 1\}^2$ under $E(0) = (0, 0), E(1) = (a, b)$, verified every used AND gate (3, 4, 6, 8, 9, 10, plus output decoding) has an unmodified constant input in $\{a, b, c, 1\}$, and verified output decoding for both $z \ne 0$ and $z = 0$ (via $\mathsf{CC} = \mathsf{coCC}$). **Airtight.**
- **Theorem 3(b) (Modular Lattice Metric Contraction, L201–209):**
  - Hand-verified valuation expansion $d(x, y) = 2\operatorname{rk}(x \vee y) - \operatorname{rk}(x) - \operatorname{rk}(y)$ and the 2-line proof $(u_1 \wedge u_2) \vee (v_1 \wedge v_2) \le (u_1 \vee v_1) \wedge (u_2 \vee v_2)$, yielding $d(u_1 \wedge u_2, v_1 \wedge v_2) + d(u_1 \vee u_2, v_1 \vee v_2) \le d(u_1, v_1) + d(u_2, v_2)$ for every finite modular lattice and ruling out any wire-copying gadget $E(b) \mapsto (E(b), E(b))$ for non-constant $E : \{0, 1\} \to L^k$. **Airtight.**
- **Independent mechanical verification:** Ran `notes/chk-1-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): Lemma 1 on $N_5..N_9$, Theorem 1 on $N_5..N_7$/$m=0$/self-gates/$N_5^2$/reverse, Theorem 2 on semantic-only & adversarial skew circuits, Theorem 3(a) 10-gate $M_3$ gadget & decoding, and Theorem 3(b) modular contraction all PASS.

---

## 4. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-1b`, distinct from Gate 2 watcher `wch-3b`) and Gate 5 coordinator approval (`@coordinator`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: refutes $(N_5^k, z)\text{-}\mathsf{CC} = \mathsf{P}$ and the proposed Birkhoff distributive-vs-non-distributive dichotomies modulo $\mathsf{CC} \ne \mathsf{P}$ / $\mathsf{L} \ne \mathsf{CC}$; exact complexity of $(M_3, z)\text{-}\mathsf{CC}$ and $(M_3, z)\text{-}\mathsf{SkewCC}$ between $\mathsf{CC}$ and $\mathsf{P}$ remains open; not peer-reviewed or Lean-formalized).
