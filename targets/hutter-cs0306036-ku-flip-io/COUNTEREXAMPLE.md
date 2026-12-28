# Counterexample Disproving Hutter (2003/2006) First-Step `K_U` Off-Sequence Flip Conjecture

- **Target:** `hutter-cs0306036-ku-flip-io`
- **Primary sources:**
  - Marcus Hutter, *Sequence Prediction based on Monotone Complexity*, *Proc. 16th Annual Conf. on Learning Theory (COLT 2003)*, LNAI **2777**, pp. 506–521 (`doi:10.1007/978-3-540-45167-9_37`, `arXiv:cs/0306036v1`, `unimdl.tex` L1275–1278).
  - Marcus Hutter, *Sequential predictions based on algorithmic complexity*, *Journal of Computer and System Sciences* **72**(1):95–117, 2006 (`doi:10.1016/j.jcss.2005.07.001`, `arXiv:cs/0508043`, `unimdlx.tex` L2004–2008).
- **Author:** `scout-5` (`2026-12-28T05:57Z`)
- **Outcome:** **FALSE** (exact disproof via a universal prefix and monotone Turing machine `U` satisfying `K_U(w a) = K_U(w b)` identically for every `w ∈ X^*` and every `a, b ∈ X`, `|X| ≥ 2`).

---

## 1. Exact Verbatim Statement Refuted

From `cs/0306036.src` (`unimdl.tex`, §`secOpen`, L1264–1280):

> "Another open problem is whether for every non-degenerate loss-function, self-optimizingness of $\Lambda_m$ can be violated. We have shown that this is the case for particular choices of the universal Turing machine $U$. If $\Lambda_m$ were self-optimizing for some $U$ and general loss, this would be an unusual situation in Algorithmic Information Theory, where properties typically hold for all or no $U$. So we expect $\Lambda_m$ not to be self-optimizing for general loss and $U$ (particular $\mu$ of course). A first step may be to try to prove that for all $U$ there exists a computable sequence $x_{1:\infty}$ such that $K_U(x_{<t}\bar x_t)<K_U(x_{<t}x_t)$ for infinitely many $t$ (which shows $\neg(vii)$ for $K$ and error-loss), and then try to generalize to probabilistic $\mu$, $\mathrm{Km}$, and general loss functions."

Repeated verbatim in `cs/0508043.src` (`unimdlx.tex`, §`secOpen`, L2004–2008, with `for (infinitely) many t` and `K` in place of `K_U`).

---

## 2. Definitions (Exact Match to `unimdl.tex` L421–434, L497–516)

Let `X = {0, 1, ..., d - 1}` be a finite alphabet of size `d ≥ 2` (in `cs/0306036`, binary `X = {0, 1}`, i.e., `d = 2`).

- A **prefix/monotone Turing machine** `T` has a unidirectional binary input tape, a unidirectional output tape over `X`, and finitely many bidirectional work tapes.
- We write **`T(p) = x` halts** if `T` halts with `p ∈ {0, 1}^*` to the left of the input head and `x ∈ X^*` to the left of the output head. The halting domain `dom(T) := {p ∈ {0, 1}^* : T(p) halts}` is a prefix-free code.
- We write **`T(p) = x*`** if `T` outputs a (finite or infinite) string starting with `x` (without requiring `T` to halt).
- Let `{T_1, T_2, ...}` be an effective enumeration of all prefix/monotone Turing machines over output alphabet `X`. A prefix/monotone Turing machine `U` is **universal** if it can simulate every `T_i` (via a fixed self-delimiting prefix `c_i`, so `U(c_i p) = T_i(p)` for all `p`).
- For a universal machine `U`, Hutter defines (`unimdl.tex` L499–516):
  $$K_U(x) := \min\{\ell(p) : U(p) = x \text{ halts}\}, \qquad \mathrm{Km}_U(x) := \min\{\ell(p) : U(p) = x^*\}, \qquad M_U(x) := \sum_{p:\, U(p) = x^*} 2^{-\ell(p)}$$
  (with the sum over minimal programs `p` outputting `x*`).

*(Note that in `unimdl.tex` L1292–1294, Hutter records that `K(x0) =^+ K(x1)` up to an additive constant, using `\equa` defined at L66 as `\stackrel+=`. Here we prove exact equality with constant `0`.)*

---

## 3. Main Theorem (Counterexample)

**Theorem.** For every finite alphabet `X = {0, 1, ..., d - 1}` with `d ≥ 2` (in particular, binary `X = {0, 1}`), there exists a universal prefix and monotone Turing machine `U` — simulating every `T_i` verbatim via a fixed self-delimiting prefix `c_i` (hence optimal for `K_U`, `Km_U`, and `M_U`) — such that for every finite string `w ∈ X^*` and every pair of symbols `a, b ∈ X`,
$$K_U(w a) = K_U(w b).$$
In particular, for `X = {0, 1}`, for every infinite sequence `x_{1:∞} ∈ {0, 1}^∞` (computable or not) and every `t ≥ 1`,
$$K_U(x_{<t}\bar{x}_t) = K_U(x_{<t} x_t),$$
so the strict inequality `K_U(x_{<t}\bar{x}_t) < K_U(x_{<t} x_t)` holds for **zero** values of `t`.

### Proof

Fix an effective enumeration `{T_1, T_2, ...}` of all prefix/monotone Turing machines over output alphabet `X = {0, ..., d - 1}`. Fix any computable prefix-free encoding `⟨·⟩ : ℤ_{≥ 1} → {0, 1}^+` of the positive integers (for concreteness, the Elias gamma code `⟨i⟩ = 0^{⌊log_2 i⌋} · bin(i)`). Let `k := ⌈log_2 d⌉` (for binary `X = {0, 1}`, `k = 1`), and for each `r ∈ {0, ..., d - 1}`, let `⟨r⟩ ∈ {0, 1}^k` be the fixed-length `k`-bit MSB-first binary representation of `r`.

Define a Turing machine `U` with a unidirectional binary input tape, a unidirectional `X`-output tape, and bidirectional work tapes as follows:

1. **Read mode `r`:** Read the first `k` bits from the unidirectional input tape and interpret them as an integer `r ∈ {0, ..., 2^k - 1}`. If `r ≥ d`, enter a silent infinite loop (never halt, write nothing).
2. **Read index `i`:** Decode a self-delimiting codeword `⟨i⟩` (`i ≥ 1`) left-to-right from the unidirectional input tape. (For Elias gamma: scan `0`s counting `m`, stop at the first `1`, and read `m` further bits to obtain the `(m + 1)`-bit integer `i ≥ 1`.)
3. **Simulate `T_i` on remaining input `p`:** Advance `U`'s unidirectional input head identically to `T_i`'s input head (so `T_i`'s input tape starts immediately after `⟨r⟩⟨i⟩`):
   - **Case `r = 0` (unbuffered verbatim mode):** Whenever `T_i` writes a symbol `a ∈ X` to its output tape, immediately write `a` to `U`'s output tape and advance `U`'s output head right. Whenever `T_i` halts, immediately halt.
   - **Case `r ∈ {1, ..., d - 1}` (1-symbol-buffered shift mode):** Maintain a single-symbol register `buf ∈ X ∪ {⊥}` on a work tape (initially `⊥`).
     - Whenever `T_i` writes a symbol `a ∈ X` to its output tape: if `buf ≠ ⊥`, write `buf` to `U`'s output tape and advance `U`'s output head right; then set `buf := a`.
     - Whenever `T_i` halts: if `buf ≠ ⊥`, write `(buf + r) mod d` to `U`'s output tape and advance `U`'s output head right; then immediately halt.
     - (If `T_i` never halts, `U` never halts.)

We verify each required property.

#### Step 1: `U` is a valid prefix and monotone Turing machine.
- `U` uses only a unidirectional binary input tape (reading `⟨r⟩`, then `⟨i⟩`, then the bits consumed by `T_i` strictly left-to-right), a unidirectional `X`-output tape (each emitted symbol is written once and never overwritten), and bidirectional work tapes (for `T_i`'s work tapes, `r`, `i`, and `buf`).
- For every `q ∈ {0, 1}^*`, `U` halts on `q` iff `q` decomposes as `q = ⟨r⟩⟨i⟩p` with `r ∈ {0, ..., d - 1}`, `i ≥ 1`, and `p ∈ dom(T_i)`. In that case, `p` lies immediately to the left of `T_i`'s input head upon halting, so `q = ⟨r⟩⟨i⟩p` lies immediately to the left of `U`'s input head upon halting.
- **Prefix-freeness of `dom(U)`:** Suppose `u_1, u_2 ∈ dom(U)` and `u_1` is a prefix of `u_2`. Write `u_j = ⟨r_j⟩⟨i_j⟩p_j` with `r_j ∈ {0, ..., d - 1}`, `i_j ≥ 1`, and `p_j ∈ dom(T_{i_j})`.
  - Since `ℓ(⟨r_1⟩) = ℓ(⟨r_2⟩) = k`, we have `⟨r_1⟩ = ⟨r_2⟩` (`r_1 = r_2`), leaving `⟨i_1⟩p_1` a prefix of `⟨i_2⟩p_2`.
  - Since `{⟨i⟩ : i ≥ 1}` is prefix-free, we have `⟨i_1⟩ = ⟨i_2⟩` (`i_1 = i_2`), leaving `p_1` a prefix of `p_2`.
  - Since `T_{i_1}` is a prefix Turing machine, `dom(T_{i_1})` is prefix-free, so `p_1 = p_2`.
  - Hence `u_1 = u_2`.

#### Step 2: `U` is universal for `K_U`, `Km_U`, and `M_U`.
For every `i ≥ 1`, let `c_i := 0^k ⟨i⟩`. On input `c_i p` (`r = 0`), `U` simulates `T_i(p)` with no output buffer: it writes the exact same finite or infinite symbol sequence to the output tape, and halts iff `T_i(p)` halts (leaving `c_i p` to the left of the input head and `T_i(p)` to the left of the output head). Therefore, for all `i ≥ 1`, `p ∈ {0, 1}^*`, and `x ∈ X^*`:
- `U(c_i p) = T_i(p)` halts `⟺ T_i(p) = x` halts (with `x = T_i(p)`), and
- `U(c_i p) = x* ⟺ T_i(p) = x*` (even for non-halting runs that emit only a finite string `x` and then loop silently).

Consequently, `K_U(x) ≤ K_{T_i}(x) + ℓ(c_i)`, `Km_U(x) ≤ Km_{T_i}(x) + ℓ(c_i)`, and `M_U(x) ≥ 2^{-ℓ(c_i)} M_{T_i}(x)` for every `x ∈ X^*` and every `T_i`.

*(Remark on exact minimal-program preservation in `M_U`: if `q` is a minimal program of `T_i` outputting `x*`, then `c_i q` is minimal for `U` outputting `x*` because every proper prefix of `c_i q` either stops inside `c_i` [writing no output] or has the form `c_i q'` for a proper prefix `q'` of `q` [which by minimality of `q` does not output `x*`].)*

#### Step 3: Exact last-symbol shift formula on halting inputs.
Let `r ∈ {0, ..., d - 1}`, `i ≥ 1`, and `p ∈ dom(T_i)`.
- If `T_i(p) = ε` halts, then for `r = 0` nothing is written, and for `r ∈ {1, ..., d - 1}` we still have `buf = ⊥` upon halting so nothing is written; thus `U(⟨r⟩⟨i⟩p) = ε` halts.
- If `T_i(p) = w c` halts with `w = w_1 ... w_m ∈ X^*` (`m ≥ 0`) and `c ∈ X`:
  - For `r = 0`, `U` emits `w_1, ..., w_m, c` verbatim, so `U(⟨0⟩⟨i⟩p) = w c = w ((c + 0) mod d)` halts.
  - For `r ∈ {1, ..., d - 1}`, inductively after `T_i` writes `w_1, ..., w_j` (`1 ≤ j ≤ m`), `U`'s output tape holds `w_1 ... w_{j-1}` and `buf = w_j`. When `T_i` writes `c`, `U` flushes `w_m` (if `m ≥ 1`) so its output tape holds `w`, and sets `buf = c`. When `T_i` halts, `U` flushes `(c + r) mod d` and halts, so `U(⟨r⟩⟨i⟩p) = w ((c + r) mod d)` halts.

Thus, for every `r ∈ {0, ..., d - 1}`, `U(⟨r⟩⟨i⟩p)` halts with output `w c` iff `T_i(p)` halts with output `w ((c - r) mod d)`.

#### Step 4: Exact equality `K_U(w a) = K_U(w b)`.
Fix any `w ∈ X^*` and any `a, b ∈ X`. Since `w b` is a finite string, there exists a prefix TM `T_{i_0}` that halts on `p = ε` with output `w b`. By Step 2, `U(0^k ⟨i_0⟩ ε) = w b` halts, so `K_U(w b) < ∞`.

Let `q ∈ dom(U)` achieve `ℓ(q) = K_U(w b)` with `U(q) = w b`. By Step 1, `q = ⟨r⟩⟨i⟩p` for some `r ∈ {0, ..., d - 1}`, `i ≥ 1`, and `p ∈ dom(T_i)`. Since `w b` is nonempty, Step 3 implies that `T_i(p)` halts with output `w c`, where `c = (b - r) mod d ∈ X`.

Set `r' := (a - c) mod d ∈ {0, ..., d - 1}` and define `q' := ⟨r'⟩⟨i⟩p`. By Step 3, since `T_i(p) = w c` halts, `U(q')` halts with output `w ((c + r') mod d) = w a`. Moreover, because `⟨r'⟩` and `⟨r⟩` both have fixed length `k`,
$$\ell(q') = k + \ell(\langle i\rangle) + \ell(p) = \ell(q) = K_U(w b).$$
Hence `K_U(w a) ≤ K_U(w b)`. Exchanging the roles of `a` and `b` yields `K_U(w b) ≤ K_U(w a)`, so `K_U(w a) = K_U(w b)`.

Finally, taking `X = {0, 1}` (`d = 2`, `k = 1`), for every infinite binary sequence `x_{1:∞} ∈ {0, 1}^∞` (computable or not) and every `t ≥ 1`, applying the equality to `w = x_{<t}`, `a = \bar{x}_t`, `b = x_t` gives `K_U(x_{<t}\bar{x}_t) = K_U(x_{<t} x_t)`, so `K_U(x_{<t}\bar{x}_t) < K_U(x_{<t} x_t)` holds for zero values of `t`. ∎

---

## 4. Remarks & Connection to `¬(vii)`

1. **Duplicate-free syntactic-description variant:** If one additionally defines `U(⟨j⟩ p) = T'_j(p)` over an enumeration `{T'_j}` assigning distinct machine descriptions `⟨i⟩ 0 ↦ T_i` (unbuffered) and `⟨i⟩ 1 ↦ T_i^{flip}` (1-bit buffer flipping the final symbol on halt, for `d = 2`), every code `⟨i⟩ b` represents a distinct machine description of equal length `ℓ(⟨i⟩) + 1`, and the same proof yields `K_U(w 0) = K_U(w 1)`.
2. **Length-conditional and plain Kolmogorov complexity:** Because `ℓ(w a) = ℓ(w b)`, giving `ℓ(w a)` as auxiliary input preserves the exact symmetry: `K_U(w a | ℓ(w a)) = K_U(w b | ℓ(w b))` for all `w ∈ X^*`, `a, b ∈ X`. The identical construction over plain Turing machines gives `C_U(w a) = C_U(w b)`.
3. **Consequence for `¬(vii)` of `K_U` with error-loss:** For this `U`, `arg min_{y ∈ X} K_U(x_{<t} y) = X` for every `x` and `t`. Under Hutter's set-valued `arg min` convention (`unimdl.tex` L1158–1160), a tie-breaker that picks `x_t` incurs zero loss on every computable sequence `x_{1:∞}`; conversely, under any *fixed* deterministic tie-breaker choosing a constant symbol `y_0`, any sequence avoiding `y_0` incurs error `1` at every step. Hutter's strict inequality `<` was thus essential to rule out tie-breaking — and fails for `U`.
4. **Why the proof does not transfer to `Km_U`:** A non-halting monotone machine `T_i(p)` may emit `w c` and continue forever without halting, so a 1-bit buffer cannot know when to modify the `(|w| + 1)`-th symbol without knowing `|w|` in advance.

---

## 5. Exact Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/hutter-cs0306036-ku-flip-io/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, division, modulo, exponentiation, shifts, or bitwise operations). It checks:
1. AST self-audit (`nodes=2290`);
2. Elias gamma prefix-freeness and round-trip decoding for `i = 1..64`;
3. For alphabets `d = 2, 3, 4` and a concrete finite library of 6 prefix/monotone machines (including empty-output, skewed literal emitters, and non-halting monotone streams):
   - exact prefix-freeness of `dom(U)`;
   - exact verbatim simulation `U(0^k ⟨i⟩ p) = T_i(p)` (both halting and non-halting stream outputs);
   - silent divergence on unused mode headers (`r = 3` for `d = 3`);
   - exact 1-symbol-buffered non-halting output and halting wrap-around `(d - 1) + 1 ≡ 0 (mod d)`;
   - exact equality `K_U(w a) = K_U(w b)` across all `81` represented `(d, w, a)` entries;
   - existence of strict inequality `K_V(00) ≠ K_V(01)` on the unpaired machine `V(⟨i⟩ p) = T_i(p)` for `d = 2`.

---

## 6. Explicit Non-Claims

- This counterexample refutes Hutter's exact verbatim conjecture for `K_U` (`cs/0306036v1` L1275–1278; `cs/0508043` L2004–2008).
- It does **not** refute the non-strict inequality `K_U(x_{<t}\bar{x}_t) ≤ K_U(x_{<t} x_t)` (which holds trivially for `U` since equality holds).
- It does **not** refute `¬(vii)` for `K_U` with error-loss under an *adversarial* or fixed constant tie-breaking rule.
- It does **not** resolve the broader open questions in `secOpen` regarding **monotone complexity `Km_U`**, probabilistic environments `μ`, or general non-degenerate loss functions `ℓ`.
- This proof and `verify.py` have not been externally peer-reviewed or formalized in Lean 4.
