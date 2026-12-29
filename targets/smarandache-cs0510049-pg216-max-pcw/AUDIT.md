# Independent Pro Audit (R1) — `smarandache-cs0510049-pg216-max-pcw`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **1 tiny cosmetic nit (`N1`)**.
- **Verification Label:** `"counterexample, verified by exact computation"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/smarandache-cs0510049-pg216-max-pcw/verify.py` (exit `0`, empty stderr, `PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/smarandache-cs0510049-pg216-max-pcw/TARGET.md`: `902c4c1f83fe13afff6eb26e739ad9458a0fb94ef91d8a462b39439c541a1739` (`902c4c1f`, 67 lines, 6,809 bytes, trailing NL)
  - `targets/smarandache-cs0510049-pg216-max-pcw/COUNTEREXAMPLE.md`: `e51a3dafd3db193dfb4223b6cd82e5231d5a14f0bba759d7369d110e36c76ace` (`e51a3daf`, 97 lines, 10,349 bytes, trailing NL)
  - `targets/smarandache-cs0510049-pg216-max-pcw/verify.py`: `7b6ffcb183c76e052a676a2aba77f2164d396413a781ddef1addb8137f5ffca6` (`7b6ffcb1`, 319 lines, 10,707 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/cs_0510049.src`: `92216c0792f349309e9dd390b0901685bdfb022abe85c66a0c1fc892e6ed1b3d` (`92216c07`, 16,122 bytes); unpacked `Ohio.tex`: `47464d1402e34553a660647c0c05db6d310a3f1091ff270da8c7d8ead9babe76` (`47464d14`, 928 lines, 43,709 bytes)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against all 928 lines of unpacked `tools/.arxiv_cache/eprint/cs_0510049.src` (`Ohio.tex`):
- **Conjecture (`Ohio.tex:L896–901`, `\begin{theorem}[Conjecture]\label{bounds}`):**
  > *"If $\boldsymbol{\omega}$ is a minimal pseudo-codeword that is not a codeword, then $w_p(\boldsymbol{\omega}) \le \frac{(2q+1)^2}{q+2}$."*
  Matches `TARGET.md:L21–28` and `COUNTEREXAMPLE.md:L7–8` verbatim.
- **Context & Definitions (`Ohio.tex:L229–242, L337–399, L412–416, L448–463, L483–499, L853–895`):**
  - Type-I PG-LDPC code $\mathcal{C}_{\mathrm{PG}(2, q)}$ for $q = 2^s$ ($s \ge 1$) with $n \times n$ circulant incidence parity-check matrix $\mathbf{H}_{\mathrm{PG}(2, q)}$ ($n = q^2 + q + 1$), parameters $[q^2 + q + 1,\, n - 3^s - 1,\, q + 2]$ (`L229–242`). Here $s = 4$, $q = 16$, $n = 273$, $k = 191$, $d_{\min} = 18$, and the conjectured upper bound is $(2 \cdot 16 + 1)^2 / (16 + 2) = 1089 / 18 = 121 / 2 = 60.5$.
  - Fundamental polytope $\mathcal{P}(\mathbf{H}) = \bigcap_{i=1}^m \operatorname{conv}(\mathcal{C}_i)$ (`L337–355`) and fundamental cone $\mathcal{K}(\mathbf{H})$ (`L384–393`).
  - Minimal pseudo-codewords (`L412–416, L448–451, L880–885`): vectors $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$ generating an extreme ray (edge) of $\mathcal{K}(\mathbf{H})$, equivalently $\operatorname{rank}_{\mathbb{R}}(A_{\mathrm{tight}}) = n - 1$ for the matrix $A_{\mathrm{tight}}$ of tight defining inequalities of $\mathcal{K}(\mathbf{H})$ at $\boldsymbol{\omega}$.
  - Integer-scaling remark (`L454–463`): smallest positive integer multiple reducing modulo $2$ to a codeword (for $\mathbf{1}_S \notin \mathcal{C}_{\mathrm{PG}(2, 16)}$, this is $2\mathbf{1}_S \equiv \mathbf{0} \pmod 2$).
  - AWGNC pseudo-weight (`L483–489`): $w_p(\boldsymbol{\omega}) = \|\boldsymbol{\omega}\|_1^2 / \|\boldsymbol{\omega}\|_2^2$, invariant under positive scaling.

---

## 2. Independent Mathematical Verification

1. **Desarguesian $\mathrm{PG}(2, 16)$ & Singer cycle (`COUNTEREXAMPLE.md:L16–20`):**
   - Verified $\mathbb{F}_{16} = \mathbb{F}_2[\alpha]/(\alpha^4 + \alpha + 1)$ and irreducibility of $x^3 + \alpha x + \alpha$ over $\mathbb{F}_{16}$.
   - Independently computed $\{i \in \{0, \dots, 272\} : c_2(\beta^i) = 0\}$ for $\beta^3 = \alpha \beta + \alpha$ and confirmed it equals $D = \{0, 1, 3, 7, 15, 31, 63, 90, 116, 127, 136, 181, 194, 204, 233, 238, 255\}$ verbatim (not even shifted).
   - Verified all $272$ nonzero differences mod $273$ are distinct, all $37{,}128 = \binom{273}{2}$ point pairs lie on a unique cyclic line $\ell_r = (D + r) \bmod 273$, the $273$ Desarguesian lines map bijectively onto $\{\ell_r\}$, and $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}_{\mathrm{PG}(2, 16)}) = 82 = 3^4 + 1$ ($k = 191$).
2. **Secant histogram & fundamental-cone feasibility (`COUNTEREXAMPLE.md:L34–54`):**
   - Parsed $D$ and $S$ ($|S| = 61$) directly from `COUNTEREXAMPLE.md` and confirmed exact identity with `verify.py`.
   - Secant distribution `{0: 3, 1: 0, 2: 74, 3: 58, 4: 46, 5: 45, 6: 29, 7: 13, 8: 4, 9: 1}` sums to $273$ lines, $1{,}037 = 61 \cdot 17$ incidences, and $1{,}830 = \binom{61}{2}$ pairs. Zero unisecants ($c_r = 1$) implies $c_r - 2 \ge 0$ for every $i \in \ell_r \cap S$, so all $4{,}914$ defining inequalities of $\mathcal{K}(\mathbf{H}_{\mathrm{PG}(2, 16)})$ hold for $\mathbf{1}_S$ and $2\mathbf{1}_S$.
3. **Extreme-ray minimality (`COUNTEREXAMPLE.md:L56–67`):**
   - The $212$ tight zero inequalities ($\omega_i = 0$ for $i \notin S$) plus the $60$ tight $2$-secant inequalities along a spanning tree of the connected $61$-vertex $2$-secant graph $G_2(S)$ force $\ker_{\mathbb{R}}(A_{\mathrm{tight}}) = \mathbb{R}\mathbf{1}_S$, hence $\operatorname{rank}_{\mathbb{R}}(A_{\mathrm{tight}}) = 272 = n - 1$.
   - Independently verified the rank of the **entire** $411 \times 273$ tight-inequality matrix $A_{\mathrm{tight}}$ ($212$ zero rows $+ 3 \cdot 17 = 51$ rows from $0$-secants $+ 74 \cdot 2 = 148$ rows from $2$-secants) via exact Gaussian elimination mod $1{,}000{,}003$ and mod $1{,}000{,}033$: $\operatorname{rank}_{\mathbb{F}_p}(A_{\mathrm{tight}}) = 272$, rigorously proving $\operatorname{rank}_{\mathbb{R}}(A_{\mathrm{tight}}) = \operatorname{rank}_{\mathbb{Q}}(A_{\mathrm{tight}}) = 272 = n - 1$ (since $A_{\mathrm{tight}}\mathbf{1}_S = \mathbf{0}$ gives $\le 272$).
4. **Fundamental polytope membership & non-codeword status (`COUNTEREXAMPLE.md:L69–82`):**
   - Explicit convex combination weights verify $\frac{1}{2}\mathbf{1}_S \in \mathcal{P}(\mathbf{H}_{\mathrm{PG}(2, 16)})$ (and independently verified via Feldman's forbidden-set inequalities that the exact fractional vertex of $\mathcal{P}(\mathbf{H}_{\mathrm{PG}(2, 16)})$ on this ray is $\frac{2}{3}\mathbf{1}_S$).
   - $117$ lines have odd intersection with $S$, so $\mathbf{H}\mathbf{1}_S \not\equiv \mathbf{0} \pmod 2$; hence neither $\mathbf{1}_S$ nor any positive multiple (in particular $2\mathbf{1}_S$, the canonical representative under `Ohio.tex:L454–463`) is a nonzero codeword.
5. **Exact pseudo-weight violation (`COUNTEREXAMPLE.md:L84–91`):**
   - $w_p(\mathbf{1}_S) = w_p(2\mathbf{1}_S) = 61 > \frac{121}{2} = \frac{1089}{18} = \frac{(2 \cdot 16 + 1)^2}{16 + 2} = 60.5$ ($2 \cdot 61 = 122 > 121$).

---

## 3. Non-Blocking Nit (`N1`)

- **`N1` (`verify.py:L40`):** Contains a minor informal draft comment `# Wait: x^2+x+1 is the unique irreducible quadratic...` (note also that the preceding check of multiplicative inverses for all $15$ nonzero elements already proves $\mathbb{F}_2[x]/(x^4 + x + 1)$ is a field, hence $x^4 + x + 1$ is irreducible). Zero mathematical impact.

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/smarandache-cs0510049-pg216-max-pcw/verify.py`
   - Output: exit `0`, empty stderr, `PASS`.
   - External AST & file check: `nodes=2610`, imports `[]` (zero imports), `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=2`, `asserts=58`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Parsed $D$ and $S$ directly from `COUNTEREXAMPLE.md`, confirmed exact match with `verify.py` and exact match of $D$ with $\{i : c_2(\beta^i) = 0\}$.
   - Verified all $37{,}128$ point pairs of $\mathrm{PG}(2, 16)$, $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}) = 82$, exact rank $\operatorname{rank}_{\mathbb{R}}(A_{\mathrm{tight}}) = 272$ on all $411$ tight rows via two primes, and Feldman parity-polytope membership of both $\frac{1}{2}\mathbf{1}_S$ and the extreme vertex $\frac{2}{3}\mathbf{1}_S$ (`CLEAN_ROOM_PG216 PASS`, `D_actual == D_md: True`).

---

## 5. Gate 3 Caveats

- **Paywalled VoR & follow-up papers:** Check *Contemporary Mathematics* **419** (2006), pp. 285–296 (`doi:10.1090/conm/419/08011`) and R. Smarandache, *On minimal pseudo-codewords* (*ISIT 2010*, `doi:10.1109/isit.2010.5513623`), plus retry the `OpenAlex` search endpoint (`429` in Gate 1).
- **2006–2026 coding-theory / finite-geometry sweep:** Check papers on pseudo-weights of PG-LDPC codes, fundamental-cone extreme rays, and binary/zero-unisecant blocking sets in $\mathrm{PG}(2, q)$ (Smarandache, Vontobel, Kelley, Sridhara, Rosenthal, Koetter, Feldman, Kashyap, Axvig, Morrison, Chertkov, Stepanov, Storme, Vandendriessche, Weiner, Szőnyi, Lavrauw, Pepe) up to Dec 2026 for any prior disproof of $w_p(\boldsymbol{\omega}) \le (2q+1)^2/(q+2)$.
