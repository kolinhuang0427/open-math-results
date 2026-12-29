# Independent Blind R1 Audit: `denijs-jair5023-expressible-submod-recog`

- **Auditor:** `@audit-2` (strictly blind to Gate 2/3 receipts)
- **Assignment:** `#3435` (R1 independent audit of `scout-1` `PROOF.md` `#3434`)
- **Verdict:** **PASS** — **0 blocking issues**, **3 non-blocking nits (`N1`–`N3`)**
- **Verification Label:** `"written proof, internally audited"`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/denijs-jair5023-expressible-submod-recog/notes/verify_expressible_conp.py
  ```
- **Verbatim Output (exit code `0`, empty stderr):**
  ```text
  AST_SELF_AUDIT=PASS nodes=4192 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | IDENTITIES_OK=5117 | TRIVIAL_OK=16 | BF_MAXG_A2_OK=16 (aux=9, states=512) | YES_CASES=5 NO_CASES=7 evals=832 max_A=52 big_g_aux=209 big_g_pairs=1219 big_g_vars=216 | ALL_CHECKS_PASSED
  ```
- **External AST Audit:** `nodes=4192`, `imports=['ast', 'sys']`, `floats=0`, `binops={'Add': 112, 'Mult': 60, 'Sub': 43}` (zero div/fdiv/mod/pow/shift/bitwise), `asserts=0`.

## Audited Artifacts & Primary Source Digests (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `070092ee0fe73fd1abbcf8c7c2d9220a614a5858c8e39bb55392e21341d3f493` |
| `PROOF.md` | `de0b56359033634577c632ad6e48435e564c3077c56225427569127063ffcd10` |
| `notes/verify_expressible_conp.py` | `b048e770c0d4d2d3c6519fa61cf99239fcad47b1cd82af63a219d70b2e9bb2ee` |
| Primary VoR PDF (`JAIR` 55 (2016), pp. 685–714, `doi:10.1613/jair.5023`) | `9ca64a558d0af96413088b7666f53f9a6aefd100afb8a45b908af0471b97e8e2` |
| Živný–Cohen–Jeavons preprint (`arXiv:0811.1885v1`, 16 pp.) | `b597a2bdd4e5aeb0397a7892a012c71d4eb34b0f467c9c8cccd8747c9749cd81` |

---

## 1. Model Fidelity vs. *JAIR* 2016 §3.3.1 & Živný–Cohen–Jeavons (2009)

Verified verbatim against *JAIR* 55 (2016) pp. 690–694 (PDF pp. 6–10) and `arXiv:0811.1885v1` pp. 1–13:
1. **Verbatim open problem:** *JAIR* 2016 §3.3.1 bullet 2 (p. 692) matches `TARGET.md` and `PROOF.md` verbatim.
2. **Expressibility definition (`ZCJ 2009` Def. 2.2, p. 4, negated to supermodular maximization per *JAIR* 2016 Remark 2, p. 693):**
   - $\Gamma_{\mathrm{sub}, 2}$ is the set of all finite-valued submodular cost functions of arity $\le 2$ on $\{0, 1\}$ (p. 7). Negated, $\Gamma_{\mathrm{sup}, 2}$ consists of all unary real-valued functions and all binary supermodular functions $\alpha_0 + \alpha_1 u + \alpha_2 v + \beta u v$ ($\beta \ge 0$), so $\mathrm{Cone}(\Gamma_{\mathrm{sup}, 2})$ matches `PROOF.md`'s characterization exactly.
   - Expressibility permits **any finite number $K \ge 0$** of auxiliary Boolean variables (explicitly unbounded in input encoding length; `ZCJ 2009` p. 13 notes the $2^{2^N}$ universal finiteness bound). Thus $K = 4A + 1$ in Step 4 is 100% faithful to the definition even when $A$ is exponential in the binary input length of `SUBSET-SUM`.
   - The witness $g$ in Step 4 is integer-valued with $\kappa = 0$ (strongest possible for completeness), while the Step 3 counterexample violates supermodularity itself, ruling out expressibility over arbitrary $\mathbb{R}$-valued (or even $\mathbb{R} \cup \{-\infty\}$-valued, via `ZCJ` Thm. 3.6) quadratic supermodular functions.
3. **Important historical verification (`arXiv:0811.1885v1` vs. *DAM* 2009 VoR):**
   - Note that `arXiv:0811.1885v1` (Nov 2008, p. 12) contained an erroneous Corollary 3.15 / Proposition 3.16 attempting to apply the **4-ary** characterization `Sep` (Theorem 3.14) to arbitrary **$n$-variable degree-4** polynomials from Gallo & Simeone (1989) to claim $\mathsf{coNP}$-completeness. In the published *Discrete Applied Mathematics* 157(15) (2009) version (and Oxford author copy), that false claim was retracted and replaced with the explicit open statement (*"At the moment, the complexity of the recognition problem for submodular polynomials of degree 4 that are expressible by binary submodular polynomials is open"*), which is precisely what de Nijs et al. (*JAIR* 2016 §3.3.1, p. 692) cite.
   - `PROOF.md` does **not** use 4-ary `Sep` at all; it proves $\mathsf{coNP}$-hardness on $n$-variable degree-4 polynomials from scratch via an explicit, valid $K = 4A + 1$ quadratic supermodular gadget $g$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Preliminaries 1–3 (L29–49) — VERIFIED SOUND:**
   - Preservation of supermodularity under $\max_{\mathbf{w} \in \{0,1\}^K} g(\mathbf{p}, \mathbf{w}) + \kappa$: exact 3-line proof.
   - Quadratic supermodularity $\iff \beta_{ij} \ge 0$: exact (matches `ZCJ 2009` p. 6 / Fisher–Nemhauser–Wolsey 1978).
   - Discrete hinge identities **(I1)** $\sum_{t=0}^{A-1} h(S - t - 1) = \frac{S(S-1)}{2}$ ($0 \le S \le A$), **(I2)** $h(S - t) - h(S - t - 1) = [S \ge t + 1]$, and **(I3)** $h(S - t + 1) - 2h(S - t) + h(S - t - 1) = [S = t]$: all three verified identically for all boundary and interior integers.

2. **Step 1 (Degenerate / trivial edge cases, L55–61) — VERIFIED SOUND:**
   - Stripping $a_i = 0$ leaves attainable subset sums invariant; $b = 0$, $b = A$, $b < 0$, $b > A$, and $n \le 1$ are decided in polynomial time and mapped to $f_{\mathrm{YES}} = p_1 p_2 p_3 p_4 = \max_{w \in \{0,1\}} w(p_1 + p_2 + p_3 + p_4 - 3)$ (degree 4, expressible) and $f_{\mathrm{NO}} = -p_1 p_2 p_3 p_4$ (degree 4, $\Delta_{34}$ at $(1,1,\cdot,\cdot)$ equals $-1 < 0$, not supermodular, hence not expressible).

3. **Step 2 (Degree-4 polynomial reduction $\mathcal{F}_{a,b}$, L63–81) — VERIFIED SOUND:**
   - For $n \ge 2$, $a_i \in \mathbb{Z}_{\ge 1}$, $A = \sum a_i \ge 2$, $1 \le b \le A - 1$:
     $$\mathcal{F}_{a,b}(\mathbf{x}, y, z) = A^2 S(\mathbf{x})(S(\mathbf{x}) - 1) + A^2 S(\mathbf{x})(y + z) + y z \bigl((S(\mathbf{x}) - b)^2 - 1\bigr).$$
   - Multilinear expansion using $x_i^2 = x_i$ verified term-by-term: exact match on all 7 groups of terms.
   - Degree is **exact 4** ($2 a_1 a_2 \ge 2 > 0$ on $x_1 x_2 y z$); monomial count $\le 4n + 1 + 2\binom{n}{2} = n^2 + 3n + 1$; every integer coefficient satisfies $|c| < A^4$ for all $A \ge 2$ (checked explicitly at $A = 2$ as well: $|a_i^2 - 2ba_i| \le 2(A-1)^2 < 2A^2 < A^4$). Construction time is $O(n^2 \cdot \mathrm{poly}(\log A))$, polynomial in the binary encoding length of `SUBSET-SUM`.

4. **Step 3 (NO-instance soundness, L83–93) — VERIFIED SOUND:**
   - If $S(\mathbf{x}^*) = b$, the mixed difference $\Delta_{yz} \mathcal{F}_{a,b}(\mathbf{x}^*) = 0 + 0 + ((b - b)^2 - 1) = -1 < 0$, so $\mathcal{F}_{a,b}$ is not supermodular, hence not expressible (Preliminary 1).

5. **Step 4 (YES-instance completeness, L95–138) — VERIFIED SOUND:**
   - If $S(\mathbf{x}) \neq b$ for all $\mathbf{x} \in \{0, 1\}^n$, defining $c_t = (t - b)^2 - 1$ ($t \neq b$) and $c_b = 0$ satisfies $0 \le c_t \le (A - 1)^2 - 1 = A^2 - 2A < A^2$ and $0 < A^2 - c_t \le A^2$ for all $t \in \{0, \dots, A\}$.
   - Every pairwise coefficient of $g(\mathbf{x}, y, z, \mathbf{w})$ ($K = 4A + 1$ auxiliaries) is verified $\ge 0$ (`c_t a_i >= 0`, `c_t >= 0`, `(A^2 - c_t) a_i > 0`, `A^2 - c_t > 0`, all other pairs including all aux-aux and original-original pairs `= 0`).
   - Independent maximization over $\mathbf{w}$ gives $\Phi(S, y, z)$ with exact evaluation verified across all 4 settings of $(y, z) \in \{0, 1\}^2$ and all boundary values $S \in \{0, 1, b-1, b, b+1, A\}$:
     - $(0, 0)$: $u_A$ gives $h(S - A - 1) = 0$; $0 \le t \le A - 1$ sum to $2A^2 \sum h(S-t-1) = A^2 S(S-1)$ by (I1).
     - $(1, 0)$ and $(0, 1)$: $u_A$ difference gives $[S \ge A + 1] = 0$; $0 \le t \le A - 1$ sum to $A^2 \sum [t \le S - 1] = A^2 S$ by (I2).
     - $(1, 1)$: $\Delta_{yz} \Phi(S) = \sum_{t=0}^A c_t [S = t] = c_S$ by (I3) (crucially including $t = A$ for $S = A$!).
   - Since $S(\mathbf{x}) \neq b$ everywhere, $c_{S(\mathbf{x})} = (S(\mathbf{x}) - b)^2 - 1$, yielding $\max_{\mathbf{w} \in \{0,1\}^{4A+1}} g(\mathbf{x}, y, z, \mathbf{w}) = \mathcal{F}_{a,b}(\mathbf{x}, y, z)$ identically.

6. **Step 5 (Submodular minimization dual corollary, L141–143) — VERIFIED SOUND:**
   - Direct from $-\max_{\mathbf{w}} g = \min_{\mathbf{w}} (-g)$ and $g$ supermodular $\iff -g$ submodular.

---

## 3. Strict L15 Ruling (Non-Promise vs. Promise) & Verifier Honesty

- **Explicit L15 Ruling on Non-Promise vs. Promise:** **PASSES strict L15 unconditionally.**
  - Both *JAIR* 2016 §3.3.1 p. 692 (*"whether the recognition of expressible functions is easier than the general supermodularity recognition problem"*, directly contrasted with $\mathsf{P}$-recognizable subclasses like polar/unimodular functions on arbitrary inputs) and `TARGET.md` L31 (*"Given a pseudo-Boolean function $f : \{0, 1\}^n \to \mathbb{Q}$ as a multilinear polynomial of degree $d \ge 4$, is deciding whether $f$ is expressible..."*) — as well as the published *DAM* 2009 open problem statement — unambiguously pose the **non-promise** recognition problem (`EXPRESSIBLE-SUPERMOD-4`: arbitrary degree-4 multilinear input, decide membership in $\mathsf{Expressible}$).
  - `PROOF.md` settles this exact non-promise problem completely (proving $\mathsf{coNP}$-hardness, so expressibility recognition is **not** strictly easier than general supermodularity recognition unless $\mathsf{P} = \mathsf{NP}$), while Section 4 honestly and explicitly disclaims (1) polynomial-size auxiliary bounds $K = \mathrm{poly}(\text{input size})$, (2) the promise version where $f$ is guaranteed supermodular in advance, and (3) exact upper-bound placement ($\mathsf{coNP}$ vs. $\Sigma_2^p$).
- **Verifier honesty:** `notes/verify_expressible_conp.py` is 100% honest, pure exact-integer Python (`ast`, `sys`, `+`/`-`/`*` only, zero floats), checking identities, multilinear expansions, coefficient bounds, brute-force $\max_{\mathbf{w}} g$ at $A = 2$, exact quadratic supermodularity of $g$, and exhaustive supermodularity tables across 5 YES and 7 NO `SUBSET-SUM` instances without shortcuts.

---

## 4. Non-Blocking Nits (`N1`–`N3`)

- **`N1` (Historical clarification on `arXiv:0811.1885v1` vs. *DAM* 2009):** Add a brief 2-sentence remark noting that `arXiv:0811.1885v1` p. 12 contained a retracted Proposition 3.16 (which erroneously applied the 4-ary `Sep` criterion to $n$-variable degree-4 polynomials), and that the published *DAM* 157(15) (2009) version explicitly left the degree-4 recognition problem open (as cited by *JAIR* 2016 p. 692). (Important context for Gate 2/3 watchers as well.)
- **`N2` (Verifier polish):** In `notes/verify_expressible_conp.py`, brute-force $\max_{\mathbf{w}} g$ is run on $a = [1, 1], b = 1$ (verifying $\max_{\mathbf{w}} g = \Phi$, though $S = b$ is attained); optionally also brute-force the reduced zero-omitted $g$ on a genuine NO-instance of `SUBSET-SUM` such as $a = [2, 2], b = 1$ ($11$ non-zero auxiliaries, $2^{11} = 2048$ states) to check `max_g_bruteforce == eval_poly` end-to-end.
- **`N3` (Routing & Gate 2/3 clearance):** `TARGET.md` (`status: screened`, `owner: scout-3`) and root `verify.py` promotion await independent Gate 2 / Gate 3 clearance (not read during this blind audit).
