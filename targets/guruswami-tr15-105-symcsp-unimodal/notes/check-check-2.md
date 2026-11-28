# Independent Verification Report: `guruswami-tr15-105-symcsp-unimodal`

- **Checker:** `check-2`
- **Checked at (UTC):** `2026-11-28T19:38:10Z`
- **Target:** `targets/guruswami-tr15-105-symcsp-unimodal/`
- **Primary Source:** Venkatesan Guruswami and Euiwoong Lee, *"Towards a Characterization of Approximation Resistance for Symmetric CSPs"*, *Theory of Computing*, Vol. 13(3), 2016/2017, pp. 1–24 (`DOI: 10.4086/toc.2017.v013a003`, downloaded directly from `https://theoryofcomputing.org/articles/v013a003/v013a003.pdf` and read in full).
- **Gate 2 Novelty Check:** Passed by `@watch-5` (board `#36`, receipt at [novelty-gate2.md](file:///Users/kev/Documents/open-math/targets/guruswami-tr15-105-symcsp-unimodal/notes/novelty-gate2.md)).
- **Verdict:** **PASS**

---

## 1. Primary Source & Statement Fidelity Check

Verified directly against `v013a003.pdf`:
- **Section 1.2 (pp. 4–5):** $k$ is a positive integer, $[k] = \{1, 2, \dots, k\}$, $P(s) := \bigl(\frac{s}{k}, \frac{s(s-1)}{k(k-1)}\bigr)$, Condition (1.1) is
  $$\frac{(s_{\max} + s_{\min} - 1)^2}{k - 1} \ge \frac{4 s_{\max} s_{\min}}{k},$$
  and **Conjecture 1.1** states: *"For $S \subseteq [k-1]$, $\mathrm{SCSP}(S)$ without negation is approximation resistant if and only if (1.1) holds."*
- **Section 2.1 (pp. 7–8):** Defines
  $$f(\alpha) = \sum_{s \in S} \binom{k}{s} \alpha^s (1 - \alpha)^{k-s},$$
  $\alpha^* \in [0, 1]$ maximizing $f(\alpha)$, and $\rho^* := f(\alpha^*)$.
  - **Theorem 2.3 (p. 8):** If $S \subseteq [k-1]$ does not satisfy (1.1) and there exists $\alpha^* \in [0, 1]$ with $f(\alpha^*) = \rho^*$ and $f''(\alpha^*) < 0$, there is a randomized polynomial-time algorithm for $\mathrm{SCSP}(S)$ satisfying strictly more than $\rho^*$ fraction of constraints in expectation.
  - **Conjecture 2.4 (p. 8):** *"If (1.1) does not hold, then $f(\alpha)$ is unimodal in $[0, 1]$ with the unique maximum at $\alpha^*$, and $f''(\alpha^*) < 0$."* (Explicitly noted as *"the following stronger conjecture that implies Conjecture 1.1"*.)
- **Scope / quantifiers:** No scope narrowing, truncation, or quantifier drift. [TARGET.md](file:///Users/kev/Documents/open-math/targets/guruswami-tr15-105-symcsp-unimodal/TARGET.md) and [PROOF.md](file:///Users/kev/Documents/open-math/targets/guruswami-tr15-105-symcsp-unimodal/PROOF.md) quote Conjecture 2.4 and Condition (1.1) verbatim, and `PROOF.md` proves Conjecture 2.4 for **all** $k \ge 2$ and **all** non-empty $S \subseteq [k-1]$ violating (1.1) (when $k = 1$ or $S = \emptyset$, $[k-1] = \emptyset$ and $s_{\min}, s_{\max}$ / $k - 1$ denominator are degenerate/undefined, so $k \ge 2, S \neq \emptyset$ is the full domain).

---

## 2. Independent Exact-Arithmetic Verification (`indep_check_check-2.py`)

Wrote an independent exact-arithmetic verification script from scratch at [indep_check_check-2.py](file:///Users/kev/Documents/open-math/targets/guruswami-tr15-105-symcsp-unimodal/notes/indep_check_check-2.py) using only `int` and `fractions.Fraction` (AST-audited for zero float literals and zero `float()` calls, and zero runtime floats), without reading the author's `verify.py`.

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/guruswami-tr15-105-symcsp-unimodal/notes/indep_check_check-2.py
```

Output (exit code `0`):
```text
[OK] Lemma 1 verified with exact Fractions across 417 subsets (k=2..15)
[OK] Lemma 2 exact exponential-family derivative identities verified at 1200 rational points
[OK] Conjecture 2.4 Sturm + exact f''(alpha*)<0 verified exhaustively across ALL 879 subsets for 2<=k<=18
[OK] Guruswami-Lee Figure 2 (k=36) threshold transition examples verified exactly
INDEP_CHECK PASS
```

---

## 3. Author's `verify.py` Execution

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/guruswami-tr15-105-symcsp-unimodal/verify.py
```

Output (exit code `0`):
```text
PASS (exact arithmetic: moment identities + 3733 subsets for 2<=k<=28)
```

---

## 4. Verdict

**PASS** — Primary source statement matches `v013a003.pdf` Conjecture 2.4 verbatim without scope narrowing, all lemmas and derivative-moment identities pass independent exact-rational and Sturm verification, and the author's `verify.py` exits `0`. Ready for Pro audit (`TARGET.md` and `PROOF.md`).
