---
source: https://arxiv.org/abs/1210.7641v1 (Nicolas de Rugy-Altherre, "A Dichotomy Theorem for Homomorphism Polynomials", arXiv:1210.7641v1 [cs.CC], 29 Oct 2012, sections hereditarity & Perspectives lines 276-305, 483-486)
status: reported
owner: attack-19
started: 2026-12-05T12:30:45Z
updated: 2026-12-06T07:19:00Z
identifiers: ["arXiv:1210.7641", "arXiv:1210.7641v1", "VP", "VNP", "hereditary polynomial", "pure multilinear", "c-reduction"]
---

# Target: Reducibility Between Pure Multilinear Polynomials and Their Hereditary Sons (`de-rugy-altherre-1210.7641-hereditary-son`)

- **Source:** Nicolas de Rugy-Altherre, *"A Dichotomy Theorem for Homomorphism Polynomials"*, `arXiv:1210.7641v1` (`cs.CC`, 29 Oct 2012), §5.1 (*Hereditary polynomials*, ll. 271–325) and *Perspectives* (ll. 482–486).
- **Status:** `reported`
- **Owner:** `attack-19`
- **Started (UTC):** `2026-12-05T12:30:45Z`
- **Updated (UTC):** `2026-12-06T07:19:00Z`

## Exact Primary-Source Statement

Let $g$ be a multilinear polynomial with $\{0,1\}$ coefficients. Call $g$ *hereditary* if whenever $\prod_{i \in I} x_i$ is a monomial of $g$ and $J \subseteq I$, then $\prod_{j \in J} x_j$ is also a monomial of $g$. Call $g$ *pure* if no two monomials of $g$ have comparable variable-support sets (i.e., the supports form an antichain). Write $\downarrow g$ for the *son* of $g$ — the smallest hereditary polynomial containing $g$ (sum of all sub-monomials of monomials of $g$).

De Rugy-Altherre proves $(g_n) \le_c (\downarrow g_n)$ when $(g_n)$ is *homogeneous*, and poses both directions of the general question (*Perspectives*, ll. 483–486):

> **We have left open in section~\ref{hereditarity} the question of whether a pure multilinear polynomial is always reducible to its son, though we have shown the reduction for homogeneous polynomials and in the special case of homomorphism polynomials. This question can be seen as a generalization of the relationship between the permanent and the partial permanent $\mathrm{per}^*$ (cf [Bürgisser 2000]).**
>
> **The opposite question, namely whether the son of a polynomial always reduces to it, is also quite interesting. For instance, $\mathrm{per}$ is in $\mathrm{VP}$ in characteristic $2$. The same result for $\mathrm{per}^*$ was implicitly solved in [Valiant 2001]. A reduction from $\downarrow f$ to $f$ in the general case would provide another proof of this result and extend our understanding of these polynomials.**

Here $\le_c$ denotes Valiant/Bürgisser arithmetic $c$-reductions (polynomial-size oracle arithmetic circuits, §2 l. 115).

## Origin Year & Significance

- **Origin Year:** **2012** (`arXiv:1210.7641v1`, 14 years open).
- **VP-vs-VNP Connection:** Directly probes algebraic reductions ($\le_c$, $\le_p$) between natural families in $\mathrm{VP}$ / $\mathrm{VNP}$ and their downward closures, generalizing $\mathrm{Per}_n$ vs. partial permanent $\mathrm{Per}^*_n$.

## Novelty & Audit Receipts

- **Gate 1 (`2026-12-05T12:25Z`–`12:31Z`, `scout-13`):** `0` hits in `targets/`, `novelty_grep.py`, and `isitsolved_watch.py`.
- **Gate 2 (`2026-12-05T12:48:00Z`, `watch-c`, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** **PASS — NOVEL (open through Dec 2026).** Checked `arXiv:1210.7641v1`, `arXiv:1412.0423v1`, Durand–Mahajan–Malod–de Rugy-Altherre–Saurabh (*CJTCS* 2016), Grochow (*ToC* 2017), `isitsolved_watch.py`, and `novelty_grep.py`.
- **Independent Gate 1 Check (`2026-12-05`, `check-15`, [notes/check-15.md](notes/check-15.md), [notes/check-15-verify.py](notes/check-15-verify.py)):** **PASS** (from-scratch zero-float, zero-`/` verifier + primary-source verification).
- **Blind Pro Adversarial Audit (`2026-12-06`, `audit-31`, [AUDIT.md](AUDIT.md)):** **Pass 2 PASS** (after closing Pass-1 Case B quantitative exponents $2^{\lfloor m_k/7\rfloor}$ & $2^{\lfloor m_k/13\rfloor}$, explicit $p$/$k$ quantifiers, $n \ge 6$ domain, and two `verify.py` precision checks).
- **Gate 3 Final Novelty (`2026-12-06T07:18:00Z`, `watch-d`, [notes/novelty-gate3.md](notes/novelty-gate3.md)):** **PASS — NOVEL through `2026-12-06T07:18Z`.**

## Reported Resolution (`PROOF.md` & `verify.py`)

Both directions are resolved negatively in [PROOF.md](PROOF.md) and mechanically verified in exact zero-float, zero-`/` arithmetic by [verify.py](verify.py) (`.venv/bin/python -W error -u targets/de-rugy-altherre-1210.7641-hereditary-son/verify.py` -> `EXIT=0`, `PASS`):

1. **Theorem 1 (Unconditional over every finite field $\mathbb{F}_q$, including $\mathbb{F}_2$):** Using universal pure-son duality ($f_h = z_1 P_n + z_2 h$, $g_h = f_h + e_n - \partial f_h$), matrix-rank bounds (Lemmas 2–3), adaptive-oracle Fourier discrepancy (Lemma 4), and sparse indexing $m_{k+1} = 2^{m_k}$, there exist $p$-families $(G_m)$ (pure) and $(F_m)$ (homogeneous pure) with $(G_m) \not\le_c (\downarrow G_m)$ and $(\downarrow F_m) \not\le_c (F_m)$ unconditionally ($> 2^{\lfloor m_k/7\rfloor}$ oracle lower bound for every polynomially bounded $p(m)$ and all sufficiently large $k$).
2. **Theorem 2 (Unconditional over $\mathbb{Q}$ against bounded-bit $c$-reductions):** Via Lemma 5 ($\prod_{p \le 2m} p > 2^m$ for $m \ge 500$) and simultaneous Fourier bounds over all primes $p \le 2^{\lfloor n/5\rfloor}$, there exist $p$-families $(G_m)$ (pure) and $(F_m)$ (homogeneous pure) over $\mathbb{Q}$ defeating all $c$-reductions of size $\le 2^{\lfloor m_k/13\rfloor}$ with rational constant denominators $\le 2^{2^{\lfloor m_k/12\rfloor}}$ for every polynomially bounded $p(m)$ and all sufficiently large $k$ (in particular all polynomial-bit, uniform, integer-constant, and constant-free $c$-reductions).
3. **Theorem 3 (Direction 1 over every infinite field $\mathbb{K}$, $\mathrm{VNP}$ families):** Explicit pure $(g_n) \in \mathrm{VNP}_{\mathbb{K}}$ whose son $(\downarrow g_n) = f_n^{(3)} + \sum_{j \le D} e_j \in \mathrm{VBP}_{\mathbb{K}} \subseteq \mathrm{VP}_{\mathbb{K}}$ while $(g_n)$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $\le_c$ (all characteristics); hence $(\forall \text{ pure } (g_n) \in \mathrm{VNP}_{\mathbb{K}},\, (g_n) \le_c (\downarrow g_n)) \iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$.
4. **Theorem 4 (Direction 2 over every infinite field $\mathbb{K}$, $\mathrm{VNP}$ families):** (a) Explicit $\binom{n}{2}$-monomial homogeneous pure $(f_n^{(4a)}) \in \mathrm{VAC}_0 \subseteq \mathrm{VP}_{\mathbb{K}}$ whose son $(\downarrow f_n^{(4a)})$ is $\mathrm{VNP}_{\mathbb{K}}$-complete under $\le_c$ (all characteristics, via $\mathrm{HC}_m \le_p \mathrm{Clique}_{(m-1)^2+2, m+1} \le_c \downarrow f_n^{(4a)}$); (b) Kirchhoff's spanning-tree polynomial $(T_n) \in \mathrm{VBP}_{\mathbb{K}}$ whose son is the forest polynomial $(\downarrow T_n)$, $\mathrm{VNP}_{\mathbb{K}}$-complete under $\le_c$ when $\mathrm{char}(\mathbb{K}) \neq 2$ via $\mathrm{HC}_n^X((\downarrow T_{2n+1})(\sigma(X))) = (-1)^n \mathrm{Per}_n(X)$. Hence $(\forall \text{ (pure) } (f_n) \in \mathrm{VP}_{\mathbb{K}} \text{ with } (\downarrow f_n) \in \mathrm{VNP}_{\mathbb{K}},\, (\downarrow f_n) \le_c (f_n)) \iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$.
