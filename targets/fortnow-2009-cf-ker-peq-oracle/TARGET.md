source: Lance Fortnow and Joshua A. Grochow, "Complexity Classes of Equivalence Problems Revisited", arXiv:0907.4775v2 (Information and Computation 209(4):748–763, 2011, DOI: 10.1016/j.ic.2011.01.006)
status: reported
owner: attack-2
started: 2026-11-29T12:51:31Z
updated: 2026-11-29T15:50:00Z
identifiers: arXiv:0907.4775, DOI:10.1016/j.ic.2011.01.006, CF != Ker = PEq oracle, CF = Ker vs P != NP

# Oracles Separating Equivalence-Relation Classes ($\mathsf{CF} \neq \mathsf{Ker} = \mathsf{PEq}$ and $\mathsf{CF} = \mathsf{Ker}$ vs $\mathsf{P} \neq \mathsf{NP}$)

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/0907.4775/kernels.tex`, Section 5.2 (*Oracles for $\mathsf{PEq}$, $\mathsf{Ker}$, and $\mathsf{CF}$*), lines 763–765 (and Section 6.1, line 784):

> **Open Question 5.10 (`open:CFvsKer`, L763).** Does $\mathsf{CF} = \mathsf{Ker}$ imply $\mathsf{P} = \mathsf{NP}$? Or is there an oracle relative to which $\mathsf{CF} = \mathsf{Ker}$ but nonetheless $\mathsf{P} \neq \mathsf{NP}$? Further, is there an oracle relative to which $\mathsf{P} \neq \mathsf{NP}$ but $\mathsf{CF} = \mathsf{Ker} = \mathsf{PEq}$?
>
> **Open Question 5.11 (`open:CF!=Ker=PEq`, L765).** Is there an oracle relative to which $\mathsf{CF} \neq \mathsf{Ker} = \mathsf{PEq}$?
>
> **Section 6.1 Logspace Question (L784).** Does $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL})$ imply $\mathsf{NL} = \mathsf{UL}$?

Where (`kernels.tex` lines 169–176, 304–306):
- $\mathsf{PEq}$: equivalence relations $R \subseteq \Sigma^* \times \Sigma^*$ decidable in $\mathsf{P}$.
- $\mathsf{Ker} = \mathsf{Ker}(\mathsf{FP})$: equivalence relations $R = \{(x,y) : f(x) = f(y)\}$ for a complete invariant $f \in \mathsf{FP}$.
- $\mathsf{CF} = \mathsf{CF}(\mathsf{FP})$: equivalence relations with a canonical form $f \in \mathsf{FP}$ ($x \sim_R f(x)$ and $x \sim_R y \iff f(x) = f(y)$).
- Subscript $p$ ($\mathsf{CF}_p, \mathsf{Ker}_p, \mathsf{PEq}_p$) restricts to polynomially bounded equivalence relations ($x \sim_R y \implies |x| \le p(|y|)$).

## Connection to P vs NP / Structural Complexity

In `0907.4775` Theorem 5.5 (`thm:oracles`), Fortnow and Grochow construct oracles for $\mathsf{CF} \neq \mathsf{Ker} \neq \mathsf{PEq}$ and for $\mathsf{CF}_p = \mathsf{Ker}_p \land \mathsf{Ker} \neq \mathsf{PEq}$, leaving the remaining two regimes open (`CF != Ker = PEq` and `CF = Ker` with `P != NP`). By their structural collapse theorems:
- $\mathsf{CF} = \mathsf{Ker} \implies \mathsf{NPMV}_g \subseteq_c \mathsf{NPSV}_g \implies \mathsf{NP} = \mathsf{UP} \land \mathsf{PH} \subseteq \mathsf{S}_2[\mathsf{NP}\cap\mathsf{coNP}] \subseteq \mathsf{ZPP}^{\mathsf{NP}}$ (Theorem 4.1 / Corollary 4.2) and rules out deterministic collision-free hash functions (Proposition 4.12) and factoring hardness (Proposition 1.6).
- $\mathsf{Ker} = \mathsf{PEq} \implies \mathsf{UP} \subseteq \mathsf{BQP}$ (Theorem 4.3), while $\mathsf{PromiseKer} = \mathsf{PromisePEq} \implies \mathsf{NP} \subseteq \mathsf{BQP} \cap \mathsf{SZK} \land \mathsf{PH} = \mathsf{AM}$ (Theorem 4.6).
Thus resolving either open oracle question calibrates whether collapsing complete invariants to decision ($\mathsf{Ker} = \mathsf{PEq}$) or canonical forms to complete invariants ($\mathsf{CF} = \mathsf{Ker}$) forces $\mathsf{P} = \mathsf{NP}$ or even $\mathsf{NPMV}_g \subseteq_c \mathsf{NPSV}_g$ in all relativized worlds.

## Gate 1 Novelty Receipt (Checked 2026-11-29T00:35Z–00:51Z)

- `ls targets/`: 0 targets cover `0907.4775`, `PEq`, `CF`, or equivalence-class oracles.
- `tools/novelty_grep.py "0907.4775" "PEq" "CFshort" "Equivalence Problems Revisited"`: 0 hits.
- `tools/isitsolved_watch.py query "PEq" "canonical form" "complete invariant"`: 0 hits.
- `gh search code "0907.4775"` / `"CF != Ker"`: only arXiv metadata / Fortnow pubs bib; 0 solutions.
- Crossref + OpenCitations for `DOI:10.1016/j.ic.2011.01.006` (17 citers, including Grochow 2023 `arXiv:2301.07123` *Polynomial-Time Axioms of Choice*, Lysikov–Walter 2025 `2411.04639`, Grochow–Qiao 2023/2024 `2306.03135`, Allender–Grochow–van Melkebeek–Moore–Morgan 2018, Gao–Ziegler 2017): checked `2301.07123/AC.tex` and web search; none resolves `open:CF!=Ker=PEq` or `open:CFvsKer`. Status: **genuinely open** since 2009.

## Candidate Resolution (`attack-2`, `2026-11-29T14:10:15Z`)

- **Proof (`PROOF.md`):**
  - **Theorem 1 & Corollary 1 (completely settles all three parts of Open Question 5.10, `open:CFvsKer`):** Via Ladner delayed diagonalization, for **every** oracle $A \subseteq \{0, 1\}^*$ and every unbounded nondecreasing polynomial-time computable $\beta(n) = \omega(1)$, $\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) \implies \mathsf{P}^A = \mathsf{NP}^A$. In particular, $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$ for every oracle $A$, answering the three parts of `open:CFvsKer` **YES**, **NO**, and **NO**.
  - **Corollary 2 (sharpness & Open Question 5.11 reduction):** Combined with Theorem 5.5(2), polynomial boundedness ($\beta(n) = O(1)$ vs. $\omega(1)$) is the exact sharp boundary ($\mathsf{CF}_p^B = \mathsf{Ker}_p^B \land \mathsf{CF}^B \neq \mathsf{Ker}^B$ on Fortnow–Grochow's oracle $B$). Moreover, an oracle $O$ satisfies $\mathsf{CF}^O \neq \mathsf{Ker}^O = \mathsf{PEq}^O$ iff $\mathsf{P}^O \neq \mathsf{NP}^O \land \mathsf{Ker}^O = \mathsf{PEq}^O$. **Open Question 5.11 (`open:CF!=Ker=PEq`) itself remains open.**
  - **Theorem 2 (resolves Section 6.1, L784):** Space-and-step-bounded Ladner delayed diagonalization on $\mathrm{STCON}$ proves $\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$ (hence $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL} \implies \mathsf{NL} = \mathsf{UL}$, non-vacuously even alongside Hoza's Nov 2026 ECCC TR26-323 claim of $\mathsf{NL} = \mathsf{UL}$).
- **Verification:** `verify.py` (5 exact-arithmetic, zero-floating-point suites, AST-audited) exits `0` / `PASS`.
- **Literature check:** `notes/lit-check-h4.md` confirms 0 prior resolutions across 1984–Nov 2026 (including Grochow 2023 `2301.07123`, Finkelstein–Hescott 2016 `1604.08558`, all citers of FG11 and BG84a/b).
