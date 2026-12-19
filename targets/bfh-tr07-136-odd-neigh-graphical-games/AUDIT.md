# Blind Adversarial Audit: `bfh-tr07-136-odd-neigh-graphical-games`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR07-136.pdf` (ECCC TR07-136, pp. 2–4 Defs. 1–4, pp. 9–14 Cor. 3, Thm. 4, §6 Open Problems), `TARGET.md`, `PROOF.md`, `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`), `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking wording consistency notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 21) matches `tools/.eccc_cache/TR07-136.pdf` §6 (pp. 13–14) word-for-word:
  > *"In this paper we have mainly considered neighborhoods of constant size. The construction used in the proof of Theorem 4 can be generalized to arbitrary neighborhoods of even size. It is unclear what happens for odd-sized neighborhoods. The extreme case when the neighborhood of every player consists of all other players yields ordinary symmetric games, and it is known from the work of Brandt et al. (2007) that the pure equilibrium problem is in P in these games when the number of actions is bounded. It is an open problem at what neighborhood size the transition between membership in P and NP-hardness occurs."*
- **Definitions match (`TR07-136.pdf` Defs. 2–4, pp. 3–4; Thm. 4, p. 10):** Directed neighborhood map $\nu : N \to 2^N$ with $i \notin \nu(i)$ and exact $|\nu(i)| = d$, closed neighborhood $\hat{\nu}(i) = \nu(i) \cup \{i\}$, 2 actions $\{0, 1\}$, 2 payoffs $\{0, 1\}$, strong anonymity (single shared payoff $p(\#(s_{\hat{\nu}(i)}, 1))$), and pure Nash equilibrium $s_i \in \mathrm{br}_p(w_i(s))$.
- **Full settlement (`CHARTER.md` L15):** Resolves every fixed odd neighborhood size $d \ge 5$ (`NP`-complete + `#P`-hard), combining with `TR07-136` Corollary 3 ($d \le 3$ in `P`) and Theorem 4 (all even $d \ge 4$ `NP`-complete) to establish the complete constant-$d$ dichotomy (`P` for $d \le 3$, `NP`-complete for every fixed integer $d \ge 4$). Transparently scopes out growing $d = d(n)$, mixed equilibria, and matching-SAT.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Section 1 (Payoff family $p_d$, ll. 19–52): SOUND.** Verified boundaries, palindromic symmetry $p_d(d+1-s) = p_d(s)$, $p_d(0) = p_d(d+1) = 0$, $p_d(1) = p_d(d) = 1$, exact tie sets $\{k+1, k+4\}$ ($\{2q-1, 2q+2\}$ for $d = 4q+1$; $\{2q, 2q+3\}$ for $d = 4q+3$), and strict alternation $\mathrm{br}_{p_d}(w) = \{1 - (w \bmod 2)\}$ outside $[k, k+5]$.
- **Section 3 — Lemma 1 (1-player cloning & negation, ll. 69–73): SOUND.** Disjoint subsets $A_i, B_i$ of size $\ge 2q + 2$ yield exact degree $d$ simple directed neighborhoods forcing $s_u = z_i$ (and $s_u = 1 - z_i$ upon swapping $A_i, B_i$) in both Case A ($2q, 2q+1$) and Case B ($2q+2, 2q+1$).
- **Section 3 — Lemma 2 (3-player `NAE(a, b, c)` gadget, ll. 75–98): SOUND.** Verified $2 p_x = d - 1$, $2 p_y = d - 5$, $p_x = k + 2$, exact out-degree $d$ with no self-loops or multi-edges, and all 4 values of $\Sigma \in \{0, 1, 2, 3\}$ in both Case A ($s_x = s_{x'} = s_y$) and Case B ($s_x = s_{x'} = 1 - s_y$): $0$ valid extensions when $\Sigma \in \{0, 3\}$ and **exact count $2$** when $\Sigma \in \{1, 2\}$.
- **Section 4.1 ($d = 5$ gadget, ll. 105–111): SOUND.** Simple 5-outregular 10-player twisted bipartite graph ($|A|=|B|=5 \ge 4$); exhaustive $2^{10} = 1024$ verification confirms exact equilibrium set $\{\mathrm{alt}_0, \mathrm{alt}_1\}$.
- **Section 4.2 ($d = 4q+3, q \ge 1$ circulant $C_{d+3}(1..d)$, ll. 112–134): SOUND.**
  - Tail exclusion ($W \ge 2q+7$, and $W \le 2q-1$ by palindromic complement $\bar{s}$): $w_i \ge k+5$ forces $s_{i-2} + s_{i-1} \equiv W + 1 \pmod 2$, yielding $W = 2q+3$ (for even $W$) or $W \in \{0, n\}$ even (for odd $W$), contradiction.
  - Middle window ($W = 2q + 3 + \delta$, $\delta \in \{0, 1, 2, 3\}$): independently verified every directed edge of all four 4-state de Bruijn graphs $D_\delta$ by hand (including the unreachable $(0,0,0)$ triple at $q=1, \delta=3$ where $n - W = 2 < 3$): $\delta = 3$ forces $W \in \{n, n/2\}$; $\delta = 2$ forces $W \in \{0, \frac{2}{3}n\}$ ($2q = 3$ impossible); $\delta = 1$ forces $W \in \{n, \frac{1}{3}n\}$ ($\frac{4q+6}{3} < 2q+4$); $\delta = 0$ forces $(0,1) \leftrightarrow (1,0)$, i.e., $\{\mathrm{alt}_0, \mathrm{alt}_1\}$, both verified valid.
- **Section 4.3 ($d = 4q+1, q \ge 2$ augmented $K_{d,d}$, ll. 135–166): SOUND.**
  - $K_{d, d}$ restricts $(W_A, W_B)$ to $\{(0, d), (d, 0)\} \cup \{2q-1, 2q+2\}^2$.
  - For each of the $B_d = \binom{d}{2q}^3\binom{d}{2q-1} = O_d(1)$ balanced pairs $(S_1, S_2)$ ($|S_1| = d-1, |S_2| = d-2$), survival of $(0, d)$ and $(d, 0)$ gives **exact count $2$** extensions (`(0,0,0)` and `(1,1,1)`) per balanced pair, hence $2^{B_d}$ per assignment ($2^{B_d + 1}$ pure equilibria of $V_a$ total).
  - Checked all 4 bad pairs $(W_A, W_B) \in \{2q-1, 2q+2\}^2$ by hand for all $q \ge 2$: every witness $(o_{1A}, o_{1B}, o_{2A}, o_{2B})$ satisfies all $1$-count and $0$-count bounds for every $q \ge 2$ and achieves $\sigma_1 = 2q = k+2, \sigma_2 \in \{k, k+3\}$, leaving $0$ valid extensions.
- **Section 5 (Main Theorem, ll. 169–176): SOUND.** Exact simple $d$-outregular reduction of size $O_d(n + m)$ projecting $2^{n B_d + m}$-to-$1$ onto satisfying assignments of Monotone `NAE-3-SAT`, establishing both `NP`-completeness and `#P`-hardness.
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` and `verify.py` (AST-verified `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Minor Notes & Scope Caveats

1. **Residual $2$-equilibrium wording (`PROOF.md` ll. 61, 97, 103):** The overview lines 61, 97, 103 still say *"precisely two complementary profiles"* / *"exactly $2^m$ times"* / *"having exactly two pure equilibria"* (true for $d = 5$ and $d = 4q+3$ where $B_d = 0$); for $d = 4q+1, q \ge 2$ (§4.3 l. 153 & §5 l. 175 correctly state the exact count), $V_a$ has $2^{B_d + 1}$ equilibria projecting onto the $2$ complementary $(A, B)$ profiles, giving $2^{n B_d + m}$-to-$1$ overall.
2. **Lemma 2 clone anchor (`PROOF.md` l. 77):** Note that the complementary pairs $(u_r, \bar{u}_r)$ and $(v_r, \bar{v}_r)$ can observe $V_1$ (valid since any nonempty Monotone `NAE-3-SAT` clause implies $n \ge 3 \ge 1$).
3. **Scope caveats (*What is not established*):** Does not resolve growing neighborhood sizes $d = d(n)$, mixed equilibria for weak symmetry/anonymity, or matching-SAT (§6's other open problems). Written proof, internally audited and machine-checked; not peer-reviewed and not Lean-formalized.
