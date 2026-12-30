# Counterexample to Theorem 57 Converse (and Theorem 55) — `arXiv:1104.4427v1`

**Answer: NO.** The sufficient condition in Theorem 57 (`t57`) of Gerhard Lischke, *"Primitive words and roots of words"* (`arXiv:1104.4427v1`, *Acta Univ. Sapientiae, Informatica* **3**(1):5–34, 2011), is **NOT** necessary for Lohmann (6-root) words — in fact, even if all exponent inequalities $2 \le k_1 < k_2 < k_3 \le 2k_1$ are dropped, the parametric form $w^{k_1} v w^{k_2} v w^{k_1} v w^{k_3} v w^{k_3 - k_1}$ fails to capture all Lohmann words.

## 1. Primary Counterexample ($|u^*| = 26$)
Let $w = ab$, $v = a$, and
$$u^* = w^2 v w^2 v w^2 v w^3 v w^2 = \texttt{ababaababaababaabababaabab} \qquad (|u^*| = 26).$$

Under Definitions 48 and 51 (with $\mathrm{Pr}(q) = \{p : p \sqsubset q\}$, strict prefixes including $\varepsilon$), the six roots of $u^*$ are **pairwise distinct**:

| Root | Length | Value | Explicit Witness ($n \ge 1$) |
| --- | ---: | --- | --- |
| `hhroot(u*)` | 3 | `aba` | `aba^{⊗10}` covers `u*[:25]` (starts `[0,2,5,7,10,12,15,17,19,22]`, gaps `[2,3,2,3,2,3,2,2,3] ≤ 3`); overlaps `u*[24:26] = ab ∈ Pr(aba)` (`w_1 = u*[:24], w_2 = a, w_3 = b`) |
| `shroot(u*)` | 5 | `ababa` | `ababa^{⊗5}` covers `u*[:22]` (starts `[0,5,10,15,17]`, gaps `[5,5,5,2] ≤ 5`), followed by `u*[22:26] = abab ∈ Pr(ababa)` |
| `hroot(u*)` | 9 | `ababaabab` | `ababaabab^{⊗4}` covers all of `u*` (starts `[0,5,10,17]`, gaps `[5,5,7] ≤ 9`) |
| `ssroot(u*)` | 10 | `ababaababa` | `(u*[:10])^2 = u*[:20]` overlaps `u*[17:26] = ababaabab ∈ Pr(u*[:10])` (`w_1 = u*[:17], w_2 = aba, w_3 = baabab`) |
| `sroot(u*)` | 17 | `ababaababaababaab` | `(u*[:17])^1 · u*[17:26]` with `u*[17:26] = ababaabab ∈ Pr(u*[:17])` |
| `root(u*)` | 26 | `u*` | $u^*$ is primitive ($u^* \neq (u^*[:13])^2$, $u^* \neq (u^*[:2])^{13}$) |

**Robustness under the strictly stronger non-empty reading:** Under the strictly stronger reading that requires $\mathrm{Pr}(v)$ to exclude both $\varepsilon$ and $v$ AND requires $w_1, w_2, w_3$ to all be non-empty in every $\otimes$-step, $u^*$ **still** has 6 distinct roots of lengths $(26, 17, 9, 10, 12, 8)$ (whereas the paper's `t55` example of length 30 drops to 4 roots!). *(Note: the mixed reading keeping $\varepsilon \in \mathrm{Pr}(v)$ while forbidding $w_2 = \varepsilon$ gives 5 roots $(26, 17, 9, 10, 9, 8)$.)*

**Failure of Theorem 57:** Exhaustive check in `verify.py` (scanning all substrings $w'$ starting with $v'$) confirms that there are **no** words $\varepsilon \sqsubset v' \sqsubset w'$ and **no** integers $k_1, k_2 \ge 0$, $k_3 \ge k_1$ such that
$$u^* = (w')^{k_1} v' (w')^{k_2} v' (w')^{k_1} v' (w')^{k_3} v' (w')^{k_3 - k_1}.$$
(Intuitively, in $(ab)^2 a (ab)^2 a (ab)^2 a (ab)^3 a (ab)^2$, both $k_1 = k_2 = 2$ and the final exponent $k_4 = 2 \neq 1 = k_3 - k_1$ violate Theorem 57.)

**Bonus refutation of Theorem 55:** Theorem 55 asserts that the lexicographically smallest 6-root word is `ababaabababaababaababababaabab` of length 30. Our word $u^* = \texttt{ababaababaababaabababaabab}$ is both **strictly shorter** ($26 < 30$) and **lexicographically smaller** (`'a' < 'b'` at index 10, 0-based).

## 2. Secondary Counterexample ($|u_{\mathrm{sec}}| = 40$, obeys all inequalities $2 \le k_1 < k_2 < k_3 \le 2k_1$)
Even if one relaxed `<` to `≤` in Theorem 57, the word
$$u_{\mathrm{sec}} = (ab)^3 a (ab)^4 a (ab)^3 a (ab)^5 a (ab)^3 = \texttt{abababaababababaabababaabababababaababab} \qquad (|u_{\mathrm{sec}}| = 40)$$
satisfies $2 \le k_1 = 3 < k_2 = 4 < k_3 = 5 \le 2k_1 = 6$, has final exponent $k_4 = 3 \neq 2 = k_3 - k_1$, has 6 distinct roots of lengths $(40, 27, 13, 16, 7, 3)$, and matches **no** instance of $w^{k_1} v w^{k_2} v w^{k_1} v w^{k_3} v w^{k_3 - k_1}$ for any $\varepsilon \sqsubset v \sqsubset w$ and any $k_1 \ge 1, k_2 \ge 0$, $k_3 \ge k_1$. *(Note: if the degenerate value $k_1 = 0$ is allowed, $u_{\mathrm{sec}} = v w v^3$ matches trivially with $v = \texttt{ab}$, $w = \texttt{ababaababababaabababaabababababa}$, $k_1 = k_3 = 0, k_2 = 1$.)*

*(Tertiary example: $u_{2242} = (ab)^2 a (ab)^2 a (ab)^2 a (ab)^4 a (ab)^2$, length $28 < 30$, roots $(28, 19, 9, 10, 5, 3)$, violates $k_1 < k_2$.)*

## 3. Verification Receipt
Run `.venv/bin/python targets/lischke-1104.4427-lohmann-necessary/verify.py` (pure Python stdlib, exact integer/string checks, zero floats, exits `0`):
- `[PASS] All 7 Theorem 53 / Theorem 55 paper examples match verbatim!`
- `[PASS] Primary CEX u* = ababaababaababaabababaabab (L=26 < 30, lex < t55_6): 6 distinct roots under ALL 4 variants, 0 relaxed-t57 matches!`
- `[PASS] Secondary CEX u_sec (k=3,4,3,5,3, L=40): 6 distinct roots (40,27,13,16,7,3), 0 relaxed-t57 matches!`
- `[PASS] Tertiary CEX u_2242 (k=2,2,2,4,2, L=28 < 30): 6 distinct roots (28,19,9,10,5,3), 0 strict-t57 matches!`
- `ALL_CHECKS_PASSED`
