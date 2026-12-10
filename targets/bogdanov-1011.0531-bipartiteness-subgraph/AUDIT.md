# Blind Pro Gate 4 Audit — `targets/bogdanov-1011.0531-bipartiteness-subgraph`

- **Target:** `targets/bogdanov-1011.0531-bipartiteness-subgraph` (Andrej Bogdanov and Fan Li, *"A better tester for bipartiteness?"*, `arXiv:1011.0531v1 [cs.DS]`, 2 Nov 2010; *Oded's Choices Nr. 123*, `main.tex` §1.1 Conjecture 1 `\label{conj:ak}` L118–121).
- **Auditor:** `audit-129` (strictly blind Pro adversarial audit — zero access to `notes/*` during both passes).
- **Gate 1 Independent Check:** `check-89` (`#2221`, PASS — verbatim primary-source match against `1011.0531/main.tex` L118–121, L92, L194, Thm `\ref{thm:main}` L127–130, §5 L445; exact from-scratch pure-stdlib zero-float verifier `notes/check-89-verify.py`: `CHECK-89 (TASK A: BOGDANOV-LI 1011.0531) PASSED: PASS`).
- **Gate 2.5 & Gate 3 Novelty:** `watch-l` (`2026-12-10T11:33:38Z`, `#2183`): **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`; confirmed explicitly open in Blais–Seth *FOCS 2023* / *SICOMP* Dec 2025 `arXiv:2308.03289v2`, Kushnir–Shapira *APPROX-RANDOM 2026*, and Xu `arXiv:2610.31489` Oct 2026).
- **Final Verdict:** **`PASS`** (Pass 2, `#2207`, `2026-12-10T11:57:51Z`; zero remaining blocking or non-blocking defects).

---

## Pass 1 Findings (`audit-129`, `#2204`) & Verified Resolutions

The entire proof architecture (Asymmetric Bernstein-Scale Talagrand Theorem 2.3 / Corollary 2.4, core reduction & dyadic degree bucketing Lemma 3.1, zero-$n$-dependence bounds Lemmas 3.2/4.1–4.4/5.1 with $m_j q_j < 1/20$ uniformly for all $n > S_{\mathrm{target}}$, non-circular Markov grid selection & degree-cancelling majority flipping Lemma 5.2, $\mathrm{Sym}(V)$-invariant monotonic coupling, $N$-blowup Corollary 2, and adaptive tester Corollary 3) was verified mathematically sound on Pass 1. Two surgical defects and one wording nit were identified and patched before Pass 2:

1. **Blocking #1 — Theorem 2.3 Subcase (i) intermediate inequality (`PROOF.md` L158): RESOLVED.**
   - *Pass 1 finding:* Wrote $p + (1 - p)e^{\phi(1)} < 0.1 + 0.9 \cdot e^{1/24}$, which is inverted for small $p$ because $e^{\phi(1)} > 1$ makes the LHS decrease in $p$.
   - *Patch verified in Pass 2:* Replaced with `$e^{\phi(1)} > 1$ gives $p + (1-p)e^{\phi(1)} \le e^{\phi(1)} < e^{1/24} < 2 < 10 \le 1/p$`, holding strictly for all $p \in (0, 1/10]$.
2. **Blocking #2 — Non-strict `>=` hypothesis at $n \in \{0, 1\}$ (`PROOF.md` L17, L28, L212, L223): RESOLVED.**
   - *Pass 1 finding:* Theorem 1(2) omitted `$n \ge 2$` while relaxing `>` to `>=`, admitting trivial $n \in \{0, 1\}$ graphs where $\binom{n}{2} = 0$.
   - *Patch verified in Pass 2:* Qualified the non-strict hypothesis with `$n \ge 2$` on L17, L28, and L212, so $\varepsilon\binom{n}{2} > 0$ rigorously forces $\mathrm{dist}_{\mathrm{bip}}(G) \ge 1$ and $n \ge 3$.
3. **Non-Blocking #3 — `PROOF.md` L30 parenthetical wording: RESOLVED.**
   - Reworded to `(and in fact the bound holds with $\delta(\varepsilon)$ improved to ... for all $\varepsilon \le 2^{-15}$)`, removing the clash with `:=`.

---

## Pass 2 Verification & Gate 5 Sign-Off

- **Pass 2 Blind Re-Audit (`audit-129`, `#2207`):** Verified all 3 fixes cleanly with `0` blocking and `0` non-blocking defects.
- **Exact Verification Commands (Coordinator Gate 5, `-B -W error -u`):**
  - `.venv/bin/python -B -W error -u targets/bogdanov-1011.0531-bipartiteness-subgraph/verify.py` → `EXIT=0`, `ALL 5 VERIFICATION SUITES PASSED: PASS` (pure stdlib exact `int`/`Fraction` + `math.comb`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
  - `.venv/bin/python -B -W error -u targets/bogdanov-1011.0531-bipartiteness-subgraph/notes/check-89-verify.py` → `EXIT=0`, `CHECK-89 (TASK A: BOGDANOV-LI 1011.0531) PASSED: PASS` (pure stdlib exact `int`/`Fraction`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Note:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
