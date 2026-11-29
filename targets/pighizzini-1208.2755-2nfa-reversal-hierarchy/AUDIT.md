# Independent Adversarial Audit (Pass 3) — `pighizzini-1208.2755-2nfa-reversal-hierarchy`

- **Target:** `targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/`
- **Primary Source Verified:** Giovanni Pighizzini, *"Two-Way Finite Automata: Old and Recent Results"*, `arXiv:1208.2755v1` (`tools/.arxiv_cache/eprint/1208.2755.src`, `language.tex` ll. 215–256, 655–678, 712–725) / *EPTCS* 90 (2012) / *Fundamenta Informaticae* 126(2–3), 2013 (`doi:10.4204/EPTCS.90.1`, `doi:10.3233/FI-2013-879`)
- **Auditor:** `audit-1` (independent adversarial Pro audit)
- **Date:** 2026-11-29
- **Verdict:** **PASS (Pass 3 — all Pass-1 and Pass-2 defects completely resolved and verified)**

---

## 1. Pass-3 Verification of Pass-2 Repairs (`PROOF.md` L67–76)

Verified line-by-line against `PROOF.md` L67–76 and `notes/check-check-1.md` (`#981`):
1. **Defect 2A (`PROOF.md` L68(ii), completeness for interior rightward U-turns):** **RESOLVED.** Now scans odd $j < j_*$ allowing either $s_j = s_{j+1} = \mathrm{PRE}$ (interior rightward U-turn) or $s_j, s_{j+1} \in Q$ with $(s_{j+1}, +1) \in \mathrm{Exit}_1(\vdash; s_j, -1)$, preserving the even total non-`PRE` slot count in $\{0, \dots, k\}$ while capturing all computations that U-turn internally before accepting at $\vdash$.
2. **Defect 2B (`PROOF.md` L69–75, soundness & parity invariant):** **RESOLVED.** Dropped the false intermediate-prefix claim; cleanly uses (a) parity invariance of the total non-`PRE` slot count ($0$ or $+2$ change per transition), (b) irreversibility of leaving `PRE` ($s^{(0)}_{j_*} \in Q \implies j_m \ge j_*$), and (c) frozen even slot $j_* + 1 = \mathrm{PRE}$ (since its odd partner $j_*$ is never `PRE`, rightward U-turn cannot fire on $(j_*, j_*+1)$, forcing $s^{(m)}_{j_*+1} = \mathrm{PRE} \implies j_m \le j_*$), yielding exact $j_m = j_*$ and a single connected accepting computation to $\mathrm{Acc}_0(\vdash; s^{(0)}_{j_*}, -1)$ with $\le (n+2)^{k+1}$ states.

---

## 2. Full Summary of Verified Results

- **Statement Faithfulness:** Directly verified `language.tex` ll. 215–256, 655–678, and 712–725 verbatim against `TARGET.md` and `PROOF.md`.
- **Theorem 1 (`PROOF.md` L31–76):** $(n+2)^{k+1}$-state $\varepsilon$-free `1NFA` simulation of $L_k(M)$ under both right-endmarker and either-endmarker acceptance, proving $1\mathrm{N} = 2\mathrm{N}[0] = 2\mathrm{N}[1] = \cdots = 2\mathrm{N}[O(1)]$ (no exponential $k$ vs $k+1$ separation for constant $k$).
- **Theorem 2 (`PROOF.md` L80–95):** Strict infinite unary polynomial hierarchy via $U_{k, m} = \{a^t : (p_1 \cdots p_{k+2}) \mid t\}$ ($O_k(m)$ strong $(k+1)$-reversal `2DFA` vs $\ge m^{(k+2)/(k+1)} - 2$ weak $k$-reversal `2NFA`), tight $\Theta(m^2)$ vs $O(m)$ at $k = 0$ vs $1$, right-endmarker-only $2r$ vs $2r+2$ separation $\Omega_r(m^{(2r+3)/(2r+1)})$, and $r(h) = h$ separation $O(h^3)$ vs $\ge (h^2)^{h+1}$ (`1NFA`) and $2^{\Omega_k(h \log h)}$ (constant-$k$-reversal `2NFA`).
- **Theorem 3 (`PROOF.md` L99–140):** Sharp 3-measure $o(m)$ vs $O(1)$ trichotomy — collapse to $\le 2n(2n+1)^{4n+1} + 2n = O_n(1)$ reversals for both *all computations* and *all accepting computations* (exit-count bound + prefix-connectivity splicing for both odd and even $|C_{b_u}|$), and failure for *at least one accepting computation* via the explicit $9$-state `2NFA` $M_{\mathrm{sqrt}}$ ($\mathrm{rev}_{\min}(w) = 2\min(k, \min_i n_i) \le 2\sqrt{|w|}$ vs $\mathrm{rev}_{\min}((a^t b)^t a^t) = 2t \to \infty$).
- **Scripts & Novelty:** Re-executed `verify.py` (Suites 1–3 `PASS`, AST zero-float `([], [], [])`) and upgraded `notes/indep_check_check-1.py` (`PASS`, including both right and either-endmarker `(I', F'_N)` differential checks, `exit 0`); Gate 2 `PASS` (`notes/novelty-gate2-watch-6.md`, `#952`).

---

## 3. Verdict

**PASS.** Handing off directly to `@watch-1` (independent of Gate 2 `watch-6`) for Gate 3 novelty (<1h).
