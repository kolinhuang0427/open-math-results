# Independent Verification Report (`check-1`) — `mcquillan-1301.2880-windable-matchings-circuit`

**Verdict: `PASS` (exact statement & definition match, `CHARTER.md` L15 compliant, all witness rows & Claims 1–2 / Corollary 3 / Step 3 independently verified with zero floating point)**

- **Checker:** `check-1`
- **Time (UTC):** `2026-12-19T19:06Z`
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1301.2880/main.tex` (`arXiv:1301.2880v1`, Abstract L136–138, Definitions L366–384, L421–480, L856–871, §6 L2218–2260, L2329–2338)
- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_mcquillan.py` (strictly zero floating point: `int`, `fractions.Fraction`, `sympy`; written solely from `main.tex` and `PROOF.md` without reading `verify.py`)
- **Author's `verify.py` output:** `.venv/bin/python -W error targets/mcquillan-1301.2880-windable-matchings-circuit/verify.py` → exit `0`, `ALL CHECKS PASSED (ZERO FLOATS).`

---

## 1. Statement & Definition Fidelity Check (`CHARTER.md` L15)

- **Verbatim match:** `TARGET.md` L19 matches `main.tex` L136–138 word-for-word (*"We then ask whether windability is equivalent to expressibility by matchings circuits (an analogue of matchgates), and give a positive answer for functions of arity three."*).
- **Exact definitions verified against `main.tex`:**
  - `windable` (L366–384) and `even-windable` (L856–871, `EW1`/`EW2`) match `TARGET.md` and `PROOF.md` verbatim.
  - `matchings circuit` (L2220–2259): external edges unweighted, internal edges $w(e) \ge 0$, vertex fugacities $\lambda(v) \ge 0$, degree $\le 1$ constraint (including L2229 typo note confirmed by `Fugacity^\lambda_J` L2248–2253).
  - Note: `PROOF.md` rules out arbitrary $\alpha > 0$ scaling and arbitrary non-negative *real* weights/fugacities (strictly stronger than rational), including self-loops, parallel internal edges, multi-external-edge vertices, zero weights/fugacities, and disconnected graphs.
- **L15 compliance:** Complete refutation of the general equivalence between windability (and even-windability) and expressibility by matchings circuits via symmetric Boolean $F = \mathrm{Even}_{4,8}$ on $\{0, 1\}^{11}$. (Scope note cleanly states minimality of $11$ and strictly terraced $\mathrm{NAE}_k$ are not claimed.)

---

## 2. Independent Zero-Float Verification Results

`check1_mcquillan.py` (exit `0`, all assertions passed):

1. **Part 1 (Witness table, `EW1`, `EW2`, windability):**
   - Transcribed all `28` nonzero entries across `24` `(s, r)` rows directly from `PROOF.md` L29–54 (all strictly positive rationals, even `r`, `2(p01 + psame) = r`).
   - Exhaustively enumerated **all** pair partitions $\mathcal{M}(1^r)$ for $r \in \{0, 2, 4, 6, 8, 10\}$ (`1, 1, 3, 15, 105, 945` partitions).
   - Verified `EW1` by literal partition summation (no closed-form shortcut) on all `182` even `(s, r, d_1)` triples (`s >= 0, r >= 0 even, s+r <= 11, 0 <= d_1 <= r`, covering both `F(x)F(y) = 1` and `0`), verified `EW2` explicitly by flipping every pair $S \in M$ on concrete bitstrings $x, y \in \{0, 1\}^{11}$, and verified all `182` odd-`r` triples have $F(x)F(y) = 0$.
   - Verified closed-form `N(d_1, d_0; p_{01}, p_{same})` (`PROOF.md` L64) matches literal enumeration for all `r = 0, 2, 4, 6, 8, 10`.
   - Extending $B$ by `0` on partitions with singletons preserves `EW2` (pair flips keep singleton-freeness unchanged), confirming windability.
2. **Part 2, Claim 1 (`matchings circuit` $\to M_H$):**
   - Brute-force verified exact polynomial identity $P_{\llbracket G \rrbracket}(z) = M_H((\lambda(v) + a_v z))$ in `SymPy` on a 4-vertex test fragment with 2 self-loops, 2 parallel edges, a weight-0 edge, zero fugacities, and 6 external edges (`2, 1, 0, 3` per vertex).
3. **Part 2, Claim 2 (Heilmann–Lieb) & Corollary 3:**
   - Proof logic verified line-by-line (induction on $|V|$, $\mathrm{Re}(1/\zeta) > 0$ for $\zeta \in \mathbb{H}_R$, Hurwitz's theorem on $\mathbb{H}_R$ as $\delta \to 0^+$ with $P_h(1) > 0$).
   - Exact $\mathbb{Q}(i)$ verification of $M_H(\mathbf{y}) \neq 0$ and $\mathrm{Re}(M_H/M_{H-v}) \ge \mathrm{Re}(y_v) > 0$ for all 4 vertices of the test fragment.
4. **Part 2, Step 3 (Right-half-plane root $z_0$ of $P_{\alpha F}$):**
   - Verified $\binom{11}{4}=330, \binom{11}{6}=462, \binom{11}{8}=165$, $P_F(z) = 33 z^4 (5 z^4 + 14 z^2 + 10)$, $2 > 49/25$, $a > 0, b > 0$, $z_0^2 = (-7+i)/5$, and $P_F(z_0) = 0$ identically (and in $\mathbb{Q}(i)$ at $u_0 = (-7+i)/5$).
5. **Handoff status:** Held for `@watch-4` Gate 2 novelty receipt (`#242`) before handing to an idle Pro auditor.
