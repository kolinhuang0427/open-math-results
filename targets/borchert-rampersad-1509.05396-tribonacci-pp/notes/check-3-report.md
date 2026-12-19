# Independent Verification Report (`check-3`)

- **Target:** `targets/borchert-rampersad-1509.05396-tribonacci-pp/`
- **Source:** Adam Borchert and Narad Rampersad, *"Words with many palindrome pair factors"*, `arXiv:1509.05396v1` (*EJC* **22**(4), `#P4.23`, 2015, `doi:10.37236/5583`), Section 5 Conclusion (L841–843)
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (0 defects; completely self-contained, elementary, zero-Walnut proof)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `1509.05396.src` (`paper.tex`):
- L49–72: exact definitions of palindromic length (empty word $\varepsilon$ is a palindrome), palindrome pair (palindromic length $\le 2$), and property **PP** (for infinitely many $n$, every length-$n$ factor of $\mathbf{w}$ is a palindrome pair).
- L841–843 (only occurrence of `Tribonacci` in the paper):
  ```latex
  \begin{conjecture}
  The Tribonacci word does not have property {\bf PP}.
  \end{conjecture}
  ```
- Exact-statement settlement: proves every length-$n$ factor of $\mathbf{tr}$ is a palindrome pair iff $n \in \{1, 2, 4\}$ (and every $n \ge 14$ has a 2-gap-free factor), directly proving the conjecture verbatim (invariant under alphabet relabeling).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (L1–154)

- **Basic Facts 1–4 (L15–31):** Sound. Local `22`-/`11`-/`12`-/`21`-freeness, left-to-right injectivity of $\tau$, palindrome reflection $(\tau(z)0)^R = \tau(z^R)0$ (checked base and all 3 letters), codeword boundary indexing (`0` occurs precisely at $\{i_0, \dots, i_m\}$; tiny harmless notation note: L26 writes $w_1 \cdots w_m$ then uses 0-indexed Python slices `w[0:r]`, `w[s:m]`, `w[r]`, `w[r+1:s]`, completely unambiguous), and the `22`-freeness length bounds ($|\tau(z')| \le 3 \implies |z'| \le 2$; $|\tau(z'')| \le 2 \implies |z''| \le 1$).
- **Lemma 1 (L35–68):** Sound across every boundary case:
  - (1) `P=ε, Q≠ε`; `P≠ε, Q=ε` (incl. `r=m`); `P≠ε, Q≠ε` (`i_r+1 <= i_s → r < s`, `|τ(w[r:s])| = |z|+1 <= 3 → |w[r:s]| <= 2`).
  - (2) `P=1`; `P=ε`; `|P|>=2` (`P = 1P'1`, `P'` nonempty ending at `i_r` before `1` in `τ(w[r])=01`, incl. `r=0` and `r=m-1`; both `Q=ε` and `Q≠ε` incl. `r+1=s`, giving `|z'| = 1 + |w[r+1:s]| <= 2`).
  - (3) Exact symmetric argument replacing `1` by `2` and `τ(0)=01` by `τ(1)=02`.
- **Lemma 2 (L71–96):** Sound. Recurrence $A_{k+1}=A_k+B_k, B_{k+1}=A_k+C_k, C_{k+1}=A_k \implies A_k \ge B_k \ge C_k \ge 1$; $y_{k+1} = \tau(y_k)0 = p_k y_k \implies |y_{k+1}| = |y_k| + A_k$; induction on $k$ splitting $s' = r \cdot \tau(x_{k,j})$ cleanly covers $|r|=1$ (Lemma 1(1)) and $|r|=2$ (`c_{k,j}=0` → Lemma 1(2), `c_{k,j}=1` → Lemma 1(3)) for all $j' \in \{0, \dots, A_{k+1}-1\}$.
- **Main Theorem Tiling (L100–154):** Sound. All 12 seeds verified directly from `PROOF.md` L108–119 (lengths `14..25`, exact Parikh vectors, `0u_i ∈ Fac(τ^8(0))`, 2-gap-free); step diffs `(1,0,0)` (gap 0), `(0,1,0)` (overlap $A_k - B_k \ge 0$), `(1,-1,1)` (overlap $B_k - C_k \ge 0$); wraparound $\mathrm{vec}(u_{12}) = (14,7,4) = \mathrm{vec}(\tau(u_1))$ gives exact abutment $\max I_k(u_{12}) + 1 = \min I_{k+1}(u_1)$; strictly increasing $\min I_k(u_1)$ from `14` to $\infty$ covers all $n \ge 14$. All 10 small non-PP witnesses (`n = 3, 5..13`) verified in `τ^8(0)`. Lengths `n ∈ {1, 2, 4}` have all `2n+1` Tribonacci factors (also identical in `τ^8(0)` and `τ^12(0)`) being palindrome pairs.

Zero defects found.

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/borchert-rampersad-1509.05396-tribonacci-pp/verify.py` (197 lines).
- External AST / token audit: `AST_BAD= [] DIV= [] FLOAT_LIT= []` (completely clean).
- Command: `.venv/bin/python -B -W error -u targets/borchert-rampersad-1509.05396-tribonacci-pp/verify.py` (exit `0`):
  ```
  PASS: small lengths n=1..13 (PP iff n in {1,2,4}; explicit witnesses in tau^8(0))
  PASS: all 12 seeds verified (0u_i in tau^8(0), Parikh vectors, 2-gap-free)
  PASS: exact Parikh differences and wraparound vec(u_12) == vec(tau(u_1))
  PASS: A_k >= B_k >= C_k >= 1 and y_{k+1} = p_k y_k for k=0..9
  PASS: explicit Lemma 2 construction verified in tau^11(0), zero-gap coverage [14..169]
  PASS: Lemma 1 sanity-checked on (R0, L1, L2) counts=[499, 311, 145]
  PASS: palindrome reflection identity verified on all 3^0..3^6 words
  ALL SUITES PASSED
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_br1509_verify.py` (all 12 seeds and 10 small witnesses transcribed directly from `PROOF.md`, checking `n∈{1,2,4}` factor stabilization `τ^8→τ^12`, tiling for `k=0..15`, explicit Lemma 2 containment in `τ^12(0)` for `k=0..3` and 2-gap-freeness for `k=0..2`, and distinct Lemma 1 checks on `τ^10(0)`).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_br1509_verify.py` (exit `0`):
```
[OK] Self AST check: zero float/complex/Div/Pow/pow
[OK] All 12 PROOF.md seeds (lengths, Parikh, diffs, wraparound, 0u_i in tau^8(0), 2-gap-free) verified
[OK] Small lengths n=1..13 verified (n in {1,2,4} all 2n+1 factors PP & stable tau^8->tau^12)
[OK] Arithmetic zero-gap tiling verified for k=0..15 (k=0..3 covers [14..169])
[OK] Explicit Lemma 2 factors verified: c_{k,j} w_{k,j} in tau^12(0) (k=0..3) and 2-gap-free (k=0..2)
[OK] Distinct Lemma 1 checks on tau^10(0) len 2..15: R0=14, L1=9, L2=4
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
