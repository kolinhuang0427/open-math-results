# Adversarial Blind Audit — `burckel-dmtcs638-insitu-deg-k`

- **Auditor:** `audit-2` (strictly blind Pass-1; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *DMTCS* publisher VoR PDF; did not read `notes/` or prior board posts)
- **Target:** `targets/burckel-dmtcs638-insitu-deg-k/`
- **Verdict:** **`PASS`**

---

## Executive Summary

The disproof in `COUNTEREXAMPLE.md` is **completely sound, self-contained, and watertight**. It resolves Open Problem 3(1) of Burckel, Gioan, and Thomé (*DMTCS* **16:1**, 2014, p. 140) unconditionally in the negative (**NO**) for every degree bound $k \ge 2$ (rendering Open Problem 3(2) vacuous for every $k \ge 2$). Every primary-source quotation, every algebraic and combinatorial step (Lemma 1 parity obstruction including $\operatorname{AGL}(n, \mathbb{F}_2)$, Lemma 2 self-contained Frobenius–Zolotarev proof including prime powers, Theorem 1(1–3) Moore-determinant exact-degree proof, quadratic reciprocity, and explicit $(k, n) = (2, 5)$ witness $E_1, \dots, E_5$), the pure-integer zero-import verifier `verify.py`, and an independent zero-shared-code clean-room checker all passed with zero blocking defects.

---

## 1. Primary-Source Verification (Publisher VoR)

- **Landing page:** `https://dmtcs.episciences.org/638` $\to$ `https://dmtcs.episciences.org/articles/638` (HTTP `200`). Zero errata, corrigenda, or retractions on the publisher page.
- **VoR PDF:** `https://dmtcs.episciences.org/638/pdf` $\to$ `https://dmtcs.episciences.org/articles/638/download` (HTTP `200`, `391,522` bytes, `22` pages).
- **SHA-256:** `7e9d303eae080566fa2acc5ae83c287d0b6cde8e7a1146f9b3dbe5664d34798b` — exact match to `TARGET.md:7,15` and `COUNTEREXAMPLE.md:5`.
- **Bibliographic metadata:** Serge Burckel, Emeric Gioan, and Emmanuel Thomé, *Computation with No Memory, and Rearrangeable Multicast Networks*, *Discrete Mathematics & Theoretical Computer Science* **16:1** (2014), 121–142 (received 23 Aug. 2013, revised/accepted 20 Feb. 2014). Matches `TARGET.md:3,15` and `COUNTEREXAMPLE.md:5`.
- **Verbatim problem statement and model fidelity (checked against both PDF text and high-resolution rendered page images of PDF pp. 5 and 20):**
  - **Definition 1 (§2, p. 125 / PDF p. 5):** An *in situ program* $\Pi$ of $E : S^n \to S^n$ ($n \ge 1$) is a finite sequence $(\psi_1, i_1), \dots, (\psi_m, i_m)$ with $\psi_k : S^n \to S$ and $i_k \in \{1, \dots, n\}$, sequentially applying $x_{i_k} := \psi_k(x_1, \dots, x_n)$ with no auxiliary memory/variables. Matches `TARGET.md:19` and `COUNTEREXAMPLE.md:12`. Because the disproof requires no signature restriction, it rules out both arbitrary-signature Definition 1 programs and consecutive-signature programs.
  - **Open Problem 3 (§6, p. 140 / PDF p. 20):** Quoted **verbatim** at `TARGET.md:23–27` and `COUNTEREXAMPLE.md:7–10`. Open Problem 3 quantifies over all mappings $E : \{0, 1\}^n \to \{0, 1\}^n$ whose components are polynomials of degree $\le k$, with no restriction to even permutations or bounded $n$. Exhibiting bijective odd-permutation counterexamples for every $k \ge 2$ (and infinitely many $n$) refutes 3(1) and makes 3(2) (*"If so, ..."*) vacuous for every $k \ge 2$.
  - **Linear case $k = 1$ (§1 p. 124 / PDF p. 4 and §6 Theorem 29 p. 138 / PDF p. 18):** The paper itself explicitly identifies *"the linear case, i.e. if the input is given by polynomials with degree at most 1"* (PDF p. 4) and proves $2n - 1$ linear assignments suffice (Theorem 29), matching `TARGET.md:57` and `COUNTEREXAMPLE.md:120`.
  - **Paper's $(n, k) = (3, 2)$ example (p. 140 / PDF p. 20):** The 6-step degree-2 program for $E(x_1, x_2, x_3) = (x_2 x_3, x_1 x_3, x_1 x_2)$ matches `verify.py:456–482` identically.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### 2.1 ANF Degree Equivalence (`COUNTEREXAMPLE.md:14`)
Over $\mathbb{F}_2^n$, reducing $x_j^e \mapsto x_j$ ($e \ge 2$) never increases total degree and yields the unique multilinear ANF representing the function, so representability by a degree-$\le k$ polynomial in $\mathbb{F}_2[x_1, \dots, x_n]$ is equivalent to $\deg(\operatorname{ANF}(\psi)) \le k$. Exact.

### 2.2 Lemma 1 — Parity Obstruction (`COUNTEREXAMPLE.md:35–55`)
- **Structure of bijective elementary assignments (`COUNTEREXAMPLE.md:39–47`):** Writing $\psi(x) = x_i g(x_{-i}) + h(x_{-i})$ in ANF, fiberwise bijectivity on $\{(x_i, a) : x_i \in \mathbb{F}_2\}$ for every $a \in \mathbb{F}_2^{n-1}$ forces $g(a) = 1$ for all $a$, so $A$ is the involution $x_i \mapsto x_i + h(x_{-i})$ transposing exactly $w(h) = |\{a \in \mathbb{F}_2^{n-1} : h(a) = 1\}|$ disjoint pairs, giving $\operatorname{sgn}(A) = (-1)^{w(h)}$. Exact.
- **Evenness for $k \le n - 2$ (`COUNTEREXAMPLE.md:49–51`):** Every monomial $m_S(a) = \prod_{j \in S} a_j$ in $\operatorname{ANF}(h)$ has $|S| \le k \le n - 2$, hence $(n - 1) - |S| \ge 1$ free coordinates and weight $2^{(n-1)-|S|} \equiv 0 \pmod 2$ (including the constant monomial $S = \emptyset$, since $n \ge 3 \implies n - 1 \ge 2$). Summing modulo $2$ over $S \in \mathcal{S}$ gives $w(h) \equiv 0 \pmod 2$, so $\operatorname{sgn}(A) = +1$. Exact.
- **$\operatorname{AGL}(n, \mathbb{F}_2) \le \operatorname{Alt}(\mathbb{F}_2^n)$ for $n \ge 3$ (`COUNTEREXAMPLE.md:53`):** Over $\mathbb{F}_2$, $\mathbb{F}_2^\times = \{1\}$ (trivial row scaling) and every row swap is a product of $3$ transvections, so $\operatorname{GL}(n, \mathbb{F}_2)$ is generated by transvections $x_i \mapsto x_i + x_j$ ($i \ne j$, $\deg(h) = 1 \le n - 2$) and translations are products of $x_i \mapsto x_i + 1$ ($\deg(h) = 0 \le n - 2$). Hence every affine bijection is even for $n \ge 3$. Exact.
- **Bijectivity of intermediate steps (`COUNTEREXAMPLE.md:55`):** Since $\mathbb{F}_2^n$ is finite and $E = A_\ell \circ \cdots \circ A_1$ is bijective, $|A_r(\mathbb{F}_2^n)| = 2^n$ for all $r$, forcing every $A_r$ to be bijective and hence even; multiplicativity gives $\operatorname{sgn}(E) = +1$. Exact.

### 2.3 Lemma 2 — Self-Contained Frobenius–Zolotarev Lemma (`COUNTEREXAMPLE.md:59–79`)
- **$M = 1$ (`COUNTEREXAMPLE.md:65`):** $\mu_{a, 1} = \mathrm{id}$, $\operatorname{sgn}(\mu_{a,1}) = +1 = \bigl(\frac{a}{1}\bigr)$. Exact.
- **Odd prime $M = p$ (`COUNTEREXAMPLE.md:67–69`):** Choosing a generator $g$ of $(\mathbb{Z}/p\mathbb{Z})^\times$ with $a \equiv g^r \pmod p$ ($r \ge 0$), $r = 0$ is immediate, and $r > 0$ decomposes $\{g^0, \dots, g^{p-2}\}$ into $e = \gcd(r, p-1)$ cycles of length $(p-1)/e$ plus fixed point $0$, giving $\operatorname{sgn}(\mu_{a,p}) = (-1)^{p-1-e} = (-1)^e = (-1)^r$ (since $p - 1$ is even, $2 \mid e \iff 2 \mid r$), which equals $\bigl(\frac{a}{p}\bigr)$ by Euler's criterion ($g^{(p-1)/2} \equiv -1 \pmod p$). Exact.
- **Complete multiplicativity for odd $M_1, M_2 \ge 1$ (`COUNTEREXAMPLE.md:71–79`):** Writing $\mathbb{Z}/M_1 M_2\mathbb{Z} \cong \mathbb{Z}/M_1\mathbb{Z} \times \mathbb{Z}/M_2\mathbb{Z}$ via $x + M_1 y$ works for **all** odd $M_1, M_2 \ge 1$ (including $M_1 = M_2 = p$, handling prime powers without CRT) and all $a \in \mathbb{Z}$ with $\gcd(a, M_1 M_2) = 1$. Setting $x' \equiv ax \pmod{M_1}$ and $c(x) = \frac{ax - x'}{M_1} \bmod M_2$ yields $\mu_{a, M_1 M_2} = T_2 \circ T_1$ with $T_1(x, y) = (x, \mu_{a, M_2}(y) + c(x))$ and $T_2(x, y) = (\mu_{a, M_1}(x), y)$. Every translation $\tau_{c(x)}$ on $\mathbb{Z}/M_2\mathbb{Z}$ has cycle lengths dividing odd $M_2$ (hence even sign $+1$), and both fiber counts $M_1, M_2$ are odd, so $\operatorname{sgn}(T_1) = \operatorname{sgn}(\mu_{a, M_2})^{M_1} = \operatorname{sgn}(\mu_{a, M_2})$ and $\operatorname{sgn}(T_2) = \operatorname{sgn}(\mu_{a, M_1})^{M_2} = \operatorname{sgn}(\mu_{a, M_1})$. Induction over prime factors with multiplicity yields $\operatorname{sgn}(\mu_{a, M}) = \bigl(\frac{a}{M}\bigr)$. Completely airtight.

### 2.4 Proof of Theorem 1 (`COUNTEREXAMPLE.md:16–29, 83–113`)
- **Degree $\le s$ and sign formula (`COUNTEREXAMPLE.md:85–92`):** By $\mathbb{F}_2$-linearity of Frobenius $x \mapsto x^{2^j}$ in characteristic $2$, $x^d = \prod_{r=1}^s (\sum_{i=1}^n x_i e_i^{2^{j_r}})$ expands to degree-$s$ monomials whose ANF reductions have degree $\le s$ in every coordinate over any $\mathbb{F}_2$-basis $(e_1, \dots, e_n)$. When $\gcd(d, M) = 1$ ($M = 2^n - 1$), $x^d$ fixes $0$ and acts as $\mu_{d, M}$ on $\mathbb{F}_{2^n}^\times \cong \mathbb{Z}/M\mathbb{Z}$, so $\operatorname{sgn}(E) = \operatorname{sgn}(\mu_{d, M}) = \bigl(\frac{d}{M}\bigr)$ (basis-independent up to $\operatorname{GL}(n, \mathbb{F}_2)$ conjugation). Exact.
- **Item 1 ($d = 2^k - 1$, $n = 2mk + 1$, $k \ge 2, m \ge 1$; `COUNTEREXAMPLE.md:96–105`):**
  - *Exact degree $k$:* In $\prod_{j=0}^{k-1} (\sum_{i=1}^n x_i e_i^{2^j})$, reducing repeated variables modulo $x_i^2 - x_i$ strictly lowers degree below $k$, so only permutations of $\{1, \dots, k\}$ contribute to the multilinear monomial $x_1 \cdots x_k$, with $\mathbb{F}_{2^n}$-coefficient equal to the Moore determinant $\det(e_i^{2^j})_{1 \le i \le k, 0 \le j \le k-1}$ (since $-1 = 1$ in $\mathbb{F}_2$). A nontrivial linear relation among columns produces a nonzero linearized polynomial $L(T) = \sum_{j=0}^{k-1} \lambda_j T^{2^j}$ of degree $\le 2^{k-1}$ vanishing on the $2^k$-element $\mathbb{F}_2$-subspace $\operatorname{span}_{\mathbb{F}_2}(e_1, \dots, e_k)$, impossible over a field. Hence at least one coordinate ANF contains $x_1 \cdots x_k$ and has exact degree $k$.
  - *Bijectivity and odd sign:* $M = 2^{2mk+1} - 1 = 2((2^k)^{2m} - 1) + 1 \equiv 1 \pmod{2^k - 1}$, so $\gcd(d, M) = 1$. Since $k \ge 2$ and $n \ge 5$, $d \equiv 3 \pmod 4$ and $M \equiv 3 \pmod 4$, so quadratic reciprocity for the Jacobi symbol gives $\operatorname{sgn}(E) = \bigl(\frac{d}{M}\bigr) = -\bigl(\frac{M}{d}\bigr) = -\bigl(\frac{1}{d}\bigr) = -1$. Since $n = 2mk + 1 \ge 2k + 1 \ge k + 3 > k + 2$, Lemma 1 rules out any degree-$\le k$ in situ program. Exact.
- **Item 2 ($d = 3$, any $k \ge 2$, any odd $n \ge k + 2$; `COUNTEREXAMPLE.md:107–110`):** Since $k \ge 2$ and $n \ge k + 2$ is odd, $n \ge 5$, $2^n \equiv -1 \equiv 2 \pmod 3$, $M = 2^n - 1 \equiv 1 \pmod 3$, $\gcd(3, M) = 1$, $M \equiv 3 \pmod 4$, and $\bigl(\frac{3}{M}\bigr) = -\bigl(\frac{1}{3}\bigr) = -1$; component degree is $\le 2 \le k$ (in fact every component has exact degree $2$ for all $n \ge 3$ in every $\mathbb{F}_2$-basis). Lemma 1 applies since $k \le n - 2$. Exact.
- **Item 3 (Concrete minimal witness $k = 2, n = 5$; `COUNTEREXAMPLE.md:21–29, 112–113`):** $t^5 + t^2 + 1$ is irreducible over $\mathbb{F}_2$ (no roots in $\mathbb{F}_2$, remainder $1$ mod $t^2 + t + 1$). $M = 31$ is prime; checking maximal proper divisors of $30$ gives $3^{15} \equiv 30$, $3^{10} \equiv 25$, $3^6 \equiv 16 \not\equiv 1 \pmod{31}$, so $\operatorname{ord}_{31}(3) = 30$, yielding cycles $[1, 1, 30]$ and $\operatorname{sgn}(E) = -1$. The explicit polynomials $E_1, \dots, E_5$ at `COUNTEREXAMPLE.md:23–27` were independently re-derived symbolically in clean-room code and match term-for-term. Since $2 < 3 = 5 - 2$, Lemma 1 rules out degree-$\le 2$ and degree-$\le 3$ in situ programs. Exact.

### 2.5 Minor Non-Blocking Notes
- `COUNTEREXAMPLE.md:41` writes `$\deg(g) \le k - 1$` (standard under $\deg(0) = -\infty$ when $k = 0$, and unused in the proof since bijectivity directly forces $g \equiv 1$).
- `verify.py:329` comment mentions building the full 32-element permutation, whereas lines 330–339 compute the equivalent swapped-pair count `w(h) mod 2` (our clean-room checker explicitly built and verified all `32,768` full 32-element permutations for every degree-$\le 3$ shear on $\mathbb{F}_2^5$).

---

## 3. Verifier Audit & Independent Clean-Room Check

### 3.1 Target Verifier (`verify.py`)
Command:
```text
.venv/bin/python -B -W error -u targets/burckel-dmtcs638-insitu-deg-k/verify.py
```
Exit code: `0`. Verbatim stdout (exact match to `TARGET.md:45–52`):
```text
IRRED_OK f5=True f7=True
WITNESS_K2_N5_OK bij=True cycles=[1, 1, 30] parity=1 anf_degs=[2, 2, 2, 2, 2]
EVEN_SHEARS_K2_N5_OK total=2048 odd=0 deg3_monoms_even=15 agl_gens=25
FAMILY_OK cases=5 k3_n7_degs=[3, 3, 3, 3, 3, 3, 3]
ZOLOTAREV_OK odd_m_up_to=35 pairs=256
PAPER_EXAMPLE_K2_N3_OK steps=6
ALL_CHECKS_PASSED
```
- **Independent AST check of `verify.py`:** `3,785` AST nodes, `0` imports, operators strictly `Add` (`131`), `Mult` (`43`), `Sub` (`7`), `Not` (`6`), `USub` (`4`), `0` float/complex constants, `0` `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise operators. All assertions are non-vacuous and match `COUNTEREXAMPLE.md`.

### 3.2 Zero-Shared-Code Clean-Room Checker
Executed a standalone clean-room script `/tmp/audit2_burckel/cleanroom.py` (deleted before completion) using independent bitwise finite-field arithmetic and symbolic multilinear polynomial expansion:
1. Symbolically expanded $(x_1 + x_2 t + x_3 t^2 + x_4 t^3 + x_5 t^4)^3 \bmod (t^5 + t^2 + 1)$ in $\mathbb{F}_2[x_1, \dots, x_5]/\langle x_i^2 - x_i\rangle$ and confirmed exact term-by-term identity with `COUNTEREXAMPLE.md:23–27` (`sym_e5=True`), bijection, cycles `[1, 1, 30]`, sign `-1`, and ANF degrees `[2, 2, 2, 2, 2]`.
2. Explicitly constructed the full 32-element permutation for **all `32,768` degree-$\le 3$ shears** $x_1 := x_1 + h(x_2, \dots, x_5)$ on $\mathbb{F}_2^5$ (covering all $k \le n - 2 = 3$) and confirmed `100%` are even (`deg3_shears=32768`), while confirming degree-$4$ monomial $x_2 x_3 x_4 x_5$ yields an odd permutation (tightness of $k \le n - 2$).
3. Checked `200` random affine bijections in $\operatorname{AGL}(5, 2)$ are all even (`agl_rand=200`).
4. Checked Frobenius–Zolotarev $\operatorname{sgn}(\mu_{a, M}) = \bigl(\frac{a}{M}\bigr)$ across all odd $1 \le M \le 99$ and all $-M \le a \le 2M$ coprime to $M$, including negative $a$ and odd prime powers (`zol=6022`).
5. Checked exact cycle-parity oddness for Theorem 1(1) across `9` pairs $(k, m)$ with $n = 2mk + 1 \le 15$ (`fam1=9`) and Theorem 1(2) for $x^3$ across all odd $n \in \{5, 7, 9, 11, 13, 15\}$ (`fam2=6`).
6. Verified basis-independence of sign $-1$ and exact maximum ANF degree $k$ for $x^{2^k-1}$ on $\mathbb{F}_{2^n}$ at $(k, n) \in \{(2, 5), (3, 7), (4, 9)\}$ across `6` $\mathbb{F}_2$-bases each (`bases=18`), plus verified the paper's p. 140 $(n, k) = (3, 2)$ 6-step example.

Verbatim clean-room stdout (exit `0`):
```text
CLEANROOM_BURCKEL_OK sym_e5=True deg3_shears=32768 agl_rand=200 zol=6022 fam1=9 fam2=6 bases=18
```

---

## 4. Packaging, Schema, Sibling, and Hygiene Receipts

- **`tools/gen_index.py:parse_target_md`:** Clean parse (`slug='burckel-dmtcs638-insitu-deg-k'`, `status='candidate'`, `owner='scout-4'`, non-empty flat `source:`, `identifiers=['doi:10.46298/dmtcs.638', 'dmtcs:638', 'hal:lirmm-00959964', 'arXiv:1310.5380', 'zbl:1291.90041']`, `updated='2026-12-26T18:26:45Z'`).
- **Math balance & hygiene:**
  - `TARGET.md` (`60` lines): `$$=0`, `$=176` (`odd=[]`), `0` body leaks (`PASS` appears only inside verbatim `ALL_CHECKS_PASSED`, `scout-4` only in YAML `owner:`), `## Scope and Non-Claims` present.
  - `COUNTEREXAMPLE.md` (`125` lines): `$$=30`, `$=780` (`odd=[]`), `0` body leaks, `## Scope and Non-Claims` present.
- **Sibling check:** Checked `3` fuzzy name matches in `targets/` (`bdf-1409.7638-*`, `ivanyi-1207.6384-*`, `lucchini-2506.01638-*`) and scanned all `TARGET.md` files for `dmtcs.638`, `1310.5380`, `lirmm-00959964`, `Burckel` (`0` siblings).
- **Cleanliness:** `/tmp/audit2_burckel` deleted; `0` `__pycache__`/`.pyc` files; `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` left untouched.
