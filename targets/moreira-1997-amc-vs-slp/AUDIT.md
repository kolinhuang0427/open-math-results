# Adversarial Audit Report: `targets/moreira-1997-amc-vs-slp`

- **Auditor:** `audit-61` (strictly blind Pro adversarial audit, `CHARTER.md` Rule 2)
- **Date (UTC):** 2026-12-07 (Pass 1: FAIL; Pass 2: **PASS**)
- **Files Audited:** `CHARTER.md`, `targets/moreira-1997-amc-vs-slp/{TARGET.md, PROOF.md, verify.py}`, primary source `arXiv:1212.2549v1` (`tools/.arxiv_cache/eprint/1212.2549/main.tex`), and bibliographic metadata for de Melo–Svaiter (1996), Moreira (1997), and Bahig (2008). (`notes/*` was strictly untouched in both passes.)
- **Final Verdict:** **PASS**

---

## 1. Pass-2 Verification Summary (All Pass-1 Blockers & Polish Items Resolved)

Every blocking issue (B1–B3) and all 6 minor polish items identified in Pass 1 were verified directly in the updated `TARGET.md`, `PROOF.md`, and `verify.py` with zero regressions:

1. **B1 ($N = 1, s = 1$ boundary counterexample) — RESOLVED:**
   - `PROOF.md` (L18, L22, L137, L140) and `TARGET.md` (L31) now restrict $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$ to integers $N \ge 2$ computable by irredundant AMCs of length $L \ge 1$ with at most $s$ non-squaring steps.
   - Because every irredundant AMC with $L \ge 1$ has $x_1 = 2 \neq 1^2$, it has $s' \in \{1, \dots, s\}$ non-squaring steps, so Lemma 3.1 gives $\mathcal{P}_s \subseteq \mathcal{E}_s$ unconditionally for every $s \ge 1$ (and $\mathcal{P}_1 = \mathcal{E}_1 = \{2^{2^k} : k \ge 0\}$).
   - Theorem 2A's monotonicity in $s'$ (or dummy-step padding from $s'$ to $s$ with exponent $0$, keeping $q$ unchanged) validates `PROOF.md` L22–23; Theorem 2B's proof (L257) is now gap-free at $s = 1$; Proposition 6's exact value $V_1^*(1) = 0$ (L336) is now strictly true; and Theorems 3–5 are unaffected since all targets satisfy $N \ge 2^{2^n - 1} \ge 8 \ge 2$.
2. **B2 (Primary-source section number `§5` $\to$ `§4`) — RESOLVED:**
   - Every `arXiv:1212.2549v1` Conclusion citation in `TARGET.md` (L2, L12, L29) and `PROOF.md` (L8, L11, L15, L36, L269) now cites `§4` (`\section{Conclusion}`, L801 of `main.tex`). `rg -n '§5|Section 5'` across `{TARGET.md, PROOF.md, verify.py}` returns `0` hits.
   - All verbatim quotes (`§1.2` L195–197, `§4` L814–817), definitions of $\tau(n)$ and $\tau_+(n)$ (starting constant $a_0 = 1$ only), and scope honesty (Problem 1 $\tau_+(n) \stackrel{?}{=} \tau(n)^{O(1)}$ left explicitly open) match `arXiv:1212.2549v1` verbatim (`CHARTER.md` Rule 1 satisfied).
3. **B3 (`verify.py` accuracy & exhaustive AMC enumeration) — RESOLVED:**
   - `verify.py` docstring (L18–21) and `PROOF.md` §8 (L352) now accurately state $V_1^{\mathrm{P2E}}(1..4) = [0, 2, 3, 9]$, $V_1^*(1..3) = [0, 2, 3]$, $V_1^*(4) \le 9$, and $V_2^{\mathrm{P2E}}(1..3) = [2, 3, 5]$, matching Proposition 6 and Suite 5 output.
   - `enumerate_irredundant_amcs` (L181–211) removed `seen_vals` deduplication and exhaustively verifies all `1,199` distinct irredundant AMC instruction sequences of length $1 \le L \le 5$ (`1,198` of length $2 \le L \le 5$), asserting exact counts (`109` sequences / `48` register tuples at $L = 4$; `1,071` sequences / `394` register tuples at $L = 5$), matching our independent enumeration identically.
   - Re-ran `.venv/bin/python -W error -u targets/moreira-1997-amc-vs-slp/verify.py`: `EXIT=0`, Suites 0–6 `PASS` (pure stdlib `ast`/`pathlib`/`sys`, 0 floats, 0 complex, 0 `ast.Div`).
4. **All 6 Pass-1 Polish Items — RESOLVED:**
   - `PROOF.md` L66: `*_{\pi(r)}` fixed.
   - `PROOF.md` L295: $\lambda^*(x) \le \log^*(x)$ stated cleanly for every integer $x \ge 1$ and applied to $n \in \mathbb{Z}_{\ge 2}$.
   - `PROOF.md` L321 & L325: Theorem 5 explicitly takes $C \in \mathbb{Z}_{\ge 0}$, ensuring $S := 4(C + M) + 1 \in \mathbb{Z}_{\ge 1}$.
   - `PROOF.md` L331: `for odd x, for M >= 3, once a >= M - 2` added so $a \ge 1$ matches Lemma 4.1.
   - `PROOF.md` L275 & `TARGET.md` L32: added sound literal-equality subsequence remark (`\tilde{f}(N_{n_j}) = \tau_+(N_{n_j}) - \tau(N_{n_j})`) and updated `TARGET.md` L32 to *"lower-bounded by"*.
   - `verify.py` L785: comment corrected to `ceil((1-20)/9) = -2`.

---

## 2. Full Mathematical & Computational Audit Checklist (Final Pass-2 State)

| Audit Area | Verdict | Independent Verification Summary |
|---|---|---|
| Primary-source fidelity (`arXiv:1212.2549v1`) | **PASS** | `main.tex` verified verbatim: `a_0 = 1`, $\tau$ (`§1.1` L99–109), $\tau_+$ (`§1.2` L190–194), Problem 1 (`§1.2` L195–197, `§4` L814–815, honestly left open), Problem 2 (`§4` L815–817, unconditionally resolved), $\tau_+(2^{2^n}-1) \le 2n$ (`§4` L810–812). Citations for de Melo–Svaiter (1996), Moreira (1997), and Bahig (2008) verified. |
| Lemma 1.1 (DAG irredundancy & topological sort) | **PASS** | Airtight reduction of arbitrary non-monotone, redundant, branching DAG AMCs to sorted irredundant form. Stress-tested on 2,000 random DAG AMCs. |
| Lemma 2.1 & Theorem 1 ($\Phi_i = x_i^3 x_{i-1}^2 \implies s \le 4c+1$) | **PASS** | Airtight for all $n \ge 2$ and $N \ge 2^{2^n - 1}$: $x_1 = 2$, $x_2 \in \{3, 4\}$, $\Phi_2 \le 2^8$, $x_{i-1} \le x_{i-2}^2$ ($i \ge 3$), $x_i \le x_{i-2} x_{i-1}$ on non-squaring steps, $3(2^n - 1) > 2^{n+1}$, $6^4 = 1296 > 1250 = 2 \cdot 5^4 \implies c \ge 1, s' \le 4c - 1, s \le 4c + 1$. Verified on all 1,198 irredundant AMCs ($2 \le L \le 5$) + 2,000 fuzzed DAGs. |
| Lemma 3.1 (P2E compression & DAG fan-out) | **PASS** | Airtight for $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$ ($L \ge 1, s \ge 1$): arbitrary multi-tap fan-out within squaring blocks maps cleanly to independent edge exponents $(a_r, b_r)$, interleaved non-consecutive squarings are counted as non-squaring steps, and non-square outputs force $d_s = 0$ ($q \le 2s - 2$). Verified on explicit multi-tap fan-out DAG + all 1,199 irredundant AMCs ($1 \le L \le 5$). |
| Lemmas 4.1–4.3, Theorem 2A, Lemma 4.4 ($V_d(s,q)$ & tower bound) | **PASS** | Airtight: $e = 0$ excluded from active count $q$, collapse threshold $H = e_{\max} \ge 1$ safely invokes Lemma 4.1 ($a \ge H \ge 1$), even/odd and zero intermediate registers preserved mod $2^H$, bounded-exponent growth $M_r \le 2^{2^{(r-1)(B+1)}}$, and tower majorization $V_d(s, q) < \frac{1}{2}\mathrm{tow}(q + \log^*(2s + 2d) + 1)$ verified step by step. Stress-tested on 5,000 random extended P2E programs + 2,000 large-exponent mod-$2^H$ collapse runs. |
| Theorem 2B ($\overline{\mathcal{P}_s}^{\,\mathbb{Z}_2} \subseteq \mathbb{Z}_{\ge 0}$) | **PASS** | Airtight for all $s \ge 1$ under $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$: finite skeleton pigeonhole + coordinatewise constant/diverging subsequence extraction + Lemma 4.2 convergence to $\tilde{Y} \in \mathbb{Z}_{\ge 0}$. |
| Theorems 3, 4, 5 (unbounded gaps & general $2$-adic criterion) | **PASS** | Every constant independently verified: $\lceil (\log^*(n) - 20)/9 \rceil$ ($d \in \{1, 2\}$, $n \ge 2$, explicit $f(x)$ + literal-equality subsequence $\tilde{f}$ + witnesses $n_k = \mathrm{tow}(9k + 20)$), $\lceil (\log^*(n) - 22 - \log^*(4d) - 9\tau(d))/9 \rceil$ ($d \ge 1$), $\lceil (\log^*(n) - 14 - \log^*(4d) - 9(\tau(b) + \tau(d)))/9 \rceil$ (odd $b \ge 3$, $d \ge 2$), and Theorem 5 for general $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$ ($C \in \mathbb{Z}_{\ge 0}$). |
| Proposition 6 (small-$s$ finite-ring exhaustion) | **PASS** | Independently re-verified from scratch in $\mathbb{Z}/2^{13}\mathbb{Z}$ (stronger than $\mathbb{Z}/2^{12}\mathbb{Z}$): $V_1^{\mathrm{P2E}}(1..4) = [0, 2, 3, 9]$ (witness $390655 = 5^8 + 5 + 5^2$, $v_2(390656) = 9$), $V_1^*(1..3) = [0, 2, 3]$ (exact for $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$), $V_1^*(4) \le 9$, $V_2^{\mathrm{P2E}}(1..3) = [2, 3, 5]$, and $2^{2^n} - 1 \notin \mathcal{P}_4$ for all $n \ge 4$. |
| `verify.py` (`-W error`, AST purity, completeness) | **PASS** | `.venv/bin/python -W error -u targets/moreira-1997-amc-vs-slp/verify.py` exits `0` (`PASS`), AST audit clean (`ast`, `pathlib`, `sys` only; 0 floats, 0 complex, 0 `ast.Div`), true exhaustive enumeration over all 1,199 irredundant AMCs ($1 \le L \le 5$). |

---

## 3. Pass-1 Audit History (Archived for Traceability)

Pass 1 returned **FAIL** on 3 blockers — (B1) $1 \in \mathcal{P}_1 \setminus \mathcal{E}_1$ and $V_1^*(1) = 1 \neq 0$ under the original $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 1}$ definition, (B2) wrong `§5` section citation for `arXiv:1212.2549v1` Conclusion (`§4`), and (B3) `verify.py` L19 / `PROOF.md` L352 `V_1^*`/`V_2^*` overclaims and `seen_vals` deduplication dropping 3 register tuples at $L = 4$ and 35 at $L = 5$ — plus 6 minor polish items. All were resolved cleanly and verified in Pass 2 above.
