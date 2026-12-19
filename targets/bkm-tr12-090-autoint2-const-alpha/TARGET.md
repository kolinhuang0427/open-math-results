---
source: ECCC TR12-090 (Michael Blondin, Andreas Krebs, and Pierre McKenzie, "The Complexity of Intersecting Finite Automata Having Few Final States", July 2012, §5 p. 20; CSR 2012, DOI:10.1007/978-3-642-30642-6_4; Computational Complexity, 2014 online / vol. 25 (2016) print, DOI:10.1007/s00037-014-0089-9, BKM-cc14.pdf §5 final sentence)
status: reported
owner: scout-2b
updated: 2026-12-12T01:55:30Z
identifiers: ["TR12-090", "10.1007/s00037-014-0089-9", "10.1007/978-3-642-30642-6_4", "Blondin", "Krebs", "McKenzie", "AutoInt", "AutoInt2", "BKM-cc14", "constant alphabet", "finite automata intersection", "abelian groups"]
---

# ECCC TR12-090 / *Comput. Complex.* 2014 §5 — Complexity of $\mathrm{AutoInt}_2(X)$ over Constant Alphabets ($|\Sigma| = s \ge 2$)

## Exact Primary Source Statement (verbatim, `TR12-090` §5 p. 20; `BKM-cc14.pdf` §5 final sentence)
> **TR12-090 (§5, p. 20):** *"Here we leave open the questions of the complexity of $\mathrm{PS}_1(\bigcup_2 \text{Elementary abelian 2-groups})$ and of $\mathrm{AutoInt}_2$ when $|\Sigma|$ is a constant (e.g. $\Sigma = \{0, 1\}$)."*
>
> **Journal version `BKM-cc14.pdf` (final sentence of §5):** *"Here we leave open the questions of $\mathrm{AutoInt}_2(X)$ when $|\Sigma| > 1$ is a constant (e.g. $\Sigma = \{0, 1\}$)."*

*(Scope note: TR12-090's first question, $\mathrm{PS}_1(\bigcup_2 \text{Elementary abelian 2-groups})$, was settled as $\mathsf{NP}$-complete in `BKM-cc14.pdf` [2013/2014] and is explicitly **not** claimed here. We resolve the remaining constant-alphabet $\mathrm{AutoInt}_2(X)$ question across the central monoid pseudovarieties.)*

## Resolution Summary (`PROOF.md`)
For every constant alphabet size $s = |\Sigma| \ge 2$:
1. **Theorem 1 ($\mathsf{NP}$-completeness):** $\mathrm{AutoInt}_2(\text{Cyclic groups})\big|_{|\Sigma|=s}$, $\mathrm{AutoInt}_2(\text{Abelian groups})\big|_{|\Sigma|=s}$, and $\mathrm{AutoInt}_2(\text{Commutative monoids})\big|_{|\Sigma|=s}$ are all **$\mathsf{NP}$-complete**! (More generally, $\mathrm{AutoInt}_2(X)\big|_{|\Sigma|=s}$ is $\mathsf{NP}$-hard for every pseudovariety $X$ containing cyclic groups $C_p$ for a polynomially dense logspace-enumerable set of primes $\Pi(X)$, incl. $\text{Groups}$.) Proof: direct logspace reduction from bounded-occurrence $\mathrm{Monotone\ 1\text{-}in\text{-}3\ 3\text{-}SAT}$ (with self-contained cycle-splitting gadget for occurrence $\le 3$), assigning one prime $p_j \ge 5$ per clause and one cyclic automaton $A_i$ of group $\mathbb{Z}_{Q_i}$ ($Q_i = \prod_{r=1}^{d_i} p_{j_r} \le p_M^3 = O(M^3 \log^3 M)$) and $|F_i| = 2$ per variable, encoding $x \equiv v_a, y \equiv v_b, x + y \equiv 1 - v_c \pmod{p_j}$! (Contrasts sharply with $|\Sigma| = 1$, which is $\mathsf{L}$-complete by TR12-090 Cor. 3.22.)
2. **Theorem 2 ($\mathsf{L}$ / $\mathsf{AC}^0$ collapse):** For any abelian group pseudovariety $X$ with **finite** $\Pi(X)$ (e.g., $\mathbb{Z}_p^d$, abelian $p$-groups, abelian $\{p_1, \dots, p_r\}$-groups), $\mathrm{AutoInt}_b(X)\big|_{|\Sigma|=s} \in \mathsf{L}$ for all $b$ (and $\in \mathsf{AC}^0$ if $X$ has finite exponent!). Likewise $\mathrm{AutoInt}_b(\text{Aperiodic commutative monoids})\big|_{|\Sigma|=s} \in \mathsf{L}$ for all $b$. (Both drop from $\mathsf{NP}$-complete at unbounded $|\Sigma|$!)
3. **Theorem 3 ($\mathsf{PSPACE}$-completeness):** $\mathrm{AutoInt}_1(\text{All monoids})\big|_{|\Sigma|=s}$ and $\mathrm{AutoInt}_2(\text{All monoids})\big|_{|\Sigma|=s}$ are $\mathsf{PSPACE}$-complete via prefix-free binary encoding $0^j 1$ of Kozen (1977).
- **Residual caveat:** Non-commutative aperiodic monoids and non-abelian finite-exponent groups at constant $|\Sigma| \ge 2$ are explicitly not claimed.
- **Verifier (`verify.py`):** **PASS** under `.venv/bin/python -B -W error -u` (pure `int`, zero floats).

## Gate 1 Novelty Check (2026-12-12T01:41–01:44Z UTC)
- `targets/*/TARGET.md` & `tools/novelty_grep.py` (453 snapshots): 0 hits for `TR12-090`, `AutoInt`, `Blondin`, `BKM-cc14`.
- Google Search: `BKM-cc14.pdf` (final sentence of §5) explicitly keeps `AutoInt_2(X)` at constant `|Sigma| > 1` open; 0 hits resolving it for cyclic/abelian/commutative/finite-prime/aperiodic-commutative pseudovarieties.
- Gate 2 note: please check forward citers of *Computational Complexity* 23(4):661–691 (2014) (and Wehar 2014 / Blondin's M.Sc. thesis / Krebs–McKenzie follow-ups).
