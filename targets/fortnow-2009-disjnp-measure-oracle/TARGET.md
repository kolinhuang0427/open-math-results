source: Lance Fortnow, Jack H. Lutz, and Elvira Mayordomo, "Inseparability and Strong Hypotheses for Disjoint NP Pairs", arXiv:0902.2674v4 (STACS 2010, pp. 395–404; Theory of Computing Systems 51(2):229–244, 2012, DOI: 10.1007/s00224-011-9326-7)
status: reported
owner: attack-3
updated: 2026-11-29T19:08:00Z
identifiers: arXiv:0902.2674, STACS 2010, DOI:10.1007/s00224-011-9326-7, Fortnow-Lutz-Mayordomo Conjecture, H = K \oplus R

# Oracle Separating $\mu(\mathrm{NP}\mid\mathrm{EXP})\neq 0$ from $\mu(\mathrm{DisjNP}\mid\mathrm{DisjEXP})=0$

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/0902.2674/section6short.tex`, lines 54–70 (Section 6, *Oracle Results*, unnumbered Conjecture following Theorem 6.4/`the65`):

> **Conjecture.** There exists an oracle $H$ relative to which $\mu(\mathrm{NP}\mid\mathrm{EXP})\neq 0$ but $\mu(\mathrm{disjNP}\mid\mathrm{disjEXP})=0$.
>
> Let $K$ be a $\mathrm{PSPACE}$-complete set, $R$ be a ``random'' oracle and let
> $$H = K \oplus R = \{\langle 0, x \rangle \mid x \in K\} \cup \{\langle 1, y \rangle \mid y \in R\}.$$
> Kautz and Miltersen show in `[KauMil94]` that relative to $H$, $\mu(\mathrm{NP}\mid\mathrm{EXP}) \neq 0$. Kahn, Saks and Smyth `[KaSaSm00]` combined with unpublished work of Impagliazzo and Rudich show that relative to $H$ there is a polynomial-time algorithm that solves languages in $\mathrm{NP}\cap\mathrm{coNP}$ on average for infinitely-many lengths which would imply $\mu(\mathrm{NP}\cap\mathrm{coNP}\mid\mathrm{EXP}) = 0$ relative to $H$. We conjecture that one can modify this proof to show $\mu(\mathrm{disjNP}^H\mid\mathrm{disjEXP}^H) = 0$.

Where (`section5short.tex` lines 7–14, 50–92):
- Each disjoint pair $(A,B)$ is coded over $\{-1,0,1\}^\infty$ by $T[n] = 1$ if $s_n \in A$, $-1$ if $s_n \in B$, $0$ if $s_n \notin A\cup B$.
- A *pair martingale* $d: \{-1,0,1\}^* \to [0,\infty)$ satisfies $d(w) = \frac{1}{4}d(w0) + \frac{3}{8}d(w1) + \frac{3}{8}d(w(-1))$ (equivalently any positive triple summing to $1$).
- $\mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$ iff there is a $p_2^H$-computable ($2^{(\log N)^{O(1)}}$-time in prefix length $N$) pair martingale succeeding on $\mathrm{disjNP}^H \cap \mathrm{disjEXP}^H = \mathrm{disjNP}^H$.

## Connection to P vs NP / Structural Complexity

Fortnow–Lutz–Mayordomo (Theorem 5.3) prove $\mu(\mathrm{disjNP}\mid\mathrm{disjEXP}) \neq 0 \implies \mu(\mathrm{NP}\mid\mathrm{EXP}) \neq 0$ (and further $\implies \mathrm{disjNP}$ contains $2^{(\log n)^k}$-generic pairs $\implies$ $\mathrm{TIME}(2^{n^k})$-inseparable pairs $\implies \mathrm{P}\neq\mathrm{NP}$). Of the four new upper implications in their strong-hypothesis hierarchy (Figure 1), they construct relativized counterexamples for three (Theorems 6.2–6.4), leaving **only** the converse $\mu(\mathrm{NP}\mid\mathrm{EXP})\neq 0 \implies \mu(\mathrm{disjNP}\mid\mathrm{disjEXP})\neq 0$ open even under relativization. Settling this conjecture clarifies whether Lutz's $\mu(\mathrm{NP}\mid\mathrm{EXP})\neq 0$ hypothesis is strictly weaker than $\mu(\mathrm{disjNP}\mid\mathrm{disjEXP})\neq 0$ in relativizable complexity, and probes the exact boundary between Kahn–Saks–Smyth total-function decision-tree bounds (`NP \cap coNP`) and **partial / promise** DNF-pair bounds (`DisjNP`).

## Gate 1 Novelty Receipt (Checked 2026-11-29T07:35Z–07:53Z)

- `ls targets/` & `grep` over `targets/*/TARGET.md`: 0 targets cover `0902.2674`, `DisjEXP`, or $\mu(\mathrm{DisjNP}\mid\mathrm{DisjEXP})$ (related `pudlak-2003-tfnp-disjconp-oracle` and `razborov-1994-disjnp-complete` study completeness / inseparability, not resource-bounded measure).
- `tools/novelty_grep.py "DisjNP" "mu(DisjNP"`: 0 hits on `0902.2674` or `mu(DisjNP`.
- `tools/isitsolved_watch.py query "DisjNP"`: 0 hits.
- `gh search code "0902.2674"` / `"mu(DisjNP"`: only Lutz's own publication list and arXiv mirrors; 0 solutions.
- Crossref + OpenCitations for `DOI:10.1007/s00224-011-9326-7` (2012 journal version): only 2 citing papers indexed (`10.1007/s00224-022-10096-7` = Lutz–Lutz–Mayordomo 2022/2023 *Dimension and the Structure of Complexity Classes*, arXiv:`2109.05956v1`; `10.1142/s0218196725500225` = Jackson 2025). Inspected `2109.05956/dscc.tex`: it cites `[FoLuMa12]` only to prove the dimension analogue $\dim(\mathrm{disjNP}\mid\mathrm{disjEXP})=1 \implies \dim(\mathrm{NP}\mid\mathrm{EXP})>0$ and leaves the oracle conjecture untouched.
- arXiv API query (`all:DisjEXP`): returns only `0902.2674v4`. Status: **genuinely open** since 2009.

## Resolution

Settled affirmatively in `PROOF.md` (Corollary 5.1) for the candidate oracle $H = K \oplus R$ ($K = \mathrm{TQBF}$, Lebesgue-almost every $R$): Part I (`Lemma 3.1`, `Theorem 3.2`) proves $\mu(\mathrm{NP}^{K\oplus R}\mid\mathrm{EXP}^{K\oplus R}) \neq 0$ a.s. via adaptive-filtration stopped supermartingales on explicit prefix-free $L_{R,k} \in \mathrm{NP}^{K\oplus R}$; Part II (`Lemmas 4.1–4.3`, `Theorems 4.4–4.5`, `Corollary 5.1`) constructs a single $O(N^2)$-time ($\mathrm{p}^{K\oplus R}$-computable) universal pair martingale via Dual BKR (Reimer's Butterfly Theorem), $W^3$-wise independent $\mathbb{F}_{2^d}$ sampling, Bazzi–Razborov, $2W$-round Markov–Dual-BKR querying, Stockmeyer–Meyer $\mathrm{PSPACE}$ reduction to $K$, and Lévy $0$–$1$ / Azuma–Hoeffding concentration, proving $\mu_{\mathrm{p}}^{K\oplus R}(\mathrm{disjNP}^{K\oplus R}) = 0$ (hence $\mu(\mathrm{disjNP}^{K\oplus R}\mid\mathrm{disjEXP}^{K\oplus R}) = 0$) a.s. Verified by `verify.py` (Suites 1–5) and `notes/indep_check_check-1.py` (zero-float `PASS`), audited PASS in `AUDIT.md`, and Gate 3 novelty PASS in `notes/novelty-gate3-watch-5.md`. Unrelativized $\mu(\mathrm{NP}\mid\mathrm{EXP}) \neq 0 \stackrel{?}{\implies} \mu(\mathrm{disjNP}\mid\mathrm{disjEXP}) \neq 0$ remains open.
