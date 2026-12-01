---
source: "Arno Pauly, 'Many-one reductions and the category of multivalued functions', Mathematical Structures in Computer Science 27(3):376-404 (2017), DOI:10.1017/S0960129515000262, arXiv:1102.3151v2"
section: "Section 4.2 Polynomial-time many reductions (Type 1) (multivalued-mscs-arxiv.tex, Question question:1p1, L658-724)"
status: reported
owner: scout-6
updated: 2026-12-01
identifiers: ["arXiv:1102.3151", "DOI:10.1017/S0960129515000262", "many-one-degrees", "multivalued-functions", "meet-irreducible"]
---

# Meet-Reducibility of $1 \in \mathfrak{P}_1$ (Polynomial-Time Many-One Degrees of Search Problems)

## Exact Primary-Source Statement (`multivalued-mscs-arxiv.tex` `L604`, `L660-675`, `L713-724`)

Definitions (`L604`, `L660-675`):
> This time we consider the category $\mathcal{P}_1$ of polynomial-time computable partial functions $f : \subseteq \{0, 1\}^* \to \{0, 1\}^*$. This is closed under the products and coproducts given by Definition~\ref{deftype1operations} [$(f \coprod g)(0x) = 0f(x)$, $(f \coprod g)(1x) = 1g(x)$, $(f \oplus g)(\langle x, y \rangle) = 0f(x) \cup 1g(y)$], hence, we can study $\mathfrak{P}_1 = \mathfrak{D}(\mult_{|\{0, 1\}^*}, \mathcal{P}_1, \times, \preceq)$ in the usual way.
>
> **Definition.** For two multi-valued functions $f, g : \subseteq \{0, 1\}^* \mto \{0, 1\}^*$, define $f \leq_m^p g$, if there are polynomial-time computable functions $H, K : \subseteq \{0, 1\}^* \to \{0, 1\}^*$ with $H\langle x, y \rangle \in f(x)$ whenever $y \in g(K(x))$. Let $\mathfrak{P}_1$ denote the set of $\leq_m$-degrees of multi-valued functions of this type.
>
> **Proposition (`proppolytype1bottom`).** $1$ is the least element in $\mathfrak{P}_1 \setminus \{0\}$ and contains exactly those multi-valued functions admitting a polynomial-time computable choice function.

Open Question (`Question~\ref{question:1p1}`, `L713-719`):
> A question that has received a lot of attention regarding (polynomial-time) many-one reductions between decision problems is about the existence and nature of minimal pairs. In terms of lattice theory, this asks whether the degree $1$ is meet-irreducible, and if not, what kind of pairs can satisfy $\mathbf{a} \oplus \mathbf{b} = 1$. ... For search problems, however, the question remains open:
>
> **Open Question (`question:1p1`).** Is $1 \in \mathcal{P}_1$ meet-irreducible?

(Note: Following Pauly's notation at `L710` and `L718`, $\mathcal{P}_1$ in `Question~\ref{question:1p1}` denotes the degree lattice $\mathfrak{P}_1$ defined at `L660-664`.)

## Gate 1 Novelty & Prior-Art Receipt (2011–Nov 2026)

- `ls targets/` & `grep`: `0` hits for `1102.3151`, `S0960129515000262`, `meet-irreducible`, or Pauly $\mathfrak{P}_1$ across `targets/`.
- `novelty_grep.py`: `0` lines across `2,250` snapshot files for `S0960129515000262` or `multivalued-mscs`.
- `isitsolved_watch.py`: `counts={}` for `1102.3151` and `meet-irreducible`.
- **2011–Nov 2026 Citing Audit:** See `notes/lit-check.md`. OpenCitations (`10.1017/S0960129515000262`) lists `5` citers (`1204.3763`, `10.1090/btran/134` Kihara 2023, `10.23889/suthesis.67150` Crook 2024, `2208.08656` / `10.46298/lmcs-21(1:15)2025` Trotta–Valenti–de Paiva 2025); full inspection of `2208.08656` + arXiv/web sweeps confirm `Question~\ref{question:1p1}` was never solved.

## Verification Summary (`verify.py`, `exit 0`, `ALL VERIFICATION SUITES PASS`)

- Audited AST clean (`floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`).
- Verified `is_tower` bit-length-guarded membership (`n = 0..70000`), Construction B (linear-time decidable graphs, all `576` length pairs across `0..20` and `65535..65537`), Construction A (1-bit total functions diagonalizing polynomial predictors, all `961` Cantor pairing bijections on strings of length `<= 4`), and meet axioms (`Lemma~\ref{defoplus}`).
- **Outcome & Internal Audit Receipts (`status: reported`, counterexample + written proof, internally audited):** Unconditionally disproved (**NO**: $1 \in \mathfrak{P}_1$ is meet-reducible) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md). Gate 1+2 (`check-1`, [`notes/check-check-1.md`](notes/check-check-1.md), `#1945`), 2011–Nov 2026 prior-art & *MSCS* 2017 VoR model-match (`watch-1`, [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md), `#1944`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md), `#1954`), blind Pro Gate 3 Pass-1 `PASS` (`audit-1`, [`notes/audit-audit-1.md`](notes/audit-audit-1.md), `#1960`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-1.py`, exit `0`). Internal blind audit and exact computation only — not peer review, not yet Lean-checked.
