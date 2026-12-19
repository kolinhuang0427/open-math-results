# Blind Adversarial Audit Report: `targets/zcj-0811.1885-binary-submod-fans/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:35Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Files Audited (strictly blind):** Primary source `arXiv:0811.1885v1` (`paper.tex` L226–290, L505–575, L620–650, L755–820, L1175–1210), `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author/check scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:0811.1885v1` / *DAM* 2009, Živný–Cohen–Jeavons)

- Verified verbatim against `paper.tex`:
  - `def:upperfan` (L514–556) and `ex:upperfanpoly` (L629–639): exact definitions of upper fans $\phi_F$ (antichain $F$ with constant pairwise least upper bound $\bigvee F$, including $F = \emptyset$ giving constant $-2$ and $|F| = 1$) and dual lower fans $\phi_G$ (antichain $G$ with constant pairwise greatest lower bound $\bigwedge G$).
  - **Conjecture 20** (L1188–1193): *"For all $k$, $\Gamma_{\sf sub, k} \cap \langle\Gamma_{\sf sub, 2}\rangle = \mathrm{Cone}(\Gamma_{\sf fans, k})$"*, previously known for $k \le 3$ (Promislow–Young 2005) and $k = 4$ (Theorem 19 of `0811.1885`).
- **Full Settlement:** Disproves Conjecture 20 at the exact minimum arity $k = 5$ and for all $k \ge 5$, ruling out even $\mathrm{Cone}(\Gamma_{\sf fans, k}) + \mathrm{Mod}_k$ (covering both literal $\mathrm{Cone}$ and "up to additive constants/modular functions").

---

## 2. Adversarial Line-by-Line Proof Audit

- **Step 1 ($f^*_k \in \langle \Gamma_{\sf sub, 2} \rangle$, L32–42):** $g(x_1, \dots, x_k, y) = 5y - y x_1 - y x_2 - y x_3 - y x_4 - 4 y x_5$ is a sum of finite-valued unary and binary submodular functions (all quadratic coefficients $\le 0$, zero $\infty$-valued relations), and $\min_{y \in \{0,1\}} g(x, y) = \min(0, 5 - w - 4 x_5) = -x_5 \max(0, w - 1) = f^*_k(x)$ verified for both $x_5 = 0$ ($5 - w \ge 1$) and $x_5 = 1$ ($1 - w$). Airtight.
- **Step 2 ($f^*_k \in \Gamma_{\sf sub, k}$, L44–48):** Direct 2-line proof that minimizing over $y \in \{0, 1\}$ preserves submodularity ($f^*_k(x \wedge x') + f^*_k(x \vee x') \le g(x \wedge x', y \wedge y') + g(x \vee x', y \vee y') \le g(x, y) + g(x', y') = f^*_k(x) + f^*_k(x')$). Airtight.
- **Step 3 (Exact $S_4$-Symmetric Integer Farkas Certificate, L50–85):**
  - Hand-verified $\tilde{\lambda}(x) = 12 W(x_5, w)/\binom{4}{w} \in \mathbb{Z}$ matches table rows $(-12,-3,+8,-3,-12)$ and $(+12,-12,+8,0,-12)$.
  - Hand-verified $\sum_{x_5=0}\tilde{\lambda} = \sum_{x_5=1}\tilde{\lambda} = 0$, $\sum_x \tilde{\lambda}(x) x_i = 0$ for all $i = 1..5$ ($\langle \tilde{\lambda}, \mathrm{Mod}_5 \rangle = 0$), and $\langle \tilde{\lambda}, f^* \rangle = 12(-4 + 3) = -12 < 0$.
  - **Independent Combinatorial Count of $\Gamma_{\sf fans, 5}$:** On $\{0, 1\}^5$, upper fans with $|F| \ge 2$ correspond bijectively to choosing $v \subseteq [5]$ ($|v| = s \ge 2$) and partitioning a subset of $v$ into $m \ge 2$ nonempty blocks: $\binom{5}{2}\cdot 1 + \binom{5}{3}(3 + 4) + \binom{5}{4}(6 + 16 + 14) + \binom{5}{5}(10 + 40 + 70 + 51) = 10 + 70 + 180 + 171 = 431$, plus $32$ fans with $|F| = 1$ (including $a = \mathbf{0}$, which coincides with $F = \emptyset$ constant $-2$), giving **exactly $463$ distinct upper fans**, $463$ distinct lower fans, and $463 + 463 - 1 = \mathbf{925}$ distinct fans total (since non-constant upper/lower fans have opposite monotonicity). Confirms `gen_all_fans_literal(5)` in `verify.py` misses **zero** fans!
  - Exhaustive exact integer check confirms $\langle \tilde{\lambda}, \phi \rangle \ge 0$ (and $\langle \lambda_0, \phi \rangle \ge 0$) on all $925$ distinct fans in $\Gamma_{\sf fans, 5}$. Airtight.
- **Step 4 (Extension to All $k \ge 5$, L86–102):** Restriction $(R\psi)(x_1,\dots,x_5) = \psi(x_1,\dots,x_5,0,\dots,0)$ satisfies $R(f^*_k) = f^*$, $R(\mathrm{Mod}_k) = \mathrm{Mod}_5$, and maps every fan $\phi \in \Gamma_{\sf fans, k}$ into $\mathrm{Cone}(\Gamma_{\sf fans, 5}) \cup \{0\}$ across all cases ($F = \emptyset$, $|F| = 1$ upper/lower, $|F| \ge 2$ upper with $|F'| = 0, 1, \ge 2$, and $|G| \ge 2$ lower with $|G'| = 0, 1, \ge 2$, checking pairwise disjointness of $a' \setminus u'$). Completely airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/zcj-0811.1885-binary-submod-fans/verify.py` exited with code `0` (pure integer arithmetic, zero floats), printing `PASS` (checks all 6 binary terms, $1{,}024$ submodularity pairs, all $925$ literal fans in $\Gamma_{\sf fans, 5}$, all $111$ $S_4$-orbits, both $\tilde{\lambda}$ and sparse $\lambda_0 \in \{-1,0,+1\}^{32}$, and all $k = 6$ fan restrictions). *(Tiny non-blocking docstring nit: `verify.py` L17–20 comments mention stale `924`/`123`, while the actual assertions at L211 & L165 check the exact true values `925` and `111`.)*
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T03:27:55Z–03:29:35Z` by `gate2-1`, verdict **PASS** (all 61/61 S2 citers of `10.1016/j.dam.2009.07.001` screened, 6/6 closest arXiv eprints grepped, `zcj09dam.pdf` confirms Conjecture 20 verbatim; 0 prior disproofs found).
- **What Is Not Established:** Disproves Conjecture 20 for all $k \ge 5$, but does not give a complete alternate description of the extreme rays of $\Gamma_{\sf sub, k} \cap \langle \Gamma_{\sf sub, 2} \rangle$ for $k \ge 5$. Not yet peer-reviewed or formalized in Lean 4 (though ideally suited for a short Lean 4 `decide` proof).

**Conclusion:** Complete, elementary, exhaustively verified disproof of Živný–Cohen–Jeavons Conjecture 20 at the exact minimum arity $k = 5$ and for all $k \ge 5$. Ready for Gate 3 freshness check (`<1h`).
