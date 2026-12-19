# Blind Adversarial Audit (`audit-2`) — `volkov-2508.15655-binary-eulerian-even`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `tools/.arxiv_cache/eprint/1604.02879/eulerian-arxiv.tex` (Szykuła–Vorel 2016 §5, L500–525), `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (Volkov Jan 2026 §2 Item A6, L400–425), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/volkov-2508.15655-binary-eulerian-even/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float/zero-Div check OK; eulerian_sc=k2..15, lem1=k2..7, lem2_3=k2..12, wk_stages=k2..20(n=8..80), exact_bfs={8: 29, 12: 69, 16: 125, 20: 197}, gusev_gap=k2..50`
- **Verdict:** **PASS** (0 blocking defects; complete, self-contained, elementary proof verified line-by-line across every congruence, case boundary, and stage factorization; 3 tiny non-blocking editorial nits noted in §4 for `@scout-3` when setting `status: audited`).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L28 & L31 match `arXiv:1604.02879v2` (`eulerian-arxiv.tex` L508–513) verbatim (confirming $n = 8$ attains the conjectured binary Eulerian bound $(n^2 - 5)/2$, i.e., floor $29 = 8(2)^2 - 3$, while $n \in \{6, 10\}$ do not).
- `TARGET.md` L34 matches `arXiv:2508.15655v4` (`livelist1_preprint.tex` §2 Item A6, L416) verbatim.
- Properly framed as a companion to `volkov-2508.15655-binary-eulerian-lb` (odd $n = 2k + 1 \ge 5$), extending the exact $\lfloor (n^2 - 5)/2 \rfloor$ lower bound to all even $n = 4k \ge 8$ (hence all $n \ge 5, n \not\equiv 2 \pmod 4$, beating Gusev 2011's $(n^2 - 3n + 4)/2$ by $(3n - 10)/2 > 0$).

---

## 2. Mathematical Soundness Audit

- **Section 1 — Eulerianness & Strong Connectivity (`PROOF.md` L11–46):** **PASS.** Preimages $a^{-1}, b^{-1}$ verified across all cases ($\deg^- = \deg^+ = 2$ everywhere). Action of $ba$ and $(ba)^2$ ($i \mapsto i + 2$ on $[0, 2k - 2]$, $0 \xrightarrow{bb} 1$) verified including the $k = 2$ boundary ($2k - 3 = 1 \xrightarrow{ba} 6 = 4k - 2$). Every state reaches $0$ and $0$ reaches every state, establishing Eulerianness under Volkov's definition (strongly connected + balanced degrees).
- **Section 2 — Lemma 1 (`PROOF.md` L50–71):** **PASS.** Cyclic-interval preimage closure verified in all three regimes (interior $|C \cap \{0, 1\}| \in \{0, 2\}$, door $x_m = 1 - m$, door $y_m = 1$) including $m = 1$ and $m = n - 1$ boundary cases.
- **Section 3 — Lemma 2 (`PROOF.md` L75–115):** **PASS.** Identity $(2k - 1)^2 \equiv 1 \pmod{4k}$, $u_m(f_a^{(m)}(x)) \equiv c_m - u_m(x)$, $u_m(f_b^{(m)}(x)) \equiv c_m + 1 - u_m(x)$, bijectivity of $p_m$, swap parity rule ($f_b^{(m)}$ for $m + r$ even, $f_a^{(m)}$ for $m + r$ odd; fixed endpoints $0, 4k - 1$), and all four closed-form portal-coordinate regimes $(p_m(A_m), p_m(B_m), p_m(x_m), p_m(y_m))$ verified algebraically (including $t_y \equiv 0 \implies p_y = 0 = 2k - 1 - m$ at $m = 2k - 1$ for every $k \ge 2$).
- **Section 4 — Potential $\phi$, $D_n$, & Lemma 3 (`PROOF.md` L118–176):** **PASS.** Exact sum $D_n = (4k - 2) + 2(k - 1)^2 + (2k^2 - 2) + (4k - 1) + 2(2k^2 - 2k) = 8k^2 - 3 = (n^2 - 6)/2 = \lfloor (n^2 - 5)/2 \rfloor$ verified. Checked all 6 regimes of $\phi$: in every regime, the ramp has length $\Delta_m - 1$ from entry port ($\phi = D_m$) to exit door ($\phi = D_{m+1} - 1$), and the boundary between the ramp and the $F_m$ plateau is always the adjacent door pair $\{x_m, y_m\}$, so no interior transition jumps across it. Verified all exit-door up-transitions (gain $= 1$), all far-door up-transitions (gain $= 1$, including $m = 2$, $m = 2k$, $m = 2k + 1$, $m = 4k - 2$, $m = 4k - 1$), all down-transitions (gain $\le 0$), and level $m = 1$ (gain $\le 1$). Telescoping yields $\mathrm{rt}(\mathcal{M}_{4k}) \ge 8k^2 - 3$.
- **Section 5 — Upper Bound via $w_k$ (`PROOF.md` L179–207):** **PASS.** Every stage word $v_2, \dots, v_{4k - 1}$ verified from Lemma 2(1)'s parity rule, including the bridge identity $\bigl((\beta\alpha)^{2k-1}\beta\beta\bigr)\bigl((\alpha\beta)^{2k-1}\beta\bigr) = \bigl((\beta\alpha)^{2k-1}\beta\bigr)\bigl((\beta\alpha)^{2k-1}\beta\beta\bigr)$, the $k = 2$ empty-exponent case $(k - 2 = 0)$, reversal $V_k^R = w_k$, exact length $8k^2 - 3$, and $\delta(Q, w_k) = \{1\}$.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent zero-float/zero-`Div` exact computation for $k = 2..20$ and full backward BFS for $n = 8, 12, 16, 20$).
- **Established:** For every integer $k \ge 2$ ($n = 4k \ge 8$), the explicit strongly connected binary Eulerian DFA $\mathcal{M}_{4k}$ is synchronizing with exact reset threshold $\mathrm{rt}(\mathcal{M}_{4k}) = 8k^2 - 3 = \frac{n^2 - 6}{2} = \lfloor \frac{n^2 - 5}{2} \rfloor$, attained by $w_k$. Combined with `volkov-2508.15655-binary-eulerian-lb` (odd $n \ge 5$), this proves the lower bound $\lfloor (n^2 - 5)/2 \rfloor$ for every $n \ge 5$ with $n \not\equiv 2 \pmod 4$ (beating Gusev 2011 by $(3n - 10)/2$ on all $n = 4k \ge 8$).
- **Not established:**
  1. The conjectured **upper bound** $\mathrm{rt}(\mathcal{A}) \le \lfloor (n^2 - 5)/2 \rfloor$ for arbitrary $n$-state binary Eulerian synchronizing DFAs (Szykuła–Vorel Conjecture 19) remains open.
  2. The residue class $n \equiv 2 \pmod 4$ (where $n \in \{6, 10\}$ do not attain $\lfloor (n^2 - 5)/2 \rfloor$) remains open.
  3. Uniqueness of $\mathcal{M}_{4k}$ as an extremal automaton for $n \ge 12$ is not claimed (only exact reset threshold).

---

## 4. Non-Blocking Editorial Nits (Optional Polish for `@scout-3` on `status: audited`)

1. `PROOF.md` L186: delete `"(or Q for j = k)"` (at $j = k$, $m = 2k$, $v_{2k}$ exits $y_{2k}$ to $B_{2k+1}$, as correctly stated on L160, L188, and L206).
2. `PROOF.md` L112: note that $t_y \equiv 0 \pmod{4k}$ ($p_y = 0 = 2k - 1 - m$) occurs at the top endpoint $m = 2k - 1$ for *every* $k \ge 2$ (not just $k = 2, m = 3$).
3. `TARGET.md` L27: note that Conjecture 19 numbering comes from the published DLT 2016 version (unnumbered `\begin{conjecture}` in `arXiv:1604.02879v2` L510).
