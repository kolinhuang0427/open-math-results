# Blind Audit Report — `targets/dmw-1507.01020-ltl-monitorability`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects, 0 minor defects)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified verbatim against `tools/.arxiv_cache/eprint/1507.01020/arxivICTAC15.tex` (Diekert–Muscholl–Walukiewicz, *ICTAC 2015* / `arXiv:1507.01020v1`):
- **Syntax & semantics of $\mathrm{LTL}_\Sigma[\mathrm{XU}]$ (`arxivICTAC15.tex` §5.2, L1070–1093):** Exact verbatim match ($\varphi ::= \top \mid a \mid \neg\varphi \mid \varphi \vee \varphi \mid \varphi \mathbin{\mathrm{XU}} \varphi$, strict next-until $(\varphi \mathbin{\mathrm{XU}} \psi)(x) = \exists z > x: \psi(z) \wedge \forall y \in (x, z), \varphi(y)$).
- **Open problem quotes:** Matches Abstract (`L397–399`), Introduction (`L458`), §5.2 `Remark 3` (`L1106–1116`), and §6 Conclusion (`L1299–1308`) verbatim: deciding LTL monitorability was left open between $\mathrm{PSPACE}$-hard and $\mathrm{EXPSPACE}$ after LTL liveness was proved $\mathrm{EXPSPACE}$-complete (and Bauer `arXiv:1006.3638v1`'s earlier $\mathrm{PSPACE}$ claim was invalidated).

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `arXiv:1507.01020v1`, `dmw15ictac.pdf`, 2015–2026 runtime verification / temporal logic literature (incl. `CONCUR 2025` *Time for Timed Monitorability*, `arXiv:2610.35151v1`), `watch/snapshots/`, and targeted web searches (alongside Gate 2's full OC `8/8` + S2 `20/20` sweep): **0 valid prior resolutions found** of $\mathrm{LTL}$ monitorability complexity.

---

## 3. Mathematical & Computational Audit — **PASS**

Every section of `PROOF.md` was audited line by line with adversarial edge-case checks:

- **Section 2 — Backward Determinism & Lasso Characterization (Lemmas 1–2):**
  - **Lemma 1:** Bottom-up deterministic left action $T_a : \{0, 1\}^s \to \{0, 1\}^s$ with $u_i = v_k \lor (v_j \land v_i)$ for $\theta_i = \theta_j \mathbin{\mathrm{XU}} \theta_k$ satisfies $\mathrm{Prof}_\varphi(a\beta) = T_a(\mathrm{Prof}_\varphi(\beta))$, $T_a(V) \subseteq V$, and $T_{xy} = T_x \circ T_y$ identically. **Airtight.**
  - **Lemma 2:** Generalized Büchi lasso equivalence `(1) ⇔ (2) ⇔ (3)` on $G_\varphi = (\{0, 1\}^s, \{(u, a, v) : u = T_a(v)\})$ with obligations $v^{(t)}_i = 0 \lor v^{(t)}_k = 1$ infinitely often for each $i \in U_{\mathrm{XU}}$: checked downward induction for $(\Leftarrow)$ and minimal-index $z = \min\{r > t : v^{(r)}_i = 0 \lor v^{(r)}_k = 1\}$ for $(\Rightarrow)$, plus $U_{\mathrm{XU}} = \emptyset$ and $|\Sigma| = 1$ corner cases. **Airtight.**
- **Section 3 — Pair-Synchronization Characterization (Lemma 3, Theorem 1, Corollary 1):**
  - **Lemma 3:** $\equiv$ is a left-action congruence ($v_1 \equiv v_2 \implies T_w(v_1) \equiv T_w(v_2)$) using $T_x \circ T_w = T_{xw}$. **Airtight.**
  - **Theorem 1 (`(1) ⇔ (2) ⇔ (3) ⇔ (4)`):** Verified concatenation directions on both sides: right-concatenation $W_{k+1} = W_k z$ in `(1) ⇒ (2)` preserves constancy of $(g_j \circ T_{W_k}) \circ T_z$ via $T_z(V) \subseteq V$; left-concatenation $W_{k+1} = z W_k$ in `(4) ⇒ (3)` preserves equivalence $T_z(T_{W_k}(v_j)) \equiv T_z(u)$ via Lemma 3. **Airtight.**
  - **Corollary 1:** Shortest pair-merging word in $\widetilde{V} = V/{\equiv}$ ($r \le 2^s$) visits no unordered pair twice, so $|z| \le \binom{r}{2}$ and $|W| \le (r-1)\binom{r}{2} < 2^{3s}$ (holds at $r = 1$ with $|W| = 0$). **Airtight.**
- **Section 4 — $\mathrm{PSPACE}$ Upper Bound & Propositional $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ Remark:**
  - Verified exact step bounds: Phase A/B of $\mathtt{InV}(v)$ test path lengths $0, \dots, 2^s - 1$ (including mandatory step when `moved = false`, handling $U_{\mathrm{XU}} = \emptyset$ and self-satisfied $u^*$), giving $O(s+b)$ nondeterministic $\to O((s+b)^2)$ deterministic space via Savitch.
  - Verified $\mathtt{NotEquiv}$ explores $x = a_t \cdots a_1$ right-to-left up to length $2^{2s} - 1$ in $O(s+b)$ nondeterministic space $\to$ deterministic $\mathtt{Equiv}$ in $O((s+b)^2)$ space via Savitch + complementation.
  - Verified $\mathtt{CanSync}$ invokes deterministic $O((s+b)^2)$-space $\mathtt{Equiv}$ inline inside an $O((s+b)^2)$-space NTM (valid without extra oracle/alternation!) $\to$ deterministic $O((s+b)^4)$ space via Savitch; outer enumeration over $\{0, 1\}^s \times \{0, 1\}^s$ takes total deterministic $O((s+b)^4)$ space $\subseteq \mathrm{PSPACE}$.
  - Verified the propositional $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ over $\Sigma = 2^{\mathrm{AP}}$ remark (guesses single letters in $b = |\mathrm{AP}|$ bits without enumerating $2^{\mathrm{AP}}$; non-strict $\mathbf{U}$ recurrence $u_i = u_k \lor (u_j \land v_i)$ and minimal-index $z \ge t$ proof; hardness formula with fresh $p_\#$). **Airtight.**
- **Section 5 — Self-Contained $\mathrm{PSPACE}$-Hardness (Lemma 4 & Theorem 2):**
  - **Lemma 4:** Double-hash suffix $u \cdot \#\# \cdot \alpha_0$ guarantees `#` occurs at position $i = |u| + 1 \ge 1$ even when $u = \varepsilon$, while $u \cdot \#^\omega \in L(\Phi(\psi))$ always. **Airtight.**
  - **Theorem 2:** Verified all tape indices ($m = p(n) + 2$ with sentinel blanks at $0, m-1$, block length $m+1$, window position $p = k(m+1)+i \implies p + m + 2 = (k+1)(m+1)+1+i$, zero spurious constraints at $\alpha(p+1) = \$ \notin A$), all 5 transition-table cases, and linear $O(m)$ formula size (noting $\mathbf{G}$ is applied only once at the outermost level of $\psi_{\mathrm{per}}, \psi_{\mathrm{trans}}$, preventing abbreviation blowup). **Airtight.**
- **Section 6 — Corollary 2 (Eventual Liveness / Factor Universality):**
  - Verified $\Sigma = \Gamma \times \{0, 1\}$ product construction eliminates all good prefixes while preserving bad prefixes via $\pi_1$, establishing eventual liveness $\iff \mathrm{Fact}(L(\psi)) = \Gamma^*$ and $\mathrm{PSPACE}$-completeness (lower bound via $\neg\Phi_x$). **Airtight.**
- **Independent mechanical verification:** Ran `notes/chk-2-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): 60 lassos + 12 handcrafted + 35 random formulas, 45 propositional $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ lasso checks, explicit TM encoding + 4 mutations, and 9 Corollary 2 reductions all PASS.

---

## 4. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-2b`, distinct from Gate 2 watcher `wch-1b`) and Gate 5 coordinator approval (`@coordinator`) as a landmark **11.4-year-old $\mathrm{PSPACE}$-completeness resolution** of `LTL` monitorability (`Diekert–Muscholl–Walukiewicz ICTAC 2015 / arXiv:1507.01020v1`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: covers pure-future $\mathrm{LTL}_\Sigma[\mathrm{XU}]$ and standard propositional $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$; past-time LTL or timed-automata monitorability not claimed; not peer-reviewed or Lean-formalized).
