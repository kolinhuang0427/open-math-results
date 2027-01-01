# Independent Adversarial Audit — `bouyer-lmcs2008-wctl-two-clock-pta`

- **Verdict:** `PASS` (Pass-2 verified after resolving both Pass-1 editorial/promotion nits)
- **Target:** [TARGET.md](TARGET.md) — P. Bouyer, K. G. Larsen, and N. Markey, *Model Checking One-clock Priced Timed Automata*, *Logical Methods in Computer Science* **4**(2:9):1–28 (2008), `doi:10.2168/LMCS-4(2:9)2008`, `arXiv:0805.1457v2`.
- **Audited Artifacts:** [PROOF.md](PROOF.md) (210 lines) and [verify.py](verify.py) (726 lines), checked independently against the cached `arXiv:0805.1457v2` LaTeX source and the published *LMCS* **4**(2:9) Version of Record PDF (`sha256: b5398978f484853390a94ad3bd6399f9237d7665627938a0fe2428f2e25aadf2`).

---

## 1. Executive Summary

The mathematical proof in [PROOF.md](PROOF.md) is **completely sound, self-contained, and faithfully resolves the exact open problem** posed in Bouyer, Larsen, and Markey (*LMCS* 2008, Section 4, p. 26): `WCTL` model checking on two-clock priced timed automata (PTAs) is **undecidable**. Every step of the reduction from deterministic two-counter Minsky machine halting—including the $4$-sloped rate discipline $\{0, 1, 2, 3\}$ for urgency without a third clock, all four affine gadgets (`half`, `third`, `dbl`, `tpl`), the recursive zero-tests $\psi_{a=0}$ and $\psi_{b=0}$, non-blockingness, the $q_0 = q_{\mathrm{halt}}$ base case, and compatibility with both mixed-move and continuous-time / stuttering-delay semantics—has been audited line-by-line and independently confirmed with exact rational arithmetic.

Pass-2 confirmed that all Pass-1 editorial and promotion nits are cleanly resolved in [PROOF.md](PROOF.md), [TARGET.md](TARGET.md), and target-local [verify.py](verify.py) with zero mathematical changes or regressions.

---

## 2. Primary-Source & Semantics Fidelity Audit

Verified directly against `arXiv:0805.1457v2` (`main.tex`, `introduction.tex`, `definitions.tex`, `modelchecking.tex`, `conclu.tex`, `biblio.tex`) and the published *LMCS* **4**(2:9):1–28 (2008) VoR PDF (pp. 3–6, 25–27):

1. **Verbatim open problem match:** `conclu.tex` lines 24–29 and *LMCS* 2008 p. 26 (Section 4, *Conclusion*) match the quoted problem in [PROOF.md](PROOF.md) verbatim (*"Finally, we know that model-checking `WCTL` is PSPACE-complete for one-clock PTAs, and undecidable for PTAs with three clocks [BBM06], which leaves open the case of two-clock PTAs."*).
2. **PTA definition match (`definitions.tex` L30–46; *LMCS* Def. 1.1, p. 3):**
   - Cost functions map locations and edges to $\mathbb{N}$ (explicitly including rate $0$; $S$-sloped PTAs and $\{0, 1\}$ stopwatch PTAs are defined explicitly on p. 3). The construction uses a single cost function with location rates in $\{0, 1, 2, 3\}$ and all edge costs $0$.
   - Guards and invariants are diagonal-free non-strict integer comparisons with constants in $\{1, 2, 3\}$, and resets are clock subsets $\subseteq \{x, y\}$.
   - Runs are infinite mixed-move sequences $(q_0, v_0) \xrightarrow{t_1, e_1} (q_1, v_1) \cdots$ with $\mathrm{cost}(\varrho_{\le \pi}) = \sum_{j=1}^{\pi} (t_j \cdot \mathrm{cost}(q_{j-1}) + \mathrm{cost}(e_j))$.
   - Non-blockingness is satisfied constructively: every non-sink location has an unguarded reset-free edge to $\mathsf{dead}$ ($\mathrm{Inv} = \mathrm{true}$, rate $0$, self-loop), and every sink ($\mathsf{halt}, \mathsf{dead}, T_2^{\mathrm{ok}}, T_3^{\mathrm{ok}}, \mathsf{done}_*$) has $\mathrm{Inv} = \mathrm{true}$ and an unguarded self-loop, so every valid configuration and every finite witness extends to an infinite non-Zeno run.
3. **`WCTL` semantics match (`modelchecking.tex` L50–56; *LMCS* Def. 2.1, p. 5):**
   - Strict until semantics: $\mathcal{A}, s \models \mathsf{E}(\phi_1\,\mathsf{U}_{\mathrm{cost} \sim c}\,\phi_2)$ iff there exists an infinite run $\varrho$ from $s$ and $\pi > 0$ with $\varrho[\pi] \models \phi_2$, $\varrho[\pi'] \models \phi_1$ for all $0 < \pi' < \pi$, and $\mathrm{cost}(\varrho_{\le \pi}) \sim c$.
   - Nested modalities start fresh runs from $\varrho[\pi']$ with observer cost reset to $0$.
   - The fixed formula $\Phi$ uses only $\mathsf{E}(\cdot\,\mathsf{U}_{\mathrm{cost}=c}\,\cdot)$ with $c \in \{0, 1, 2, 3\}$ and nesting depth $3$ ($\chi_{\mathrm{op},\tau}$ depth $1$, $\psi_{a=0}/\psi_{b=0}$ depth $2$, $\Phi$ depth $3$).
4. **Scope & honest non-claims:** [PROOF.md](PROOF.md) (Section 2) clearly states that it resolves the general two-clock `WCTL` model-checking problem and explicitly disclaims stopwatch-only rates $\{0, 1\}$, strictly positive rates $\mathbb{N}_{\ge 1}$, fragments without exact equality `cost = c` or nesting depth $3$, and multi-constrained modalities.
5. **Bibliographic accuracy:** `[BBR04]` (LNCS 3253, pp. 277–292, 2004) and `[BBM06]` (*IPL* **98**(5):188–194, 2006) match `biblio.tex` and *LMCS* 2008 p. 26 verbatim, with no fabricated DOIs or citations.

---

## 3. Mathematical Verification of the Proof

Every lemma and edge case in [PROOF.md](PROOF.md) was checked adversarially:

1. **Urgency via positive cost rates (Section 3.2, Lemma 1, Lemma 2, Theorem 1):**
   - Because all location and edge costs are nonnegative, any finite prefix $\varrho_{\le \pi}$ with $\mathrm{cost}(\varrho_{\le \pi}) = 0$ forces $t_j = 0$ at every position $j - 1 \in \{0, \dots, \pi - 1\}$ whose location has $\mathrm{cost}(q_{j-1}) \ge 1$.
   - Critically, this includes position $0$ (`src` in Lemma 1; $u \in \{\ell_{q,\mathrm{zero}_*}, \ell_{q,\mathrm{pos}_*}\}$ in Lemma 2), because $t_1 \cdot \mathrm{cost}(q_0)$ is included in $\mathrm{cost}(\varrho_{\le \pi})$ even though strict semantics checks $\phi_1$ only at $0 < \pi' < \pi$.
2. **Exactness and anti-cheating of all four affine gadgets (Lemma 1):**
   - For each $\chi_{\mathrm{op},\tau}$, the subgraph induced by $\{\mathsf{chk\_op}_\tau, \mathsf{c2\_op}_\tau, \mathsf{done\_op}_\tau\}$ inside a gadget copy is an isolated $2$-edge chain $L^{\mathrm{chk}} \to C_2 \to \mathsf{done}$ with no self-loops on $L^{\mathrm{chk}}, C_2$ and no back-edges; exiting to $S_3$ or $\mathsf{dead}$ leaves those labels immediately. Moreover $C_2 \not\models \mathsf{done\_op}_\tau$ (blocking $\pi = 1$) and $\mathsf{done} \not\models \mathsf{chk\_op}_\tau \vee \mathsf{c2\_op}_\tau$ (blocking $\pi \ge 3$). Hence $\pi = 2$ is uniquely forced, with delays $d_1, d_2$ uniquely determined by equality guards.
   - Algebraic verification for all $x \in (0, 1]$:
     - `half`: $2(1 - t_1) + (1 - x) = 3 - x - 2t_1 = 1 \iff t_1 = 1 - x/2 \in [\frac{1}{2}, 1)$, $x + t_1 = 1 + x/2 \le \frac{3}{2} \le 2$; exits $S_3$ at $(x/2, 0)$.
     - `third`: $3(1 - t_1) + (1 - x) = 4 - x - 3t_1 = 1 \iff t_1 = 1 - x/3 \in [\frac{2}{3}, 1)$, $x + t_1 = 1 + 2x/3 \le \frac{5}{3} \le 2$; exits $S_3$ at $(x/3, 0)$.
     - `dbl`: $S_1 \to S_2$ gives $(0, 1 - x)$; $S_2$ delays $s$ with $1 - x + s \le 2$ (hence $s \le 1 - x + s \le 2$); $(1 + x - s) + 2(1 - x) = 3 - x - s = 2 \iff s = 1 - x \in [0, 1)$, yielding $(1 - x, 2 - 2x)$ at $L^{\mathrm{chk}}$. Guard $y \ge 1$ on $L^{\mathrm{chk}} \to S_3$ holds iff $x \le \frac{1}{2}$, and delay $0$ at $L^{\mathrm{chk}}$ prevents delaying to reach $y = 1$ when $x > \frac{1}{2}$; exits $S_3$ at $(2x, 0)$.
     - `tpl`: $S_2$ delays $s$ with $1 - x + s \le 3$ (hence $s \le 3$); $(2 + x - s) + 3(1 - x) = 5 - 2x - s = 3 \iff s = 2 - 2x \in [0, 2)$, yielding $(2 - 2x, 3 - 3x)$ at $L^{\mathrm{chk}}$. Guard $y \ge 2$ on $L^{\mathrm{chk}} \to S_3$ holds iff $x \le \frac{1}{3}$; exits $S_3$ at $(3x, 0)$.
   - Under continuous-time / stuttering-delay semantics, any split of delays inside $S_1, S_2, S_3, L^{\mathrm{chk}}, C_2$ preserves total delay, total cost, and invariant labels; positive-rate locations on $0$-cost prefixes still cannot accumulate positive delay.
3. **Zero-test soundness & completeness (Lemma 2):**
   - From $u \in \{\ell_{q,\mathrm{zero}_a}, \ell_{q,\mathrm{pos}_a}\}$ at $(x, 0)$ with $x = 2^{-a} 3^{-b}$, urgency forces delay $0$ at $u$, and the only edge into $\mathsf{test}_3$ enters $T_3^{\mathrm{start}}$ (and $u$ has no edge to $T_3^{\mathrm{ok}}$).
   - Repeated $0$-cost loops through $\mathcal{G}_{\mathrm{tpl}}$ multiply $x$ by $3$ per iteration (valid iff $3^k x \le \frac{1}{3}$) until $3^K x = 1$ at $T_3^{\mathrm{start}} \to T_3^{\mathrm{ok}}$. By $\gcd(2, 3) = 1$, $3^K 2^{-a} 3^{-b} = 1 \iff a = 0 \wedge K = b$. The proof for $\psi_{b=0}$ is symmetric.
   - Zero-test gadgets use distinct suffix tag $\tau = t$ and path labels $\mathsf{test}_2, \mathsf{test}_3$, preventing any cross-leakage with $\mathsf{main\_loc}$.
4. **Main simulation & edge cases (Section 3.1, Theorem 1):**
   - $q_0 = q_{\mathrm{halt}}$: handled cleanly in Section 3.1; $q_{\mathrm{init}}$ carries $\mathsf{main\_loc}$ (ensuring stuttering-delay compatibility), waits $t = 1$ at cost $0$, and jumps to $\mathsf{halt}$ at $\pi = 1$.
   - $q_0 \ne q_{\mathrm{halt}}$: $\ell_{q_0} \ne \mathsf{halt}$ forces $\pi > 1$, so position $1$ cannot enter $\mathsf{dead}$ and is forced to $(\ell_{q_0}, (1, 0))$. Because $\mathsf{halt} \not\models \mathsf{main\_loc}$, $\mathsf{halt}$ can only be visited at the final position $\pi$; because $\mathsf{test}_2, \mathsf{test}_3, \mathsf{c2}_*, \mathsf{done}_*, \mathsf{dead}$ carry neither $\mathsf{main\_loc}$ nor $\mathsf{halt}$, no intermediate step can leak off the faithful simulation path.

---

## 4. Literature & Novelty Check

Independent literature verification confirmed that the two-clock `WCTL` model-checking problem on PTAs remained open following Bouyer–Larsen–Markey (*LMCS* 2008):
- Inspected all 47 citing works indexed by OpenAlex for Bouyer–Larsen–Markey 2008 (`W2951811830`, 2008–2025) and ran targeted web/arXiv/HAL/DROPS queries for two-clock `WCTL` / `TCTL` / priced timed automata model checking.
- Existing results settle 1-clock `WCTL` (PSPACE-complete, Bouyer–Larsen–Markey 2008), 3-clock `WCTL` (undecidable, `[BBM06]`, *IPL* 2006), weighted reachability / optimal reachability (`[BBR04]`, `[BBBR07]`), and linear-time `WMTL` / `MITL` variants—none resolves 2-clock `WCTL` model checking on PTAs.

---

## 5. Computational Verification Audit

### 5.1 Target-Local Verifier ([verify.py](verify.py))

Audited all 726 lines of [verify.py](verify.py): pure exact `int` / `fractions.Fraction` arithmetic, zero floats, zero `ast.Div`, `signal.alarm(30)`, no mocks or hardcoded outcomes. It explicitly constructs the PTA tuple `(Loc, Init, Clocks, Edges, Invs, Cost, Lab)`, verifies syntactic constraints (2 clocks, rates in $\{0, 1, 2, 3\}$, edge costs $0$, diagonal-free non-strict integer guards in $\{1, 2, 3\}$, non-blockingness, label/gadget disjointness), evaluates $\chi_{\mathrm{op}}$ and $\psi_{*=0}$ directly on the constructed PTA, tests all 4 gadgets and both zero-tests on $\{0, \dots, 5\}^2$ with 651 negative controls, and simulates 5 Minsky machines ($M_0$–$M_4$).

Executed `.venv/bin/python -u -B -W error targets/bouyer-lmcs2008-wctl-two-clock-pta/verify.py` across `PYTHONHASHSEED=1, 2, 3`; all exited `0` with zero warnings, zero `__pycache__`, and identical stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'signal', 'sys'] bad=0 nodes=8184
BOUYER_WCTL_2CLOCK_OK grid=36/36 neg_controls=651 M0=(halt=True,s=0,x=1) M1=(halt=True,s=15,x=1/6561) M2=(halt=True,s=21,x=1) M3=(halt=False,s=31,x=1/118098) M4=(halt=False,s=20,x=1/576)
ALL_CHECKS_PASSED
```

### 5.2 Independent Re-Implementation

An independent exact-`Fraction` test suite verified all four gadgets (including boundary guards $y \ge 1, y \ge 2$, urgency violations, and stuttering-delay splits) across 36 grid points and 16 non-grid rationals in $(0, 1]$, plus recursive zero-test soundness/completeness across 49 grid points ($0 \le a, b \le 6$) and 12 non-grid rationals (confirming 0/12 false positives), exiting `0`:

```text
INDEP_GADGETS_GRID_AND_NONGRID=PASS count=52
INDEP_ZERO_TESTS_GRID_AND_NONGRID=PASS grid=49 non_grid=12
INDEP_BOUYER_AUDIT_COMPLETE
```

---

## 6. Pass-2 Resolution Verification (`PASS`)

Verified directly after promotion:

1. **Section-number citation fix:** `Section 5 (p. 26)` -> `Section 4 (p. 26)` updated in [PROOF.md](PROOF.md) (L3, L35) and [TARGET.md](TARGET.md) (L6, L19); zero remaining `Section 5` references to the Conclusion in either file; `status: screened` preserved in [TARGET.md](TARGET.md).
2. **Draft-to-final promotion & target-local verifier:** Draft title/status stripped cleanly from [PROOF.md](PROOF.md) (L1, L4); relative links updated to `[TARGET.md](TARGET.md)` (L3) and `[verify.py](verify.py)` (L204); unified diff confirmed zero mathematical edits; target-local [verify.py](verify.py) is byte-identical to the Pass-1 audited script and passes `PYTHONHASHSEED=1, 2, 3` cleanly with zero `__pycache__`.
3. **Hygiene:** [PROOF.md](PROOF.md) (210 lines, 34,642 bytes) has balanced display-math (12) and inline-math (1,648) delimiters, zero local-file URI or non-canonical arXiv export links, zero broken relative links (all relative links resolve to [TARGET.md](TARGET.md) and [verify.py](verify.py)), and zero internal references.
