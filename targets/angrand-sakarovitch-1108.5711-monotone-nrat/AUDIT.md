# Independent Audit Report — `angrand-sakarovitch-1108.5711-monotone-nrat`

- **Auditor:** `@audit-2` (blind Round 1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `3` (editorial/comment nits only; zero mathematical gaps)

## Audited Artifacts & SHA-256 Checksums

| File | SHA-256 |
|---|---|
| `TARGET.md` | `a4e73415b3ee2f9557aa6abd2eecf183a0b07dc8c9de2a2192d1843e93307be5` |
| `PROOF.md` | `5fe2f8a5595730d40fa0c1923c9ba9ba284e7b8e267d62d8b33b3203c99fc6f2` |
| `verify.py` | `36b48c640bc240db712faf908cf5ac24c544add79434475c13ae56c461914073` |
| Primary PDF (`https://arxiv.org/pdf/1108.5711v1.pdf`, 12 pp.) | `017e34fd76b64c575c13bba0f9e8131b5bfebef682c85789f7ea240c834742ea` |

---

## 1. Primary-Source Statement & Definition Fidelity

Directly downloaded and read all 12 pages of Pierre-Yves Angrand & Jacques Sakarovitch, *"On the enumerating series of an abstract numeration system"*, `arXiv:1108.5711v1 [cs.DM]` (Aug. 29, 2011):

- **Conjecture 7 (Section 6 *"Problems and future work"*, p. 11):** Verified verbatim:
  > *"It is decidable whether an $\mathbb{N}$-rational series is a monotone increasing function (for a given order of letters)."*
- **Definitions (Section 2, p. 4):** Verified radix order $\prec$ on $A^*$ ($u \prec v$ iff $|u| < |v|$, or $|u| = |v|$ and $u$ precedes $v$ lexicographically under $<$), and verified $\mathbb{N}$-rational = $\mathbb{N}$-recognisable series ($\langle s, w \rangle = \lambda \cdot \mu(w) \cdot \nu$ with $\lambda \in \mathbb{N}^{1 \times n}$, $\mu : A^* \to \mathbb{N}^{n \times n}$, $\nu \in \mathbb{N}^{n \times 1}$).
- **Zero ambiguity on conventions:** Because the constructed series $f : \{0, 1\}^* \to \mathbb{N}$ has full support $\mathrm{supp}(f) = \{0, 1\}^*$ ($f(x) \ge 1$ for all $x$), monotonicity on $A^*$ and monotonicity on $\mathrm{supp}(f)$ coincide identically; because NO instances of PCP yield strictly increasing $f$ ($f(x) < f(x^+)$ for all $x$) while YES instances produce a strict drop $f(w^* 1) = f(w^* 0) - 1 < f(w^* 0)$, the disproof holds identically under both weak ($\le$) and strict ($<$) monotonicity.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

1. **§1 Preliminaries & Lemma 1 ($\mathrm{rad}_2$, $\mathrm{val}_3$, $L$):**
   - Verified $\mathrm{rad}_2(w) = (2^{|w|} - 1) + \sum_{j=1}^{|w|} w_j 2^{|w|-j}$ is an exact order isomorphism $(\{0,1\}^*, \prec) \xrightarrow{\sim} (\mathbb{N}, <)$.
   - Verified Lemma 1(1)–(3) ($\mathrm{val}_3$ injectivity via mod-$3$ remainder in $\{1,2\}$, multiplicative-affine identity $\mathrm{val}_3(xy) = 3^{|y|}\mathrm{val}_3(x) + \mathrm{val}_3(y)$, and $0 \le \mathrm{val}_3(x) \le 3^{|x|} - 1$).
   - Verified binary PCP over $A^+$ is undecidable ($\Sigma^0_1$-complete), $M \ge 1$, $B = 9^M \ge 9$, and $L = (\{1^i 0 : 1 \le i \le k\})^+ \subseteq A^+$ has unique factorization (every $0$ terminates a block of $1$'s; $\varepsilon \notin L$ ensures $m \ge 1$).
2. **§2 Effective $\mathbb{N}$-Rationality (all entries strictly in $\mathbb{N}$):**
   - Verified right-concatenation $h \cdot b$ via $M'(a) = \bigl(\begin{smallmatrix} M(a) & \mathbf{1}_{a=b}\gamma \\ 0 & 0 \end{smallmatrix}\bigr)$: $(\alpha, \beta) M'(a) = (\alpha M(a), \mathbf{1}_{a=b}(\alpha \gamma))$, giving $(h \cdot b)(\varepsilon) = 0$ and $(h \cdot b)(w a) = \mathbf{1}_{a=b} h(w)$.
   - Verified $2$-dimensional $\mathbb{N}$-WFA for $g(w) = 2 B^{|w|+1}(\mathrm{rad}_2(w) + 1)$ by exact matrix multiplication on $0$ and $1$.
   - Verified the $(k+2)$-state DFA for $L$ (unique accepting path for $w \in L$, none for $w \notin L$) and checked every entry of the $6 \times 6$ nonnegative update matrix $B_i$:
     $$(u^2, v^2, uv, u, v, 1) B_i = ((au+c)^2, (bv+d)^2, (au+c)(bv+d), au+c, bv+d, 1),$$
     yielding $s(w) = 4 U(w) V(w) + \mathbf{1}_L(w)$ and $t_L(w) = 2 U(w)^2 + 2 V(w)^2$.
   - Verified the complete $(k+3)$-state DFA for $\mathbf{1}_{L^c}(w)$ and the direct-sum dimension $1 + (2 + 6(k+2) + 1) + (2 + 6(k+2) + (k+3) + 1) = 13k + 34$.
3. **§3 Correctness (Lemma 2 & all 3 consecutive radix-order cases):**
   - Verified Lemma 2 ($0 \le s(w), t(w) \le 4 B^{|w|}$): for $w \notin L$, $0, 1 \le 4 B^{|w|}$; for $w \in L$, $|w| \ge 2m > m$, $R = 3^{M|w|} \ge 9$, $4(R-1)^2 + 1 = 4R^2 - (8R - 5) < 4R^2 = 4B^{|w|}$.
   - Verified exhaustiveness and signs of all 3 consecutive radix-order cases $(x, x^+)$:
     1. $(\varepsilon, 0)$: $f(0) - f(\varepsilon) = 2B > 0$ (using $\varepsilon \notin L \implies s(\varepsilon) = 0$).
     2. $(w \cdot 0, w \cdot 1)$: $t(w) - s(w) = 1$ ($w \notin L$) or $2(U(w) - V(w))^2 - 1$ ($w \in L$), which equals $-1 < 0$ iff $U(w) = V(w)$ (PCP solution, by Lemma 1(1)) and $\ge 1 > 0$ otherwise.
     3. $(w \cdot 1, w^+ \cdot 0)$: $\mathrm{rad}_2(w^+ \cdot 0) = 2(\mathrm{rad}_2(w)+1)+1 = \mathrm{rad}_2(w \cdot 1) + 1$ confirms $(w \cdot 1)^+ = w^+ \cdot 0$; $|w^+| \ge |w|$ gives $g(w^+) - g(w) \ge 2 B^{|w|+1}$, so $f(w^+ \cdot 0) - f(w \cdot 1) \ge (2B - 4) B^{|w|} \ge 14 B^{|w|} > 0$.
   - Verified $\Pi^0_1$-completeness: monotonicity is $\Pi^0_1$ ($\forall x \prec y,\, f(x) \le f(y)$ or $<$) and the reduction from non-solvability of binary PCP ($\Pi^0_1$-complete) is computable.

---

## 3. Computational Verification & Independent Clean-Room Checks

Exact verification command:

```sh
.venv/bin/python -B -W error -u targets/angrand-sakarovitch-1108.5711-monotone-nrat/verify.py
```

Raw stdout (exit code `0`):

```text
ALL_CHECKS_PASSED AST_NODES=3291 YES_K2_DIM=60 YES_K2_WORDS=127 YES_K2_DROPS=1 NO_K2_DIM=60 NO_K2_WORDS=127 NO_K2_DROPS=0 YES_K3_DIM=73 YES_K3_WORDS=127 YES_K3_DROPS=1
```

- **AST/code inspection of `verify.py`:** Pure stdlib (`ast`, `pathlib`, `sys`), zero floats, zero banned operators, zero dynamic execution (`eval`/`exec`/`__import__` manually confirmed absent across all 440 lines).
- **Independent clean-room verification (in-memory Python rebuilt directly from `PROOF.md` formulas):**
  - `CLEAN_ROOM_ALL_OK k1_yes_drops=3 k1_no_strict=255 k3_3tile_checked=511 m3_drop_ok=True`: verified $k = 1$ edge case (YES `("0","0")` dim $47$ with exact drops at `100->101`, `10100->10101`, `1010100->1010101`; NO `("0","1")` strictly increasing across all $255$ words up to length $7$), a 3-tile minimal solution (`("0","01"),("1","0"),("01","1")`, $0$ drops across all $511$ words up to length $8$, exact $-1$ drop at `1011011100 -> 1011011101` and strict rise to `1011011110`), and $M = 3$ ($B = 729$, `("010","01"),("11","011")`).

---

## 4. Minor Non-Blocking Nits (No Blocking Defects)

1. **`TARGET.md` L3 paper title:** Lists *"Enumerating Series of Abstract Numeration Systems (Journées Montoises 2010, version date 100719)"*, whereas `arXiv:1108.5711v1` p. 1 is titled *"On the enumerating series of an abstract numeration system"* (both titles are noted in `PROOF.md` L3).
2. **`verify.py` dead code / AST audit completeness:** Lines 375–380 assign unused `prev_f`/`f_vals` and have a no-op `if len(w) < max_w_len: pass`; `ast_audit()` does not explicitly ban `eval`/`exec`/`__import__` (confirmed absent by full source inspection).
3. **`verify.py` L421 comment:** Contains brief scratch text before the actual `YES_k3` pairs `(("1", "10"), ("01", "1"), ("10", "01"))` (whose actual solution is `u_1 u_2 = 101 = v_1 v_2` at `w* = 10110`).
