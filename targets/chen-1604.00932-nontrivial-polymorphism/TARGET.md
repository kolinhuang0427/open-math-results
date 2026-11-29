---
source: Hubie Chen and Benoît Larose, "Asking the metaquestions in constraint tractability", arXiv:1604.00932v2 [cs.CC] (Apr 2016 / Jan 2017; ACM TOCT 9(3), Art. 13, 2017, DOI 10.1145/3134757), Section 8 "Open issues" (metaquestion-paper.tex, L2161-2186)
status: reported
owner: attack-4
created_utc: 2026-11-29T05:43:00Z
updated: 2026-11-29T09:48:00Z
identifiers:
  - arXiv:1604.00932v2
  - 10.1145/3134757
  - Chen-Larose-2016-nontrivial-polymorphism
---

# Target: Complexity of Deciding Non-Trivial and Non-Essentially-Unary Polymorphisms (Chen–Larose 2016)

## Exact Problem Statement

From Hubie Chen and Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex`, Section 8 "Open issues", L2161–2186):

> "Let us here say that a polymorphism is non-trivial if it is not a projection. What is the complexity of deciding if a given structure has a non-trivial polymorphism? The following observations can be made.
>
> **Lemma.** It is decidable to determine if a structure has a non-trivial idempotent polymorphism.
>
> *Proof.* Let $\mathbb{H}$ be a finite structure. We show that if it admits a non-trivial idempotent polymorphism, it has one of arity at most $\max(3,|H|)$. ... By Swierczkowski's lemma, if $f$ has arity 4 or more, then in fact, there exists a unique $i$ such that $f$ projects onto the $i$-th coordinate when we apply it to a tuple containing a repetition. In particular, if the arity is greater than $|H|$, $f$ is a projection, a contradiction.
>
> Observe that this lemma implies the decidability of determining presence of a non-trivial polymorphism: one can first check for a non-trivial polymorphism of arity $1$; if there is none, then every polymorphism is idempotent, and one can then invoke the algorithm of this lemma.
>
> Relatedly, one can inquire about the complexity of deciding if a given structure has a polymorphism that is not essentially unary."

Specifically: given a finite relational structure $\mathbb{H} = (H; R_1, \dots, R_m)$ represented explicitly by lists of tuples, what is the computational complexity of deciding (1) whether $\mathbb{H}$ admits a non-trivial polymorphism (not a projection), and (2) whether $\mathbb{H}$ admits a polymorphism that is not essentially unary (depends on at least two coordinates)?

## Origin Year & P vs NP Connection

- **Origin year:** **2016** (`arXiv:1604.00932v1` Apr 2016; *ACM TOCT* 2017, DOI `10.1145/3134757`), extending the algebraic CSP tractability meta-program (Bulatov–Jeavons–Krokhin 2005; Feder–Vardi 1998).
- **Connection to P vs NP:** By the algebraic CSP Dichotomy Theorem (Bulatov 2017 / Zhuk 2017/2020), when $\mathbb{H}$ is a rigid core, $\mathrm{CSP}(\mathbb{H})$ is $\mathsf{NP}$-complete unless $\mathbb{H}$ admits a non-trivial idempotent polymorphism (in fact a Taylor/WNU polymorphism), while any template whose polymorphism clone consists exclusively of essentially unary operations is unconditionally $\mathsf{NP}$-complete (Schaefer / Jeavons). Even containment in $\mathsf{NP}$ or $\mathsf{EXPTIME}$ is non-obvious because Świerczkowski's arity bound $\max(3, |H|)$ allows witness truth tables of size $|H|^{|H|}$!

## Gate 1 Novelty Receipt (`2026-11-29T05:42Z`; expanded `notes/lit-check-h1.md`)

- **`targets/` check:** `ls -d targets/*1604.00932* targets/*polymorphism*` shows only `chen-1604.00932-group-polymorphism` (which strictly covers `metaquestion-paper.tex` L2150–2157 on binary group polymorphisms).
- **`.venv/bin/python tools/novelty_grep.py "Swierczkowski" "essentially unary" "meta-problem" "1604.00932"`:** `6` lines across `2/1754` files (only `chen-1604.00932-group-polymorphism` in `last_sweep_report.json` and `Erdos36` on `Swierczkowski`).
- **`.venv/bin/python tools/isitsolved_watch.py query "Swierczkowski"` / `"essentially unary"`:** only `ErdosProblems/36` for Swierczkowski; `{}` for `"essentially unary"`.
- **Literature & citing search (2016–Nov 2026; see `notes/lit-check-h1.md`):** Audited OpenCitations/OpenAlex for `10.1145/3134757`, arXiv, and follow-ups (`Bodirsky–Weiß` `2602.00778v2` on coset-generating = $\mathsf{NP}$-c, `Delic–Syed` `2611.14379v1` on Maltsev = $\mathsf{P}$, `Kunos–Larose–Pazmiño Pullas` `2407.18167v1` confirming idempotent-triviality remains open, `Couceiro–Lehtonen` `0712.1753v2` / `Willard` 1996): all of Q1, Q1', Q2, and semiprojection existence remain open for explicit finite relational structures.
- **Unsearched scope:** Unpublished manuscripts or paywalled non-indexed proceedings.

## Candidate Settlement Summary (`PROOF.md`, `verify.py`)

**Candidate — status: `candidate` (`PROOF.md`, `verify.py` -> `PASS`, `notes/lit-check-h1.md`).** Completely settles ALL open questions in Chen–Larose (`arXiv:1604.00932v2` §8, `metaquestion-paper.tex` L2161–2186; *ACM TOCT* 9(3), Art. 13, 2017, DOI `10.1145/3134757`):
1. **Theorem 1 ($\mathsf{NEXP}$-Completeness, Even for Binary Structures):** On explicitly represented finite relational structures $\mathbb{H} = (H; R_1, \dots, R_s)$, **Q1 (`HasNonTrivialPolymorphism`)**, **Q1' (`HasNonTrivialIdempotentPolymorphism`)**, **Q2 (`NotEssentiallyUnary`)**, and **Q3 (`HasNonTrivialSemiprojection`)** are all **$\mathsf{NEXP}$-complete** under deterministic polynomial-time Karp reductions, even when every relation $R_j$ is strictly binary (arity $2$).
   - *Upper bound (`PROOF.md` §2):* Self-contained proof of the generalized Świerczkowski / Couceiro–Lehtonen lemma (Lemma 1) yielding universal arity cap $k \le \max(3, |H|)$ for all four problems (including non-cores for Q2) and $\mathsf{NEXP}$ verification time $2^{O(N \log N)}$.
   - *Lower bound (`PROOF.md` §§3–5):* Self-contained Cook–Levin reduction from $1$-tape $\mathsf{NEXP}$ TMs to Corner-Constrained $2^m \times 2^m$ Exponential Tiling ($\mathsf{ExpTile}$, Lemma 4), followed by a poly-time reduction to a binary structure $\mathbb{H}_{\mathcal{I}}$ on $n = 4m + 3 + |Q|$ elements ($O(n^4)$ binary tuples) whose unique active arity is $k = 2m + 3 \ge 5$, using $B_0(4)$ over all $4$-subsets to kill arities $1, 2, 3$ (Lemmas 2–3) and subset-selection / value-clamping / binary-increment gadgets to encode $2^m \times 2^m$ tilings as $k$-ary semiprojections (Lemmas 5–6).
2. **Corollary 2 (Linear Tightness of Arity Bound):** Explicit polynomial-size binary structures $\mathbb{H}_m$ on $n_m = 4m + 5$ elements force minimum non-trivial / non-essentially-unary arity $k_m = 2m + 3 = \frac{1}{2}n_m + \frac{1}{2} = \Theta(|H_m|)$.
3. **Scope note:** Our reduction uses $O(|H|^4)$ binary relations; the restricted case of a *single* binary relation (e.g., Słupecki/idempotent-trivial reflexive digraphs, Kunos–Larose–Pazmiño Pullas `2407.18167v1` Problem 3) remains open and is not claimed.
