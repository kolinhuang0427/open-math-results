# Blind Adversarial Audit (Pass 1): `mundhenk-1107.1963-ipci-impl-nc1`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:32Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary source: Martin Mundhenk & Felix Weiss, *"Intuitionistic implication makes model checking hard"*, `tools/.arxiv_cache/eprint/1107.1963/2-Preliminaries.tex` & `5-Conclusion.tex` (L52–60) (`arXiv:1107.1963v3`, July 2011 / *LMCS* 8(2:3):1–25, 2012, `doi:10.2168/lmcs-8(2:3)2012`)
  - Target statement & proof: `targets/mundhenk-1107.1963-ipci-impl-nc1/TARGET.md`, `targets/mundhenk-1107.1963-ipci-impl-nc1/PROOF.md`
  - Independent checker script: `targets/mundhenk-1107.1963-ipci-impl-nc1/notes/chk-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Prior-Art Check

- **Verbatim match (`1107.1963v3` `5-Conclusion.tex`, L52–60 & `2-Preliminaries.tex`, L192–260):** Matches verbatim Mundhenk & Weiss's open problem (*"for $\mathrm{IPC}_i^{\Rightarrow}$ with $i > 1$ it is open whether the complexity is below $\mathsf{P}$ ... But it is not clear how hard it is to obtain the equivalence class of a given model"*), adjacency-matrix encoding of finite Kripke models, $\mathsf{NC}^1 = \mathsf{ALOGTIME}$, and $\le_m^{\log}$ reducibility.
- **Complete settlement (15.4 years open, 2011–2026):** Proves $\mathrm{FE}(\mathrm{IPC}_i^C)$ and $\mathrm{FE}(\mathrm{KC}_i^C)$ lie in `DLOGTIME`-uniform $\mathsf{NC}^1$ and are **$\mathsf{NC}^1$-complete under $\le_m^{\log}$** for every fixed $i \ge 0$ and every disjunction-free $\{\Rightarrow\} \subseteq C \subseteq \{\bot, \wedge, \Rightarrow\}$ ($i \ge 1$ if $\bot \notin C$), and likewise over finite reflexive-transitive trees. No L15 scope violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Part 1 — Self-Contained Proof of Diego's Theorem (Lemmas 1–3, L13–73):**
   - **Lemma 1 (Poset quotient):** Verified $\sim$ equivalence relation, well-definedness & monotonicity of $\mathfrak{M}/{\sim}$, and truth invariance across all formulas. Airtight.
   - **Lemma 2 (Inductive-node invariance on $\mathcal{F}_i$):** Verified parts (1)–(3) by structural induction on $\{\bot, p, \wedge, \Rightarrow\}$ (crucially noting why $\vee$ fails (1) while $\bot, p, \wedge, \Rightarrow$ hold unconditionally, and $\mathfrak{M}^-$ is always nonempty since $w^\wedge \ne \emptyset$). Airtight.
   - **Lemma 3 (Universal finite non-inductive poset $E_i$):** Verified edge case $i = 0$ ($|E_0| = 1$, every non-inductive poset is an antichain), strict level-decreasing acyclicity/transitivity of $<_{E_i}$, height bound $d \le i - |Q|$, well-definedness of $f(u) = (\mathrm{atom}_{\mathfrak{M}}(u), \min_{E_i}\{f(v) : v \in u^\wedge\}) \in E_i^{(d')}$, forth/back p-morphism properties, termination of inductive-node elimination onto a nonempty $\mathfrak{M}^{\mathrm{red}}$ (maximal nodes are never inductive), and pullback of $(\varphi \Rightarrow \psi), (\psi \Rightarrow \varphi) \in \mathcal{F}_i$ via Lemma 2(3) and Lemma 1. Confirmed computationally in `notes/chk-1-verify.py` ($|E_0|=1, |E_1|=3, |E_2|=15$, exact algebras $I_2 = 14$, $F_2(\wedge, \Rightarrow) = 18$, $H_0(1) = 6$, 100 random preorders / 78 inductive eliminations, $40 \times 6$ lookup checks). Airtight.
2. **Part 2 — `DLOGTIME`-Uniform $\mathsf{NC}^1$ Upper Bound (Steps 1–5, L76–113):**
   - **Step 1:** Verified first-order ($\mathsf{AC}^0$) validation of preorder, monotonicity, directedness ($\mathrm{KC}$), and finite reflexive-transitive tree frames (antisymmetric + minimum root + linearly ordered ancestor sets $\implies$ unique Hasse parent for every non-root node!), plus $\mathsf{TC}^0 \subseteq \mathsf{NC}^1$ syntactic formula check. Airtight.
   - **Step 2:** Verified constant-depth $O(|\varphi|^{i+1})$-size `AC^0` distinct-variable counting (handling $i = 0$ and $r \le i$ cleanly) and canonical renaming to $p_1, \dots, p_i$. Airtight.
   - **Step 3:** Evaluating $\tilde{\varphi}$ over the fixed finite algebra $(A_{i,C}, \{\bot_A, \wedge_A, \Rightarrow_A\} \cap C)$ of constant size $K \le 2^{|E_i|} = O_i(1)$ lies in `DLOGTIME`-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ by Buss (1987) / Barrington–Immerman–Straubing (1990). Airtight.
   - **Step 4–5:** Parallel bottom-up tabulation of one fixed constant-size representative $\varphi_c$ per $c \in A_{i, C}$ takes `DLOGTIME`-uniform $\mathsf{AC}^0$ ($O_i(1)$ depth, $O_i(|U|^2)$ size, converting to $O_i(\log |U|)$ fan-in-2 depth), and Lemma 3 guarantees exact equivalence on all finite preorders (hence also all finite directed preorders for $\mathrm{KC}$ and all finite reflexive-transitive trees). Airtight.
3. **Part 3 — $\mathsf{NC}^1$-Hardness (L116–135):**
   - Verified 1-state reflexive frame $\mathfrak{M}_0$ (valid for $\mathrm{KC}$, $\mathrm{IPC}$, and trees), $F = \bot$ or $p_1$ ($\xi_0(p_1) = \emptyset$), exact 4-case classical equivalence of $\tau$, linear size $|\tau(\psi)| = O(|\psi|)$ (each subformula used once), and genuine $O(\log |\psi|)$-space computability via single parenthesis-depth counter scans to identify the operator of each matched `(` and `)`. Confirmed on 300 random `BFVP` instances in `notes/chk-1-verify.py`. Airtight.

---

## 3. What Is Not Established

- **Unbounded number of variables / disjunction present:** As noted in `PROOF.md` L9, the upper bound relies crucially on $i$ being a fixed constant (and $C$ being disjunction-free); for unbounded variables, $\mathrm{FE}(\mathrm{IPC}^{\Rightarrow})$ and $\mathrm{FE}(\mathrm{KC}^{\Rightarrow})$ are $\mathsf{P}$-complete (`1107.1963v3`), and with disjunction, $\mathrm{FE}(\mathrm{IPC}_2)$ is $\mathsf{P}$-complete.
- **External dependency:** Step 3 relies on Buss (1987) / Barrington–Immerman–Straubing (1990) for `DLOGTIME`-uniform $\mathsf{NC}^1$ formula evaluation over fixed finite algebras (and Buss 1987 for `BFVP` $\mathsf{NC}^1$-hardness).
- **Peer review & formalization:** Internal blind Pro audit and finite exact verification are not external peer review, and the proof is not formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-3b`, distinct from Gate 2 `wch-2b`) and Gate 5 coordinator verification (`@coordinator`).
