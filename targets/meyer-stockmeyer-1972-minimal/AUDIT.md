# Blind Adversarial Audit (Pass 1): `meyer-stockmeyer-1972-minimal`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read `notes/triage-brief.md`, `notes/chk-1-report.md`, or author `verify.py`)
- **Date (UTC):** `2026-12-14T18:28Z`
- **Verdict:** **`PASS`** (0 blocking defects; 1 harmless metadata nit on `TARGET.md` L45–51 noted below)
- **Files audited (blind):**
  - Primary sources: Schaefer & Umans `phcom.pdf` (Oct 5, 2008, Problem `[*O3] MINIMAL`, p. 29); Reijo Jaakkola, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"*, `tools/.arxiv_cache/eprint/2610.34516/main.tex` (`arXiv:2610.34516v1`, Oct 25, 2026)
  - Target statement & proof: `targets/meyer-stockmeyer-1972-minimal/TARGET.md`, `targets/meyer-stockmeyer-1972-minimal/PROOF.md`
  - Independent checker script: `targets/meyer-stockmeyer-1972-minimal/notes/chk-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Novelty Distinction

- **Verbatim match (`phcom [*O3]`, p. 29):** Matches Meyer–Stockmeyer's exact problem `MINIMAL` (*"Given: A well-formed Boolean formula $\phi$. The size $|\phi|$ of a formula is the number of occurrences of literals in the formula. Question: There is no well-formed Boolean formula $\psi$ such that $\psi \equiv \phi$ and $|\psi| < |\phi|$."*). Applies simultaneously under constant-free $\{\land, \lor, \neg\}$, with constants $\top, \bot$ of size $0$ or $1$, and with $\to$ added (and binary-gate / total-node counts for constant-free $\{\land, \lor\}$ with free $\neg$).
- **Complete settlement (54 years open, 1972–2026):** Proves `MINIMAL` (and fixed-depth `MINIMAL`$_d$ for every $d \ge 6$) is **$\mathsf{\Pi_2^p}$-complete under polynomial-time many-one reductions ($\le_m^p$)**. No L15 scope violation.
- **Exact distinction from `arXiv:2610.34516v1` (Jaakkola, Oct 25, 2026):** Inspected `2610.34516/main.tex` in full (L1–428). Jaakkola settles `MEE` under $\le_m^p$ by using weight $W = b + 1$ on $p_i$ to absorb unknown slack $b = \sum |\theta_i|$; its auxiliary formula $\delta = \eta \land \bigvee(p_i \land \theta_i)$ is not minimal, so its output $\phi^w$ does not resolve `MINIMAL`. The present proof eliminates all slack via the $z$-guarded comb-padded DNF cover + cyclic-clone `(1+, 1-)` auxiliary formula $\tilde{\delta}'$ achieving exact zero-slack minimality $L(\tilde{\delta}') = |\tilde{\delta}'|$ with uniform weight $1$ on $V_\delta$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 ($\mathrm{MINIMAL} \in \mathsf{\Pi_2^p}$, L30–42):** Normalization (eliminating $\to$, NNF conversion, substituting $0$ for variables outside $\mathrm{Var}(\phi)$, simplifying constants) never increases $|\psi|$ and bounds candidate bit-length polynomially (handling constant $\phi$ and constant candidates $\top, \bot$ under both size-0 and size-1 conventions). Airtight.
2. **Section 2 (Lemmas 1 & 2, L45–76):**
   - **Lemma 1 ($L(\phi^w) = L_w(\phi)$):** Verified both directions for non-constant constant-free NNF $\phi$ (substitution $s \mapsto \bigwedge_{j=1}^{w(s)} s^{(j)}$ for $\le$, and minimum-occurrence $j^*(s)$ selection + setting $s^{(j)} := \top$ for $j \ne j^*(s)$ for $\ge$; holds cleanly even when some $c(s^{(j^*)}) = 0$). Airtight.
   - **Lemma 2 (Polarity essentiality):** Standard monotonicity/anti-monotonicity of NNF formulas in absent positive/negative variables. Airtight.
3. **Section 3 (Steps 3.1–3.2 & Lemmas 3–4, L79–152):**
   - Verified degenerate input handling ($0$ clauses $\mapsto x_1$, empty clause $\mapsto x_1 \land x_1$, $k = 0 \mapsto$ dummy $y_1$), empty existential set $m = 0$, and contradictory/repeated-literal clauses in $\varphi_{\mathrm{CNF}}$.
   - **Lemma 3 (`∀∃-3SAT` $\to$ `co-DNF-SSC`):** Comb partition $E_0, \dots, E_k$ of $\{0, 1\}^k$ cleanly enforces $0 \in I$ and $|I \cap \{(j, 0), (j, 1)\}| = 1$ under $c = 0$, and $c = 1$ enforces $\forall \vec{z}\, \varphi_{\mathrm{DNF}}(\vec{y}^*, \vec{z}) = 1$. Airtight.
   - **Lemma 4 (Degree-$\ge 2$ normalization, $z$-guard, $(k'+1)$-comb padding):** Verified $2 \le k' < |I_0| = k' + 1 < n'$, exact cover equivalence ($\le k'$ iff original $\le K_{\mathrm{cov}}$), $d_x \ge 2$ for every $x \in \Phi'$ (including $d_z \ge 3$ and $d_{s_t} = k' + 2 - t \ge 2$), and that duplicating terms in Step 3.2(1) preserves semantics and gives distinct term/literal indices. Airtight.
4. **Section 4 (Zero-slack `(1+, 1-)` formula $\tilde{\delta}'$, Lemmas 5 & 6, L155–229):**
   - Verified exact `(1+, 1-)` occurrence count for every variable in $V_\delta$ (total size $|\tilde{\delta}'| = 2n' + 4 N_{\mathrm{lit}} = 2n' + B$, using $d_x \ge 2$ so $x_a \ne x_{a+1}$).
   - Verified both identities of $\bar{L}_{x, a}$ (inconsistency trigger: $x_a = 1, x_{a+1} = 0 \implies \bar{L}_{x, a} = 1$; consistent evaluation: $x_a = x_{a+1} = w(x) \implies \bar{L}_{x, a} = \ell^{(x, a)}(w) \land u^{(x, a)}$) in both polarity branches.
   - **Lemma 5 (Cover equivalence of $\tilde{\tau}'$):** Verified both (1) (inconsistency trigger forces clone agreement $v(x_1) \le \dots \le v(x_{d_x}) \le v(x_1)$) and (2) (including $I = \emptyset$). Airtight.
   - **Lemma 6 (Zero-slack minimality $|\alpha| \ge |\tilde{\delta}'|$):** Hand-checked all 6 explicit critical assignments — **including adversarial edge cases** of contradictory/repeated literals in $T_{i, m}$, duplicated terms from Step 3.2(1), and boundary cycle length $d_x = 2$ (where $a + 1 \equiv a - 1 \pmod 2$). In Case 3 ($\neg u_{i, m, t}$), $z$ occurs only positively in Group 1 so $w(z) = 0$ always, ensuring $u_{i, m', t_z(i, m')} = 1$ kills every other term $m' \ne m$ while leaving all $\bar{L}_{y, a} = 0$ and all $t' \ne t$ in term $m$ set to $u = 0$. In Cases 5 & 6 ($+x_a, \neg x_a$), $u \equiv 0$ collapses both polarity forms of $\bar{L}_{x, a}$ to $x_a \land \neg x_{a+1}$, working identically for $d_x = 2$ and $d_x \ge 3$. Confirmed computationally across all 6 critical assignments on 6 QBF cases + exhaustive 64-assignment tiny SSC in `notes/chk-1-verify.py`. Airtight.
5. **Section 5 (Lemma 7 & Main Theorem, L232–303):**
   - **Lemma 7:** Verified $+r, \neg q$ essentiality under $p_1 = \dots = p_{n'} = 1$, uniqueness of $r$ and $\neg q$ from $\mathrm{size}_w(\psi) \le 3M - 1 < 3M$, $d \ge 1$, $\gamma_i \models \tilde{\delta}'$ (using anti-monotonicity of $\gamma_i$ in $q$), $\psi \equiv \alpha \lor (r \land \beta)$ with exact weight partition, $\ell \ge 1$ (since $\tilde{\delta}'$ is satisfiable), and $m \ge 1$ with $\neg q$ in $\beta$ (since $\beta|_{p \equiv 1} \equiv \neg q$). Airtight.
   - **Main Theorem Case 1 & Case 2:** Verified Case 1 ($|I'| \ge 1$ always, $\Psi_{\mathrm{small}}^w \equiv \Psi_0^w$, $|\Psi_{\mathrm{small}}^w| \le |\Psi_0^w| - 1$) and Case 2 ($\mathrm{size}_w(\alpha) = |\alpha| \ge 2n' + B$ via Lemma 6, $\mathrm{size}_w(\beta) \ge M + |J|$, forcing $|J| \le k' < n'$, then Lemma 5(2) + flipping $p_i \mapsto 1$ for $i \notin J$ contradicts $\tilde{\delta}' \lor \beta \equiv \eta' \lor \neg q$).
   - **Polynomial time & depth $6$:** Verified $|\Psi_0^w| = 3M - 1 = O(C + k^2)$ and exact alternating NNF depth $6$ ($\Psi_0^w, \Psi_{\mathrm{small}}^w$, and degenerate outputs of depth $\le 1 \le 6$). Airtight.

---

## 3. Harmless Non-Blocking Nit

- **`TARGET.md` L45–51:** Retains the pre-attack `## Concrete Springboard ... Marked screened.` notes from `scout-5` (does not affect the proof or theorem; can be replaced with a concise resolution summary when flipping `status: reported`).

---

## 4. What Is Not Established

- **Other formula size measures & bases:** As explicitly disclosed in `PROOF.md` L22, the proof covers literal-occurrence size (and binary-gate / total-node count on constant-free $\{\land, \lor\}$ with free $\neg$) over $\{\land, \lor, \neg\}$ (with optional $\top, \bot, \to$); it does **not** establish completeness for size measures charging individually for unary $\neg$ or for bases containing $\oplus, \leftrightarrow$.
- **Fixed depth $d \in \{3, 4, 5\}$:** The construction yields alternating depth $6$ (so `MINIMAL`$_d$ is settled for all $d \ge 6$); whether `MINIMAL`$_d$ is $\mathsf{\Pi_2^p}$-complete under $\le_m^p$ for $d \in \{3, 4, 5\}$ is not established here.
- **Peer review & formalization:** Internal blind Pro audit and finite computational testing are not external peer review, and the proof is not formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects. Ready for independent Gate 3 final novelty check (`@wch-2b`, distinct from Gate 2 `wch-1b`) and Gate 5 coordinator verification (`@coordinator`).
