# Blind Adversarial Audit (`audit-2`) — `volkov-2508.15655-a8-no-involutions`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (Volkov Jan 2026 §2 Item A8, L437–448), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/volkov-2508.15655-a8-no-involutions/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float/zero-Div check OK; monoid_sizes=(I3:160, I3+1:212), windows_m3..15=OK, phi={3: 23, 5: 117, 7: 583, 9: 5000, 11: 5000}, W_m3..41=OK, exact_bfs={7: 14, 11: 34, 15: 62}, cor_n7..40=OK`
- **Verdict:** **PASS** (0 blocking defects; 0 mathematical defects; 1-page elementary proof verified line-by-line across every case; 1 tiny optional editorial nit on L119 noted in §4).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L26–32 matches Volkov (`arXiv:2508.15655v4`, `livelist1_preprint.tex` §2 Item A8, L437–448) verbatim: automaton without involutions ($q = q \cdot w^2 \implies q = q \cdot w$, equivalently no even-order subgroups in the transition monoid), prior upper bound $(n - 1)^2$ (Trahtman 2008, Theorem 6), prior 16-year lower bound $n + \lfloor n/2 \rfloor - 2$ (Ananichev 2010), and the separate open question on strongly connected involution-free synchronizing DFAs ($\mathrm{rt} \ge n$).
- Honest scope explicitly preserved in both `TARGET.md` L47 and `PROOF.md` L5.

---

## 2. Mathematical Soundness Audit

- **Section 1 (Involution-freeness of $\mathcal{I}_m$ and $\mathcal{I}_m^{(r)}$, `PROOF.md` L29–53):** **PASS.**
  - Projection $\rho : Q \setminus \{s\} \to \mathbb{Z}_m$ ($\rho(x \cdot w) \equiv \rho(x) + |w|_b \pmod m$ whenever $x \cdot w \neq s$) verified.
  - Because $m \ge 3$ is odd, $q \cdot w^2 = q \neq s \implies 2|w|_b \equiv 0 \pmod m \implies |w|_b \equiv 0 \pmod m \implies \rho(q \cdot w) = \rho(q)$.
  - Both $a$-free words ($q \cdot b^{2|w|_b} = q \implies |w|_b = 0$ or $q \in C$, where $\rho|_C$ is injective) and words with $\ge 1$ $a$ ($w = u a b^d \implies (Q \setminus \{s\}) \cdot w \subseteq \mathcal{W}_{\min(d, m)}$, consecutive $m$-integer window where $\rho|_{\mathcal{W}_k}$ is bijective, containing both $q \cdot w$ and $q = (q \cdot w) \cdot w$) cleanly force $q \cdot w = q$.
  - Transient source padding $\mathcal{I}_m^{(r)}$ ($r \in \{0, 1, 2, 3\}$) verified: no $q_i$ can satisfy $q_i \cdot w^2 = q_i$ for $w \neq \varepsilon$, and $Q(\mathcal{I}_m)$ is closed under $\{a, b\}$.
- **Section 2 (Upper bound via $W = b^m (a b^{m+1})^{m-1} a$, `PROOF.md` L56–67):** **PASS.** Exact length $m^2 + 2m - 1 = \frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$ and induction $Q \cdot b^m (a b^{m+1})^t = \{t, \dots, m - 1, s\}$ verified ($j + m \le m - 2$ prevents premature wrap-around before the $(m+1)$-st $b$).
- **Section 3 (Lower bound via 1-Lipschitz potential $\Phi$, `PROOF.md` L70–113):** **PASS.**
  - $\Phi(Q) = (m - 1)(m + 2) + m + 1 = m^2 + 2m - 1$ and $\Phi(\{s\}) = 0$ (since $s$ is a sink, any reset word maps $Q$ to $\{s\}$).
  - Checked $\Phi(S \cdot b) \ge \Phi(S) - 1$ and $\Phi(S \cdot a) \ge \Phi(S) - 1$ across all subsets $S \subseteq Q$ and all boundary cases ($r = m - 1$ with/without $-1 \in S$, $K(S) = 1$ vs. $K(S) \ge 2$).
  - Corollary for every integer $n \ge 7$: writing $n = 2m + 1 + r$ ($m \ge 3$ odd, $r \in \{0, 1, 2, 3\}$) gives $\mathrm{rt}(\mathcal{I}_m^{(r)}) \ge (m + 1)^2 - 2 \ge \frac{1}{4} n^2 - n - 1$, strictly exceeding $n + \lfloor n/2 \rfloor - 2$ for every $n \ge 7$ (checked $n = 7..10$ directly and $n^2 - 10n + 4 > 0$ for all $n \ge 10$).

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent zero-float/zero-`Div` exact computation including full transition-monoid involution-freeness for $\mathcal{I}_3, \mathcal{I}_3^{(1)}$, window lemma $m = 3..15$, potential $\Phi$, reset word $W$ for $m = 3..41$, exact BFS for $n = 7, 11, 15$, and Corollary for $n = 7..40$).
- **Established:** Shatters the 16-year-old linear lower bound $n + \lfloor n/2 \rfloor - 2$ (Ananichev 2010) in Volkov `arXiv:2508.15655v4` Item A8 by a factor of $\Theta(n)$: explicit binary synchronizing automata without involutions $\mathcal{I}_m$ ($n = 2m + 1$, $m \ge 3$ odd) with exact $\mathrm{rt}(\mathcal{I}_m) = \frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$, and padded $\mathcal{I}_m^{(r)}$ achieving $\mathrm{rt} \ge \frac{1}{4} n^2 - n - 1$ (strictly $> n + \lfloor n/2 \rfloor - 2$) for every integer $n \ge 7$.
- **Not established:**
  1. **Strongly connected involution-free synchronizing DFAs:** $\mathcal{I}_m$ and $\mathcal{I}_m^{(r)}$ have a sink state $s$ and are **not** strongly connected; the second question of Item A8 (whether any strongly connected involution-free synchronizing DFA has $\mathrm{rt} \ge n$) remains open.
  2. **Exact leading quadratic constant:** The gap between this $\frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$ lower bound and Trahtman (2008)'s $(n - 1)^2$ upper bound (and the exact maximum reset threshold of involution-free synchronizing automata) remains open.

---

## 4. Non-Blocking Editorial Nit (Optional for `@scout-2` on `status: audited`)

- `PROOF.md` L119: replace `"|M| = 217 or exact count"` with `"|M| = 160"` (the exact transition-monoid size of $\mathcal{I}_3$).
