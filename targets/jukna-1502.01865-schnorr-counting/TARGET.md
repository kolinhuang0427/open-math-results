---
source: Stasys Jukna, "Lower Bounds for Monotone Counting Circuits", ECCC TR14-169 (Dec 2014) / arXiv:1502.01865v1 [cs.CC] (Feb 2015, PDF rev. Oct 2018; countcirc-arch.tex L1299-1308) / Discrete Applied Mathematics 213:139-152 (Aug 2016, DOI 10.1016/j.dam.2016.04.024), Section 10, Problem 3
status: reported
owner: scout-1
created_utc: 2026-11-29T10:34:00Z
updated: 2026-11-29T14:40:00Z
identifiers:
  - arXiv:1502.01865
  - ECCC:TR14-169
  - 10.1016/j.dam.2016.04.024
  - jukna-schnorr-counting
  - monotone-counting-circuits
  - separated-polynomial
---

# Target: Extending Schnorr's Separatedness Lower Bound to Monotone Counting Circuits (Jukna 2014/2015 Problem 3)

## Exact Problem Statement

From Stasys Jukna, *"Lower Bounds for Monotone Counting Circuits"*, `arXiv:1502.01865v1` (`countcirc-arch.tex` Section 10 "Open Problems", L1299–1308; `ECCC TR14-169` Dec 2014; *Discrete Applied Mathematics* 213 (2016), pp. 139–152, `DOI 10.1016/j.dam.2016.04.024`):

> "Finally, it would be interesting to extend to the case of counting $\{+,\times\}$-circuits one of the first lower-bounds arguments for computing $\{+,\times\}$-circuits suggested by Schnorr in [17]. Namely, he proved that $\mathrm{C}(f) \geqslant |\mathrm{mon}(f)| - 1$ holds, if the polynomial $f$ is *separated* in the following sense: for every two monomials $p \neq q$ of $f$, their product $p q$ does not contain any third monomial $r \notin \{p, q\}$ of $f$ as a factor (see also [13, Sect. 8] for a somewhat simpler proof). This criterion allows to easily prove strong lower bounds for some polynomials. For example, using it, one can easily show that $\mathrm{C}(f) \geqslant \binom{n}{r} - 1$ holds for the $r$-clique polynomial $f = \mathrm{Clique}_{n,r}$. This polynomial is separated, because the union of no two $r$-cliques (sets of edges of complete subgraphs of $K_n$ with $r$ nodes) can contain a third $r$-clique.
>
> **Problem 3.** Can Schnorr's argument for $\mathrm{C}(f)$ be extended to $\mathrm{C}_{0/1}(f)$?"

### Primary Definitions (`countcirc-arch.tex` Section 1, L93–153 & L207–211)

- A multivariate polynomial $f(x_1,\dots,x_n) = \sum_{e \in \mathbb{N}^n} c_e \prod_{i=1}^n x_i^{e_i}$ has $c_e \in \mathbb{N} = \{0,1,2,\dots\}$ ($x_i^0 = 1$). It is *multilinear* if $c_e = 0$ for all $e \notin \{0,1\}^n$.
- $\mathrm{mon}(f)$ is the set of monomials appearing in $f$ with nonzero coefficients, and $\mathrm{sup}(f)$ is the *support* of $f$, i.e., the family of sets of variables of monomials in $\mathrm{mon}(f)$.
- A monotone arithmetic ($\{+,\times\}$-) circuit is a DAG with fanin-$0$ input nodes corresponding to variables $x_1,\dots,x_n$ and fanin-$2$ addition ($+$) and multiplication ($\times$) gates; its size is the number of gates. Let $F$ be the polynomial syntactically produced at the output gate:
  - the circuit *computes* $f$ if $F(a) = f(a)$ for all $a \in \mathbb{N}^n$ ($\mathrm{C}(f)$ = minimum size);
  - the circuit *counts* $f$ if $F(a) = f(a)$ for all $a \in \{0,1\}^n$ ($\mathrm{C}_{0/1}(f)$ = minimum size).

## Origin Year & Connection to P vs NP

- **Origin year:** **2014/2015** (`ECCC TR14-169` Dec 2014; `arXiv:1502.01865v1` Feb 2015; *DAM* 2016; 11–12 years old), extending Schnorr's 1976 monotone arithmetic circuit criterion (`TCS` 2(3):305–315, 1976).
- **Connection to P vs NP / Valiant's VP vs VNP:** Monotone counting complexity $\mathrm{C}_{0/1}(f)$ sits strictly between Valiant's monotone arithmetic circuits $\mathrm{C}(f)$ (VP/VNP monotone analogue) and monotone Boolean circuits $\mathrm{D}(f)$ (the Razborov–Alon–Boppana $NP \not\subseteq \text{mP/poly}$ line). Unlike computing circuits, counting circuits satisfy $x^2 = x$ on $\{0,1\}^n$, breaking degree/monomial monotonicity ($\mathrm{sup}(f \cdot g)$ can shrink) and permitting exponential savings even for multilinear polynomials (Jukna `1502.01865` Theorem 2). Determining whether Schnorr's classical $|\mathrm{mon}(f)| - 1$ union-gate lower bound survives multiplicative idempotence $x^2 = x$ settles whether this foundational lower-bound tool lifts to counting complexity and $\{\cup, *\}$-approximating circuits.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-29T09:58:00Z` – `2026-11-29T10:35:00Z`
- **Local directory check:** `ls targets/` contains zero `jukna-1502.01865*` or `schnorr*` entries.
- **`.venv/bin/python tools/novelty_grep.py "1502.01865" "TR14-169" "monotone counting" "Schnorr"`:** `0` matches across `1502.01865`, `TR14-169`, `monotone counting` (only unrelated Schnorr lattice/cryptography references).
- **`.venv/bin/python tools/isitsolved_watch.py query "monotone counting" "Schnorr" "1502.01865"`:** `{}` (0 matches).
- **Citation & literature sweep (2014–Nov 2026):**
  - Retrieved all **5** OpenCitations/Crossref citing papers of `10.1016/j.dam.2016.04.024` (`arXiv:1502.01865`):
    1. Grochow (`10.4086/toc.2017.v013a018`, *Theory of Computing* 2017): extended formulations vs monotone projections (does not study `C_{0/1}` or Schnorr).
    2. Cseresnyes–Seiwert (`10.1007/978-3-030-62536-8_3` 2020 & `10.1016/j.jcss.2021.10.004` 2022): regular expression length via arithmetic formulas.
    3. Komarath–Pandey–Rahul (`10.1007/s00453-023-01108-0`, *Algorithmica* 2023): monotone arithmetic complexity of graph homomorphism polynomials.
    4. Jukna (`arXiv:2207.08701v3` Nov 2023 / `10.1016/j.dam.2024.09.023`, *Discrete Applied Mathematics* 360:307–327, 2025, *"Notes on Boolean Read-k and Multilinear Circuits"*): inspected full PDF (`pp. 1–31`); Remark 5 (`p. 18`) cites Schnorr only for $\mathrm{Arith}(\mathcal{A}) \ge |\mathcal{A}|-1$ and Krieger for $\mathrm{B}_{\mathrm{lin}}^+$, with no `C_{0/1}` or $\{\cup, *\}$-circuit Schnorr extension.
  - Checked Jukna's follow-up (`SIAM J. Discrete Math.` 30(4):2064–2085, 2016, `10.1137/16M1064738`, *"Tropical Complexity, Sidon Sets, and Dynamic Programming"*, full PDF `pp. 1–22`): extends Schnorr/Gashkov–Sergeev to Minkowski sumset $(\cup, +)$ circuits over $\mathbb{N}^n$ and tropical circuits ($|\mathcal{B}|/2$), NOT to counting circuits $\mathrm{C}_{0/1}(f)$ or set-union/join $(\cup, *)$ circuits over $2^{[n]}$ (`x^2 = x`).
  - Checked arXiv/web for `"Schnorr" "C_{0/1}"`, `"cover-free" "counting circuits"`, `"approximating circuits" "Schnorr"`, and Jukna's publications page: `arXiv:1502.01865v1` PDF itself was last compiled Oct 2, 2018 with Problem 3 open.
- **Unsearched scope:** Paywalled proceedings or unpublished manuscripts without Crossref/OpenCitations links to `10.1016/j.dam.2016.04.024`.

## Candidate Settlement Summary (`PROOF.md`, `verify.py`)

**Candidate — status: `candidate` (`PROOF.md`, `verify.py` -> `PASS`).** Completely settles Jukna's Problem 3 with a sharp dichotomy between support-separated (e.g., multilinear separated) polynomials and general non-multilinear separated polynomials:

1. **Theorem A (Affirmative Extension to Support-Separated / Multilinear Polynomials and Approximating $\{\cup, *\}$-Circuits):** For every family $\mathcal{F} \subseteq 2^{[n]}$, let $\mathrm{sep}(\mathcal{F}) := \max\{|P| - 1 : P \subseteq \mathcal{F} \text{ is separated inside } \mathcal{F}\}$, where $P$ is *separated inside $\mathcal{F}$* if for all distinct $X, Y \in P$ and all $Z \in \mathcal{F}$, $Z \subseteq X \cup Y \implies Z \in \{X, Y\}$. Every $\{\cup, *\}$-circuit producing $\mathcal{F}$ (even with constant inputs $\emptyset$ and $\{\emptyset\}$) contains at least $\mathrm{sep}(\mathcal{F})$ union ($\cup$) gates. Consequently, for every polynomial $f$ with nonnegative integer coefficients, $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f))$. Whenever $\mathrm{sup}(f)$ is separated — in particular, for **every multilinear separated polynomial $f$** (such as $\mathrm{Clique}_{n,r}$) — we obtain $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge |\mathrm{mon}(f)| - 1$ unconditionally.
2. **Theorem B (Exponential Failure for General Non-Multilinear Separated Polynomials):** Under Jukna's literal definition (where $f$ is any polynomial in $\mathbb{N}[x_1,\dots,x_n]$ without multilinearity assumed), the bound $\mathrm{C}_{0/1}(f) \ge |\mathrm{mon}(f)| - 1$ **fails exponentially**. For every separated (cover-free) family $\mathcal{A} \subseteq 2^{[n]}$, the non-multilinear polynomial $f_{\mathcal{A}}(x) = \sum_{S \in \mathcal{A}} (\prod_{i \in S} x_i^3)(\prod_{j \notin S} x_j)$ is separated (so $\mathrm{C}(f_{\mathcal{A}}) \ge |\mathcal{A}| - 1$), yet $\mathrm{C}_{0/1}(f_{\mathcal{A}}) \le n - 1 + 2\lfloor\log_2 |\mathcal{A}|\rfloor$ with no constant inputs. An explicit Steiner triple system $S(2,3,13)$ on $n = 13$ variables gives homogeneous degree-$19$ separated $f$ with $|\mathrm{mon}(f)| = 26$ and $\mathrm{C}_{0/1}(f) \le 18 < 25$ ($12$ product gates and $6$ addition gates); asymptotically, explicit $2$-cover-free families of size $2^{\Omega(n)}$ give $|\mathrm{mon}(f)| = 2^{\Omega(n)}$ vs $\mathrm{C}_{0/1}(f) = O(n)$.
