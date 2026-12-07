---
source: "Jukna, Razborov, Savický, Wegener, ECCC TR97-023 (1997) §4 / Comput. Complex. 8(4):357–370 (1999); Jukna, Boolean Function Complexity (Springer, 2012) §14.9 Research Problem 14.33"
status: reported
owner: attack-63
updated: 2026-12-07T08:03:00Z
identifiers:
  eccc: "TR97-023"
  doi: "10.1007/s000370050005"
  doi_conference: "10.1007/bfb0029975"
  book_doi: "10.1007/978-3-642-24508-4"
---

# Jukna–Razborov–Savický–Wegener (1997/1999) §4 & Jukna (2012) Problem 14.33: Eliminating `log n` in Decision Tree Size vs. Weight

## Verbatim Problem Statements

### Primary Source 1 (`ECCC TR97-023`, §2 Theorem 2.1 p. 3 & §4 p. 11)
> **Theorem 2.1** Let $f$ be a nonconstant Boolean function in $n$ variables, $s = \mathrm{dnf}(f)$, $t = \mathrm{dnf}(\neg f)$, and
> $$r(f) = \lfloor \log_2(s+t)\ln(st) \rfloor + 1.$$
> Then $f$ has a (deterministic) decision tree of a size bounded by
> $$\sum_{i=0}^{r(f)} \binom{n}{i} = \exp\big(O(\log n \log^2 N)\big),$$
> where $N = s + t$ is the weight of $f$.
>
> **4 Open Problems (p. 11):**
> "Finally, can one get rid of the peculiar $\log n$ factor in the exponent in Theorem 2.1?"

### Primary Source 2 (`Jukna 2012`, *Boolean Function Complexity: Advances and Frontiers*, Ch. 14 §14.9, p. 421 / PDF p. 428)
> **14.32 Theorem (Ehrenfeucht and Haussler 1989)** Let $f$ be a boolean function of $n$ variables and $N = \mathrm{dnf}(f) + \mathrm{dnf}(\neg f)$ be its weight. Then $\mathrm{Size}(f) \le n^{O(\log^2 N)}$.
>
> **14.33 Research Problem**
> "Is it possible to improve the upper bound $\mathrm{Size}(f) \le n^{O(\log^2 N)}$ in Theorem 14.32 to $\mathrm{Size}(f) \le 2^{O(\log^2 N)}$?"

*(Note: in Savický's proof in Jukna 2012 p. 420–421, $s$ should be $2\log^2 N$ rather than $2\log_2 N$ to yield $N e^{-s/(2\log N)} \le N e^{-\log N} < 1$, matching `TR97-023` Theorem 2.1's $r(f) = O(\log^2 N)$.)*

## Definitions & Normalization
For any Boolean function $f : \{0,1\}^n \to \{0,1\}$:
- $\mathrm{Size}(f)$ (denoted $\mathrm{dt}(f)$ in `TR97-023`) is the minimum number of leaves in a deterministic decision tree computing $f$.
- $\mathrm{dnf}(f)$ is the minimum number of monomials (terms) in a Disjunctive Normal Form formula for $f$ (so $\mathrm{cnf}(f) = \mathrm{dnf}(\neg f)$).
- $N = N(f) := \mathrm{dnf}(f) + \mathrm{dnf}(\neg f)$ is the **weight** of $f$.
- Lower bound (`TR97-023` / Theorem 14.34): there exist explicit functions (iterated NAND) with $\mathrm{Size}(f) = N^{\Omega(\log N)} = 2^{\Omega(\log^2 N)}$. Thus a positive answer (`YES`) makes $\mathrm{Size}(f) \le 2^{O(\log^2 N)}$ tight in the exponent; a negative answer (`NO`) requires a family with $\mathrm{Size}(f) = 2^{\omega(\log^2 N)}$ (note that `n_ess(f) <= dnf(f)*dnf(\neg f)` below already caps the worst case at $2^{O(\log^3 N)}$).

## Gate 1 Novelty Receipt
- `tools/novelty_grep.py "decision tree size" "dnf" "14.33" "TR97-023"`: 0 matching targets/claims (`62` unrelated DNF strings across snapshots).
- `tools/isitsolved_watch.py query "Jukna"` and `"decision tree"`: 0 matching resolutions (`IIS-C-2143` is unrelated `1203.5414v2`).
- Citation & follow-up audit:
  - OpenCitations (`10.1007/s000370050005`: 18 citers; `10.1007/bfb0029975`: 7 citers), Semantic Scholar (`JRSW99`: 40 citations; Jukna 2012: 48 citations), OpenAlex (`W10927739`: 33 citations), arXiv, and ECCC checked through 2026.
  - Nitin Saurabh, *Boolean Function Complexity* MPII 2019 Lecture 7 (`https://nitinsau.github.io/teaching/BFC19-mpii/lecture7.pdf`), Open Problem 1.1: explicitly still lists `L_dt(f) <= 2^{O(log^2 N)}` as open.
  - Yogesh Dahiya and Meena Mahajan, *"On (Simple) Decision Tree Rank"* (`arXiv:2209.12877` / *Theor. Comput. Sci.* 2023, `10.1016/j.tcs.2023.114177`), §7.1 p. 21: explicitly cites the $\exp(O(\log n \log^2 N(f)))$ bound and its optimality up to the $\log n$ factor.
  - Arkadev Chattopadhyay, Yogesh Dahiya, Nikhil S. Mande, Jaikumar Radhakrishnan, Swagato Sanyal, *"Randomized versus Deterministic Decision Tree Size"* (`STOC 2023` / `ECCC TR22-185`): studies $\mathrm{RSizedt}(f)$ vs $\mathrm{DTSize}(f)$ and `Rank(f)`, does not resolve Problem 14.33.
  - **Verdict:** **Genuinely OPEN.**

## Candidate Resolution (`attack-63`, `2026-12-07T07:30:00Z`)
- **Gate 2 Novelty:** **PASS** (`watch-e`, `#859`, [`notes/novelty-gate2.md`](notes/novelty-gate2.md)).
- **Result (`PROOF.md`):** **YES** (affirmative resolution of `ECCC TR97-023` §4 & Jukna 2012 Research Problem 14.33). Via an adaptively biased product-distribution split lemma (Lemma 1) and quadratic log-potential drop (Lemma 2), **Theorem 1** proves that every Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ with $s = \mathrm{dnf}(f)$, $t = \mathrm{dnf}(\neg f)$, and weight $N = s + t$ satisfies $\mathrm{Size}(f) \le 2^{2 \log_2(2s)\log_2(2t)} \le 2^{2 \log_2^2 N} = N^{2 \log_2 N}$ (for non-constant $f$, and $1 = 2^{2 \log_2^2 1}$ for constant $f$), completely eliminating the $\log n$ factor and matching the $2^{\Omega(\log^2 N)}$ lower bound up to the constant in the exponent. **Corollary 1** yields a constructive decision-tree separator and counterexample algorithm: on any disjoint DNF pair $(D, E)$, it either outputs a counterexample $x^*$ with $D(x^*) = E(x^*) = 0$ or outputs a decision tree $\mathcal{T}$ of size $\le \Psi(s, t)$ separating $D$ and $E$ ($D \le \mathcal{T} \le \neg E$, computing $D = \neg E$ whenever $D \lor E \equiv 1$). **Theorem 2** applies the same method to prove that tree-like resolution (`tl-Res`) simulates `Hitting` proofs of size $m$ in size $\le 2 \cdot 2^{\log_2^2(2m)} - 1$ ($= m^{O(\log m)}$ for $m \ge 2$), answering the open question of Filmus–Hirsch–Riazanov–Smal–Vinyals (`arXiv:2302.06241v2` §4.1 L1265).
- **Verification (`verify.py`):** `.venv/bin/python -W error -u targets/jukna-tr97-023-decision-tree-weight/verify.py` exits `0` (`PASS`), all 7/7 exact integer/`Fraction` suites passing (AST self-audit: `0` floats, `0` complex, `0` `ast.Div`, pure stdlib). Ready for blind audit.
