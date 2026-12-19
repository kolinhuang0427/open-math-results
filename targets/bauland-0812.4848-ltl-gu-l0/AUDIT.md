# Blind Adversarial Audit: `bauland-0812.4848-ltl-gu-l0`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary sources `tools/.arxiv_cache/eprint/0812.4848/prelim.tex` (ll. 1–160) & `targets/bauland-0812.4848-ltl-sat-affine/TARGET.md` (confirming 100% disjointness from Report `#158`), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor math defects; 1 tiny non-blocking completeness note on l. 131 below)

---

## 1. Primary-Source Statement, Semantics & Disjointness: **PASS**

- **Verbatim match (`0812.4848/prelim.tex` ll. 49–86):** Non-strict Until $\mathsf{U}$ ($k \ge i$, $\forall i \le j < k$), $\mathsf{F}\varphi = \mathrm{true}\mathbin{\mathsf{U}}\varphi$, $\mathsf{G}\varphi = \neg\mathsf{F}\neg\varphi$, satisfiability $= \exists S, \exists i \in \mathbb{N} : S, s_i \models \varphi$, and `PSPACE` upper bound (`lemma:PSPACE_ub_all`(1)) match `PROOF.md` §1 verbatim. Because $\Phi_x$ uses only $\{\mathsf{G}, \mathsf{U}\}$ and no $\mathsf{S}$, satisfiability at $s_i$ coincides with satisfiability at $s_0$ by shifting $t \mapsto t + i$ even for the $4$ $\mathsf{S}$-augmented supersets.
- **100% disjointness from Report `#158` (`bauland-0812.4848-ltl-sat-affine/TARGET.md` l. 28) & `#885` (`bauland-0812.4848-s-pspace`):** Report `#158` explicitly left ALL $\mathsf{U} \in M$ over constant-free $\mathcal{L}_0$ open; `#885` covers only $\mathsf{S}$-without-$\mathsf{U}$ over $\mathcal{L}$. Zero overlap.
- **Full settlement & scope (`CHARTER.md` L15):** Establishes exact **$\mathsf{PSPACE}$-completeness** for all $8$ $\{\mathsf{G}, \mathsf{U}\}$-containing constant-free affine cells over every finite $[B] = \mathcal{L}_0$. Transparently disclaims pure-$\{\mathsf{G}\}/\{\mathsf{G}, \mathsf{X}\}$ over $\mathcal{L}_0$, the $8$ $\mathsf{U}$-without-$\mathsf{G}$ cells over $\mathcal{L}_0$, past-only $\mathsf{S}$-without-$\mathsf{U}$ cells, and Report `#158`'s $26$ cells.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 (Read-once $\oplus$-simulation for arbitrary finite $[B] = \mathcal{L}_0$, ll. 23–31): SOUND.** Both Case 1 (even $|I_f| \ge 2$ cancelling one shared dummy variable $w$ mod $2$ on every trace) and Case 2 (odd-only $|I_f|$ forcing a constant-$0$ gate $h \in B$ since otherwise $[B] \subseteq \mathcal{L}_3 \subsetneq \mathcal{L}_0$) yield constant-size $g_B(x, y) \equiv x \oplus y$ strictly read-once in both $x$ and $y$.
- **Lemma 2 (Constant-free conjunction engine $\mathcal{A}$ and balanced tree $\mathrm{Tree}_{\mathcal{A}}$, ll. 34–55): SOUND.** Verified soundness of $\mathcal{A}(X, Y; z) = \mathsf{G}(Y) \oplus (\mathsf{G}(X) \mathbin{\mathsf{U}} z) \oplus (\mathsf{G}(X) \mathbin{\mathsf{U}} (\mathsf{G}(Y) \oplus z))$ ($\mathsf{G}(X)(t) = 0 \implies \mathcal{A}(t) = 0$; $\mathsf{G}(Y) \equiv 0^\omega$ on $[T, \infty) \implies \mathcal{A}(T) = 0$), completeness via $z(t) = t \bmod 2$, and balanced-tree size $S(h) = 4 S(h-1) + O_B(1) = O_B(K^2 L)$.
- **Lemma 3 (Constant-free $\mathsf{G}$-depth-2 injector $\widehat{\Phi}(u, R; z_0)$, ll. 58–75): SOUND.** Verified exact pairwise cancellation of Terms $1/2$ & $3/4$ when $u = 0$ i.o., exact cancellation of Terms $1/3$ & $2/4$ via $\mathsf{G}\mathsf{G}\alpha \equiv \mathsf{G}\alpha$ when $R = 0$ i.o., completeness via $z_0 = 0\,1^\omega$ giving $0 \oplus 0 \oplus 0 \oplus 1 = 1$, and size $2|R| + O_B(1)$.
- **Theorem 1 (Stutter-invariant 4-phase clock, `Const`, `Gate`, `And`, reset-at-$q_{\mathrm{acc}}$ DTM, ll. 78–135): SOUND.** Checked every clock/constancy/gating/`And` identity on $[T^*, \infty)$, mutual exclusivity & exhaustiveness of $\{\mathrm{is\_acc}, \mathrm{is\_trap}, \mathrm{fire}_{q, a}\}$, out-of-bounds trapping via `oob`, bounded step-counter reset forcing exact initial configuration at $m_1 + 1$, and periodic completeness trace (including verifying every leaf at $c_2$ and $c_0$).
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` (`8,192` exhaustive lasso checks + Z3 stuttered clock/`Const`/`And`) and `verify.py` (AST `FLOATS: []`, `DIVS: []`, strictly `{G, U, XOR}` AST + Z3 DTM YES/NO) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Note & Scope Caveats

- *Tiny non-blocking completeness note (`PROOF.md` ll. 82, 109, 131):* For a DTM with distinct states $q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ ($|Q| \ge 3$), $q_{\mathrm{bits}} = \lceil \log_2 |Q| \rceil \ge 2$, so $\mathrm{is\_acc} = \mathrm{is}_{q_{\mathrm{acc}}}$ is always an outer `And` gate variable freely settable to `0` on $c_2$ (and even if $|Q| = 2$, encoding $q_{\mathrm{acc}}$ as `1` gives $\mathrm{is\_acc} = s_0 = 0$ on $c_2$).
- **Scope caveats (*What is not established*):** Pure-$\{\mathsf{G}\}/\{\mathsf{G}, \mathsf{X}\}$ over $\mathcal{L}_0$, the $8$ $\mathsf{U}$-without-$\mathsf{G}$ cells over $\mathcal{L}_0$, past-only $\mathsf{S}$-without-$\mathsf{U}$ cells over $\mathcal{L}$ and $\mathcal{L}_0$, and Report `#158`'s $26$ cells are explicitly excluded. Written proof, internally audited and Z3/lasso-verified; not peer-reviewed and not yet Lean-formalized.
