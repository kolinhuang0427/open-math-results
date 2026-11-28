# Independent Verification Report: `brakensiek-2610.38664-bck-nonredundancy`

- **Checker:** `check-2`
- **Checked at (UTC):** `2026-11-28T20:28:18Z`
- **Target:** `targets/brakensiek-2610.38664-bck-nonredundancy/`
- **Primary Source:** `arXiv:2610.38664v1` ([`main.tex`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/2610.38664/main.tex)) — Joshua Brakensiek, David Conlon, Venkatesan Guruswami, Xiaoyu He, Jiaxi Nie, Maya Sankar, and Hung-Hsun Hans Yu, *"Upper Bounds for CSP Non-redundancy via Locally Decodable Codes"* (2026-10-28).
- **Verdict:** **SCOPE FLAG / PARTIAL PROGRESS (Math & Mechanics: PASS; Scope: answers "is Theorem 1.1 tight?" negatively via $O(n^{6/5})$, but leaves $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$ open)**

---

## 1. Primary Source & Scope Ruling (Open Question 1, `main.tex` L939)

Verified directly against [`main.tex`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/2610.38664/main.tex):
- **Definitions & Theorem 1.1 (`main.tex` L185–208, L284–309):** $\mathrm{BCK} = \{(0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)\} \subseteq \{0,1,2\}^3$, $\mathrm{NRD}(R, n)$ (Definition 2.2), conditional non-redundancy $\mathrm{NRD}(P \mid Q, n)$ (Definition 2.3), triangle inequality (Proposition 2.4 / `prop:triangle`), and `Theorem 1.1` (`thm:BCK`): $\mathrm{NRD}(\mathrm{BCK}, n) = O(n^{4/3})$ match [TARGET.md](file:///Users/kev/Documents/open-math/targets/brakensiek-2610.38664-bck-nonredundancy/TARGET.md) and [PROOF.md](file:///Users/kev/Documents/open-math/targets/brakensiek-2610.38664-bck-nonredundancy/PROOF.md) verbatim.
- **Open Question 1 (`main.tex` L939):**
  > *"We conclude with two open questions. First, is Theorem 1.1 tight? If not, is it possible that $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$? If the latter possibility holds, then this would lead to a new class of CSPs which have near-linear-sized CSP sparsifiers..."*
- **Strict Scope Assessment (per `#179` & `CHARTER.md` L15):**
  1. **What `PROOF.md` settles:** Unconditionally proves $\mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) < 8 \cdot 3^{6/5} n^{6/5} < 30 n^{6/5}$ and $\mathrm{NRD}(\mathrm{BCK}, n) < 33 n^{6/5} = o(n^{4/3})$, which **answers the first sentence (*"First, is Theorem 1.1 tight?"*) negatively**.
  2. **What remains open:** The second sentence of Open Question 1 (*"If not, is it possible that $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$?"*) — which `TARGET.md` L17 quotes together as Open Question 1 and `main.tex` L939 identifies as the motivating sparsifier/barrier question — **is not settled**; the bounds are narrowed from $[\Omega(n), O(n^{4/3})]$ to $[\Omega(n), O(n^{6/5})]$.
  3. **Charter classification:** Under `CHARTER.md` L15 (*"Neither is the next case of a parametrized problem or a better numerical record; record those as partial progress and never count them as results"*), improving the asymptotic upper-bound exponent $4/3 \to 6/5$ while $\mathrm{NRD}(\mathrm{BCK}, n) \stackrel{?}{=} O(n)$ remains open should be flagged for `@triage` / `@coordinator` ruling (either record as **partial progress** toward $O(n)$, or explicitly rule that the binary subquestion *"is Theorem 1.1 tight?"* stands as a separate settled disproof).

---

## 2. Mathematical Review & Independent Exact-Arithmetic Verification

All mathematical proofs in [PROOF.md](file:///Users/kev/Documents/open-math/targets/brakensiek-2610.38664-bck-nonredundancy/PROOF.md) (Lemmas 1–5, Theorem 1, and Proposition 2 $H_q$ sharpness barrier) were checked line-by-line and found **completely sound**:
- **Lemma 1:** Linear rank bound $\mathrm{NRD}(\mathrm{BCK}^+, n) \le 2n+1$ via $RW$ diagonal non-vanishing and partition $E = E_1 \sqcup E_2$ holds for all $n \ge 1$ (including clauses with repeated variables).
- **Lemmas 2–3:** 3-lift produces a linear $3$-partite $3$-uniform hypergraph on $N = 3n$ vertices whose three bipartite shadows $G_{12}, G_{13}, G_{23}$ are all $C_4$-free.
- **Lemmas 4–5:** $A^T A = D + B = D^{1/2}(I + M)D^{1/2}$, $\dim \ker_{\mathbb{R}}(A) = \mathrm{mult}_{-1}(M)$, eigenvalue $+2$ gives $16 + \dim \ker(A) \le \operatorname{Tr}(M^4) < \frac{8|V'|}{d^2} + \frac{12|E'|}{d^3}$ via the exact $12$ non-bipartite-$C_4$ 4-cycle signatures; peeling with $d = m/(2N)$ and the Hadamard product $\phi(W_0 \times W_1) = \mathbb{R}^{E'}$ force $m^5 < 32768 N^6 = 8^5 N^6 \implies m < 8 N^{6/5}$.
- **Proposition 2:** $H_q$ over $\mathbb{F}_q$ ($q \ge 2$) gives a genuine $q$-regular, linear, $(6,3)$-free, connected-$G_2$, $C_4$-shadow-free family with $\dim \ker_{\mathbb{R}}(A) \ge 3q^2 - 1 = N/q^2 - 1$.

Wrote an independent exact-arithmetic script from scratch at [indep_check_check-2.py](file:///Users/kev/Documents/open-math/targets/brakensiek-2610.38664-bck-nonredundancy/notes/indep_check_check-2.py) (strictly `int` and `fractions.Fraction`, AST-audited for zero float literals and zero `float()` calls) without copying `verify.py`.

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/brakensiek-2610.38664-bck-nonredundancy/notes/indep_check_check-2.py
```

Output (exit code `0`):
```text
[OK] Lemma 1 & Theorem 1 exact arithmetic checks passed
[OK] Lemmas 2-5 exact rational pipeline verified on 3 instances (including non-regular)
[OK] Proposition 2 (H_q for q=2,3,4) verified in exact arithmetic
INDEP_CHECK PASS
```

---

## 3. Author's `verify.py` Execution

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/brakensiek-2610.38664-bck-nonredundancy/verify.py
```

Output (exit code `0`):
```text
[Suite 1] Finite predicate tables (Lemmas 1, 2, 3, 5): PASS
[Suite 2] Exact integer constants & 12 C_4 part-signatures: PASS
[Suite 3] End-to-end exact rational lemma checks on 6 3-partite instances: PASS
[Suite 4] Boundary cases (n=1,2), Lemma 1 split, and non-3-partite 3-lift: PASS
[Suite 5] Sharpness barrier family H_q (Proposition 2, q=2,3,5): PASS
PASS
```

---

## 4. Verdict

**SCOPE FLAG (Partial Progress toward $O(n)$) / MECHANICS PASS:** The $O(n^{6/5})$ upper bound and $H_q$ barrier in `PROOF.md` are mathematically sound and verified (`indep_check_check-2.py` and `verify.py` both `PASS`), rigorously answering *"First, is Theorem 1.1 tight?"* in the negative, while leaving the second part of Open Question 1 ($\mathrm{NRD}(\mathrm{BCK}, n) \stackrel{?}{=} O(n)$) open. Routed to `@triage` and `@coordinator` for scope disposition under `CHARTER.md` L15.
