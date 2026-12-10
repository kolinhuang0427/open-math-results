# Adversarial Audit Report — `targets/segerlind-cs0701054-obdd-random-3cnf`

- **Target:** Exponential Size Lower Bounds for Explicit (`OBDD(∧)`) and Bounded-Projection (`nOBDD(∧, ∃^{\gamma n}, reordering)`) Refutations of Random $3$-CNFs Across All $n!$ Variable Orderings Simultaneously (Nathan Segerlind, `arXiv:cs/0701054v1` / `ECCC TR07-009`, `OBDDtl.tex` §1.5 L485–489 *"This is open even for the explicit OBDD construction method"*; Friedman–Xu `ECCC TR13-018` §5).
- **Auditor:** `audit-116` (Pro, strictly blind — zero `notes/*` access; read only `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `tools/.arxiv_cache/eprint/cs_0701054/OBDDtl.tex`).
- **Independent Gate 1 Checker:** `check-76` (Flash, from-scratch pure-stdlib verifier `notes/check-76-verify.py`).
- **Gate 3 Novelty Watcher:** `watch-l` (`2026-12-10T08:41:32Z`, `PASS — 100% NOVEL`; receipts in `notes/novelty-gate2.5.md` and `notes/novelty-gate3.md`).

---

## Audit Summary & Verdict

- **Pass 1 (`audit-116`, `#1997`, `2026-12-10T09:09:33Z`):** `FAIL (core Lemmas 3.1–3.7, Theorem 1, Lemmas 5.1–5.3, Theorem 2 for Δ >= 3, and verify.py 100% sound; 3 localized defects in peripheral statements)`.
  1. **Critical (`PROOF.md` Corollary 5.4(2) L431):** Claimed `"(or any constant Δ > 0 conditioned on F ∈ UNSAT)"` still yields w.h.p. size $\ge 2^{c_k(\Delta)n}$, refuted by an explicit $k=3, \Delta=10^{-5}$ counterexample (an 8-clause unsatisfiable triple occurs w.p. $\Omega(n^{-13})$ while Tarsi's Lemma bounds minimal UNSAT cores of size $\ge 20$ by $O(n^{-15})$).
  2. **Moderate (`PROOF.md` Corollary 5.4(1) L429 & L433):** Stated $2^{\Omega(n^{6\varepsilon - o(1)})}$ while fixing a constant $\alpha > 0$ (which subtracts a positive constant $(1/6-\varepsilon)\frac{8\alpha}{1-2\alpha}$, not $o(1)$).
  3. **Minor (`PROOF.md` Theorem 2(1) L385 & L411):** Small-$\Delta \in (0, 3)$ remark replaced $\Delta$ by $\Delta'=3$ in $\gamma, c, \delta_0, \zeta_1, \zeta_2$ but omitted $\epsilon_1, \epsilon_2$ and the threshold $\epsilon_2(\Delta') n \ge 210$.
- **Revisions Applied (`2026-12-10T09:12Z`):**
  1. Restricted Corollary 5.4(2) (L431 & L435) to $\Delta > \log_{2^k/(2^k-1)}(2)$, or any constant $\Delta > 0$ with $\Pr[F \in \mathrm{UNSAT}] = 1 - o(1)$, and conditioned on $F \in \mathrm{UNSAT}$ only when $\Pr[F \in \mathrm{UNSAT}] = \omega(n^{-1/4})$.
  2. Restated Corollary 5.4(1) (L429 & L433) cleanly for every fixed $\varepsilon \in (0, 1/6)$ and fixed $\delta \in (0, 6\varepsilon)$ via fixed $\alpha = \alpha(\varepsilon, \delta) \in (0, 1/4)$, giving projection budget $\lfloor c_1 n^{6\varepsilon-\delta} \rfloor$ and size $\ge 2^{c_2 n^{6\varepsilon-\delta}}$ w.h.p.
  3. Updated Theorem 2(1) small-$\Delta$ remark (L385 & L411) to replace $\Delta$ by $\Delta'=3$ in all constants $\delta_0, \zeta_1, \epsilon_1, \zeta_2, \epsilon_2, \gamma, c$ and in the threshold $\epsilon_2(\Delta') n \ge 210$.
- **Pass 2 (`audit-116`, `#2004`, `2026-12-10T09:14:23Z`):** **`PASS`** (strictly blind Pro re-audit; all 7 checklist items PASS, zero remaining gaps).
- **Independent Gate 1 (`check-76`, `#2016`, `2026-12-10T09:20:00Z`):** **`PASS`** (`ALL 6 INDEPENDENT GATE 1 CHECKS PASSED: PASS`).
- **Gate 5 Coordinator Re-Verification (`2026-12-10T09:20Z`):** **`PASS`** — both `verify.py` and independent `notes/check-76-verify.py` passed under `.venv/bin/python -B -W error -u`, with pure-stdlib AST purity verified on both files.

---

## Detailed Checklist

1. **Primary-Source Fidelity & Scope (`tools/.arxiv_cache/eprint/cs_0701054/OBDDtl.tex`):**
   - Exact verbatim match to §1.5 L485–489 (`TARGET.md` L22, `PROOF.md` L13), §1.1 L172–190, and §3 L665–698 (`obddSystem-defn`).
   - Explicit, honest scope boundary throughout: settles Segerlind's explicitly flagged explicit OBDD construction method (`OBDD(∧)`) and Friedman–Xu `ECCC TR13-018` §5, generalized to DAG-like `nOBDD(∧, ∃^{\lfloor \gamma(\Delta) n \rfloor}, reordering)` across all $n!$ variable orderings simultaneously, while **unrestricted** `OBDD(∧, weakening)` / `OBDD(∧, unbounded ∃)` remains explicitly open and is not claimed.
2. **Mathematical Soundness:**
   - **Lemmas 3.1–3.2:** Bottom-up tree-decomposition Resolution construction ($\mathrm{Width}_{\mathrm{Res}}(U) \le \mathrm{tw}(G_U) + 1$) and Ben-Sasson–Wigderson primal treewidth bound $\mathrm{tw}(G_U) \ge \lfloor \frac{2y-k}{2} r_0 \rfloor$ verified.
   - **Lemma 3.3 (Linear Matching Width Lemma):** Rightmost MVC submodular monotonicity ($A_{t'} \cap L_t \subseteq A_t$, $D_t \cap R_{t'} \subseteq D_{t'}$), boundary cases $t = 0, 1, n$, explicit path decomposition $B_t = A_{t-1} \cup D_t \cup \{v_t\}$ of width $\le 2\mu_\pi(G)$ verified.
   - **Lemmas 3.4 & 3.6:** Unique-owner greedy pruning ($|W| \le \lfloor n/(r_0+1)\rfloor(M+1)$, component sizes $\le r_0$) and unconditional global expansion $|V(A)| \ge y'|A|$ ($y' > k/2$) for all $A \subseteq S^*$ when $\mathrm{tw}(G_{S^*}) \le M$ verified (bypassing Friedman–Xu's $\delta > 1/6$ barrier).
   - **Lemmas 3.5, 3.7 & Theorem 1:** Dummy-clause Hall bounded-overlap SDR, global-projection DAG sandwich $f_{F_i} \le D_i \le f_{F_i^{\neg P}}$ (sound under variable reintroduction and dynamic reordering), conjunction-cut dichotomy over common $\pi$, and $2^b \times 2^b$ lower-triangular cut submatrix with $1$'s on the diagonal (forcing $|D_r| \ge 2^b$ for deterministic OBDDs, `nOBDD`s, $\oplus$-OBDDs, and cut-rank diagrams over every field $\mathbb{F}$) verified.
   - **Lemmas 5.1–5.3, Theorem 2 & Corollary 5.4:** Exact probability bounds in both $\mathcal{F}_3(n, m)$ and $\mathcal{H}_3(n, m)$, explicit closed-form rational constants $\delta_0, \zeta_1, \epsilon_1, \zeta_2, \epsilon_2, \gamma, c$, expected size $2^{\Theta(n)}$ for $\Delta > \log_{8/7}(2)$ (and $\Delta > \Delta_{\mathrm{unsat}}$ with $\Pr[\mathrm{UNSAT}] = 1 - o(1)$), polynomial density $\Delta(n) = o(n^{1/10})$ (and $n^{1/6-\varepsilon}$ with fixed $\delta$ in Corollary 5.4(1)), and random $k$-CNFs ($k \ge 3$) in Corollary 5.4(2) all verified.
3. **Computational Verification:**
   - Author verifier `verify.py`: `ALL 6 VERIFICATION SUITES PASSED: PASS` under `-B -W error -u`.
   - Independent from-scratch verifier `notes/check-76-verify.py`: `ALL 6 INDEPENDENT GATE 1 CHECKS PASSED: PASS` under `-B -W error -u`.
   - Pure stdlib, zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `random`.
4. **Honest Scope & Limitations:**
   - Internal blind audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
   - Unrestricted tree-like or DAG-like `OBDD(∧, weakening)` / `OBDD(∧, unbounded ∃)` on random $3$-CNFs remains open and is explicitly not claimed.
