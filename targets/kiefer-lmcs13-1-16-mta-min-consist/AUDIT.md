# Independent Blind Audit Report — `kiefer-lmcs13-1-16-mta-min-consist`

**Verdict: `PASS`** *(Pass-2 re-verification, 2026-12-31: Pass-1 minor nit in [PROOF.md](PROOF.md) §6 bullet 6 at `L244` is resolved cleanly; 0 remaining defects — see Section 5).*

This independent blind audit inspected only [CHARTER.md](../../CHARTER.md), [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the primary source `tools/.arxiv_cache/eprint/1410.5352.src` (`Minimisation.tex`, `arXiv:1410.5352v4`, published as *LMCS* **13**(1:16):1–25, 2017, `doi:10.23638/lmcs-13(1:16)2017`), and citing works via OpenAlex (`16/16` LMCS citers and `9/9` FoSSaCS 2015 citers, including direct source inspection of `arXiv:2009.01217` and `arXiv:2611.10842`).

---

## 1. Primary Source Fidelity, Scope & Novelty Check

- **Verbatim open question (`Minimisation.tex`, §7, L1457–1463):**
  > *"We have observed that the minimal consistency problem for word automata over the reals is in PSPACE, since it is directly reducible to the problem of deciding the truth of existential first-order sentences over the structure $(\mathbb{R},+,\cdot,0,1)$. For tree automata this reduction is exponential in the alphabet rank, and we leave as an open question the complexity of the minimal consistency problem for tree automata over the reals."*
  Confirmed verbatim (including the commented companion note at `Minimisation.tex` L1465–1468 explicitly confirming the unbounded-rank focus).
- **Exact definitions (`Minimisation.tex` §2 L286–345, §6 L1216–1260):** Ranked alphabets $(\Sigma, \mathrm{rk})$, $\mathbb{F}$-MTAs $(n, \Sigma, \mu, \gamma)$ with $n \in \mathbb{N}_0$ and $\mu(\sigma) \in \mathbb{F}^{n^{\mathrm{rk}(\sigma)} \times n}$, inductive Kronecker evaluation $\mu(\sigma(t_1, \dots, t_k)) = (\mu(t_1) \otimes \cdots \otimes \mu(t_k))\mu(\sigma)$, MWA-to-MTA embedding $\tau(\sigma_1 \cdots \sigma_d) = \sigma_d(\cdots \sigma_1(\sigma_0)\cdots)$ (preserving left-to-right multiplication $\alpha \mu(w)$), and exact rational sample consistency $S \subseteq T_\Sigma \times \mathbb{Q}$ all match verbatim.
- **Scope & novelty (`CHARTER.md`):**
  - 12.2-year-old complexity-theory open problem (`arXiv:1410.5352v1` Oct 2014; *LMCS* Mar 2017) settling the exact $\exists\mathbb{R}$-completeness (hence $\mathsf{PSPACE}$ membership) of unbounded-rank $\mathbb{R}$-MTA minimal consistency and the analogous polynomial-time equivalence with $\exists\mathbb{Q}$ over $\mathbb{Q}$.
  - Checked all `16` OpenAlex citers of *LMCS* **13**(1:16) (2017) and `9` citers of *FoSSaCS* 2015 (including Kiefer's 2020 notes `arXiv:2009.01217` and de Colnet–Szeider 2026 `arXiv:2611.10842`), plus web searches: no prior resolution found.

---

## 2. Mathematical Verification (Sections 3–5 — Completely Airtight)

### Upper Bound (Section 3, `L58–156`)

- **Preprocessing & dimension cap (§3.1, `L58–80`):**
  - Functional consistency, deduplication, $n = 0$ (identically zero series), empty sample $S = \emptyset$, and $n \ge N := |\mathrm{Sub}(S)|$ (basis realization $\mu(s) = e_s$ using distinctness of child tuples $(\iota(s_1), \dots, \iota(s_k))$ for distinct subtrees with root $\sigma$) are completely rigorous and handle unary or binary encoding of $n$ and unused symbol ranks cleanly.
  - Zero-padding reduction $n' < n \to n$ (`L69`) is sound for all $0 \le n' < n$ (including $n' = 0$ and nullary symbols $k = 0$).
  - Active forest-edge bound $\sum_{\sigma \in \Sigma_{\ge 1}^{\mathrm{act}}} p_\sigma \mathrm{rk}(\sigma) \le K - m$ (`L79`) is exact by choosing one occurrence per distinct subtree in $\bigsqcup_{i=1}^m t_i$ (pairwise disjoint outgoing edge sets). Nullary-only samples ($\Sigma_{\ge 1}^{\mathrm{act}} = \emptyset$) also work without edge-case issues.
- **Lemma 3 (Gram-Matrix Equivalence, `L83–99`):** Completely airtight over every formally real field $\mathbb{F}$ (in particular $\mathbb{R}$ and $\mathbb{Q}$).
  - ($\Leftarrow$) $\mu := U^\top M$ gives $U\mu = (UU^\top)M = W$ unconditionally.
  - ($\Rightarrow$) Formal reality gives $G\lambda = 0 \implies \sum_j (U^\top \lambda)_j^2 = \lambda^\top G\lambda = 0 \implies U^\top\lambda = 0$, hence $\ker_{\mathbb{F}}(G) = \ker_{\mathbb{F}}(U^\top)$. Gaussian elimination gives $\mathrm{col}_{\mathbb{F}}(A) = (\ker_{\mathbb{F}}(A^\top))^\perp$ over any field $\mathbb{F}$, so $\mathrm{col}_{\mathbb{F}}(U) = \mathrm{col}_{\mathbb{F}}(G)$ regardless of rank deficiency, zero rows, duplicate rows, or $p > D$.
  - Formal-reality necessity controls over $\mathbb{C}/\mathbb{Q}(i)$ and $\mathbb{F}_5$ (`L99`) are exact.
- **Corollary 4 (Subtree–Gram Characterization, `L101–125`):** Mixed-product Kronecker inner-product factorization $(x_1 \otimes \cdots \otimes x_k)(y_1 \otimes \cdots \otimes y_k)^\top = \prod_{\ell=1}^k (x_\ell y_\ell^\top)$ and structural induction reconstructing $\mu(s) = v_s$ via $\mu(\sigma) := U_\sigma^\top M_\sigma$ are exact.
- **Degree-$\le 2$ polynomial-size encoding (§3.3, `L127–156`):**
  - Inner-product variables $\iota_{\sigma, a, b, \ell}$ and prefix-product chain $\pi_{\sigma, a, b, \ell}$ eliminate the $n^k$ dimension with total degree $\le 2$ (including $k = 1$ and Gram symmetry).
  - Pure $(\mathbb{F}, +, \cdot, 0, 1)$ binary Horner constant encoding (`L143`) is exact and adds $O(\mathrm{bits}(r_i))$ variables/equations.
  - All polynomial size bounds (`L145–153`) are verified exact: inner + prefix variables $\le (N+1)(K-m) < K^2 < 2K^2$, total variables $O(K^2 + \mathrm{bits}(S))$, total terms $O(K^3 + \mathrm{bits}(S))$, total bit-length $O(K^3 \log K + \mathrm{bits}(S))$.
  - Together with Canny (1988) / Renegar (1992), this places unbounded-rank $\mathbb{R}$-MTA minimal consistency in $\exists\mathbb{R} \subseteq \mathsf{PSPACE}$, and unbounded-rank $\mathbb{Q}$-MTA minimal consistency in $\exists\mathbb{Q}$.

### Lower Bound (Section 4, `L158–236`)

- **Lemma 5 (Monotone Tseitin flattening, `L162–181`):** Checked all six gadgets ($z = 0$, $z \neq 0$, $z \ge 0$, $z > 0$, $\wedge$, $\vee$) plus binary-exponent squaring and De Morgan negation pushdown: every emitted equation has total degree $\le 2$ and $l_i \in \{1, 2, 3\}$ monomials, forward satisfiability is total (helper variables set cleanly when $b_\psi = 0$), and converse structural induction $b_\psi = 1 \implies \psi(x)$ is airtight over $\mathbb{R}$ (and over $\mathbb{Q}$ for Boolean combinations of $=, \neq$).
- **Proposition 6 (Rank-1 Hankel-fragment reduction, `L183–236`):**
  - Checked $\mu_a$, $X = (\varepsilon, s, st)$, $Y = (st, t, \varepsilon)$: $H^{(a)}_{X,Y} = I_3$ and $H^{(a)}_{X\sigma, Y} = \mu_a(\sigma)$, so every $(u, v) \in (X \cup X\Sigma) \times Y$ other than $(s\bar{y}_r, t)$ is $a$-independent (in particular no other pair collides with the word $s\bar{y}_r t$).
  - Disjointness of $S_1$ and $S_2$ (`L209`) and distinctness of $w_i$ ($|w_i| \le 13$) are exact.
  - Inductive matrix-product evaluation $\|\mathcal{A}_a\|(\tau(w_i)) = f_i(a_1, \dots, a_\nu)$ (`L213–220`) and the converse $\mathrm{GL}_3(\mathbb{F})$ basis-change recovery $P Q = I_3 \implies n' = 3,\, Q = P^{-1},\, \mathcal{A}'' = \mathcal{A}_a$ (`L224–236`) are completely airtight.

---

## 3. Verification Script Audit ([verify.py](verify.py))

Executed `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` under `.venv/bin/python -B -W error -u` with `signal.alarm(30)`:
- **Exit code:** `0` for both seeds (`AST_AUDIT_CLEAN`, `ALL_CHECKS_PASSED`).
- **Raw markers:**
  - `CHECK1_OK (n=0, empty, dup, huge_rk=2^1000, nullary, basis N/N+2, pad 3/3)`
  - `CHECK2_OK (40/40 exact Fraction cases, up to n=3, k=6, n^k=729)`
  - `CHECK3_OK (plain-transpose Gram fails over Q(i) and F_5 as expected)`
  - `CHECK4_OK (max_deg=2, K=102, N=7, e_act=34<=99, vars=170, terms=506, horner=10/10)`
  - `CHECK5_OK (7/7 Z3 checks: rank-3/4 n=1 vs n=2, rank-4 prod, pure_01 x^2=2, u-chain)`
  - `CHECK6_OK (|S1|=455, |S2|=13, Q(sqrt2)=OK, Z3=5/5, GL3_recovery=52/52, MWA->MTA=OK)`
- **Exact arithmetic check:** Pure `fractions.Fraction`, `int`, and `z3.IntVal` / `z3.Real` (zero floats, zero true division `/`).

---

## 4. Minor Non-Blocking Nit (Exact Line Citation)

1. **Section 6 Verification bullet 6 precision mismatch ([PROOF.md](PROOF.md), `L249` vs. [verify.py](verify.py), `L852–960`):**
   - `L249` states that [verify.py](verify.py) checks *"basis-change recovery under random `P ∈ GL_3(ℚ)`, monotone Tseitin flattening (`=`, `!=`, `>=`, `>`, `∧`, `∨`, `¬`) ... and exact `ℚ(√2)` evaluation on `x^2 - 2 = 0 ∧ x > 0`"*.
   - In [verify.py](verify.py) Check 6: (a) `x^2 - 2 = 0 ∧ x > 0` (`eqs_t`) is verified in `Z3` (`L917`), while the exact `ℚ(√2)` evaluation (`L856–897`) runs on `x^2 - 2 = 0 ∧ x^2 - 1 > 0` (`eqs_t2`, since $1/\sqrt{2}$ is not a square in $\mathbb{Q}(\sqrt{2})$); (b) `P ∈ GL_3(ℚ)` at `L945` is an explicit fixed invertible matrix rather than randomly sampled; and (c) the exercised Tseitin connectives in `verify.py` are `=`, `!=`, `>`, `∧`, `∨` (`>=` and `¬` are proved in Lemma 5). Align `L249` verbatim with Check 6 of [verify.py](verify.py).

---

## 5. Pass-2 Verification Addendum (2026-12-31)

Inspected the exact diff of [PROOF.md](PROOF.md) (`253` lines; [verify.py](verify.py) untouched):
- **Nit 1 (§6 bullet 6, `L244`):** Resolved cleanly — now matches [verify.py](verify.py) Check 6 (`L760–965`) verbatim, accurately distinguishing the exact `ℚ(√2)` evaluation on `x^2 - 2 = 0 ∧ x^2 - 1 > 0` (`eqs_t2`), the explicit fixed invertible `P ∈ GL_3(ℚ)` (`L945`), the exercised Tseitin connectives (`=`, `!=`, `>`, `∧`, `∨`, noting `>=` and `¬` are proved in Lemma 5), and all five `Z3` checks.
- **Pass-2 Final Verdict:** **`PASS`** (0 remaining defects; mathematically complete and verified).
