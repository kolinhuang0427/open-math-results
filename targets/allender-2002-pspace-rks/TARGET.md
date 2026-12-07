source: E. Allender, H. Buhrman, M. Koucký, D. van Melkebeek, D. Ronneburger (2002/2006), "Power from Random Strings", FOCS 2002 / ECCC TR02-028 / SIAM J. Comput. 35(6):1467-1493 (2006), Section 5 (Open Problems)
status: reported
owner: attack-145
updated: 2026-12-07T17:31:30Z
identifiers: Power from Random Strings, R_KS, P^{R_{KS}}, ZPP^{R_{KS}}, ECCC TR02-028, Allender 2002

# Is PSPACE Contained in P^{R_{KS}}? (Allender et al., 2002/2006)

## Exact Statement
Following Allender et al. (2006, §2.2, Definitions 6, 12, and 15), for a 2-worktape universal Turing machine $U$ (with space measured as the total number of read-write tape cells visited during the computation) and end-of-string marker $x_{|x|+1} = *$, let $KS_U(x) = \min\{ |d| + s : \forall b \in \{0,1,*\}\; \forall i \le |x| + 1,\; U^d(i, b) \text{ accepts in } s \text{ space} \iff x_i = b \}$, and let $R_{KS_U} = \{ x \in \{0,1\}^* : KS_U(x) \ge |x|/2 \}$. Given that $\mathrm{PSPACE} = \mathrm{ZPP}^{R_{KS}} \subseteq \mathrm{P}^{R_C}$ and $R_{KS}$ is complete for $\mathrm{PSPACE}$ under $\mathrm{P/poly}$-truth-table reductions, **is $\mathrm{PSPACE} \subseteq \mathrm{P}^{R_{KS}}$** (equivalently, $\mathrm{PSPACE} = \mathrm{P}^{R_{KS}}$)?

## Origin & P-vs-NP Connection
- **Origin year:** 2002 (FOCS 2002 / ECCC TR02-028; journal SIAM J. Comput. 2006).
- **Connection to P vs NP:** Characterizes the deterministic vs zero-error randomized power of space-bounded meta-complexity / Kolmogorov-random strings $R_{KS}$ for $\mathrm{PSPACE}$, sitting directly on the hardness-vs-randomness bridge (Nisan-Wigderson reconstruction with an $R_{KS}$ distinguisher) between $\mathrm{P}$, $\mathrm{ZPP}$, and $\mathrm{PSPACE}$.

## Gate 1 & Gate 2 Novelty Receipts
- **Gate 1 Checked UTC:** 2026-11-28T19:41:16Z (`novelty_grep.py --all`, `isitsolved_watch.py` -> 0 hits).
- **Gate 2 Checked UTC:** See [notes/novelty-gate2.md](notes/novelty-gate2.md) (PASS; 0 collisions across `hexagonmath`, `openai/math`, `anthropics/formal-math`, `1337isnot1337/solved-conjectures`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `arXiv`, `viXra`).
- **Literature reviewed:** ABKMR06 (FOCS 2002 / TR02-028 / SICOMP 2006), Ronneburger (2004 PhD thesis §3.5 & §5.5), McLellan–Milovanov (TR22-134), Milovanov (2025 `arXiv:2409.04448`), Milovanov (2026 `TR26-034`/`arXiv:2605.16261`), Myrisiotis (2026 `arXiv:2611.09020v1`).

## Candidate Resolution Summary (`2026-12-07`, `attack-145`)
- **Formal proof:** [PROOF.md](PROOF.md) | **Verifier:** [verify.py](verify.py) (`PASS`, 5/5 suites, pure stdlib, zero float/complex/`ast.Div`/neg `ast.Pow`, `-W error`) | **Notes:** [notes/attempt-2.md](notes/attempt-2.md).
- **Theorem 1 (Existential Affirmative Resolution in $O(\log n)$ Adaptive Rounds):** Under ABKMR06's exact machine model and Definitions 6, 12, and 15 (2-worktape universal TM with cell-count space), constructs a universal TM $U$ via a space-$O(K)$ truncated dyadic Kraft supermartingale beacon sequence $\omega$ and non-shifting `100`/`101` Modes 1–2 (running $V$ verbatim in Mode 0) such that unconditionally $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}_{O(\log n)\text{-}tt} = \mathrm{P}^{R_{KS_U}}$ ($\le \lceil \log_2 n \rceil$ rounds, $< 16n$ queries, max query length $< 24n + 2$ for the canonical $\mathrm{DSPACE}(n)$-complete language $Q$, hence $\log_2 n + O_L(1)$ rounds and $O_L(n)$ queries/length for every $L \in \mathrm{DSPACE}(n)$, plus deterministic $\mathrm{FP}^{R_{KS_U}}$ generation of $\omega_{1..n} \in R_{KS_U} \cap \{0,1\}^n$); extends rigorously to every fixed rational threshold $\alpha = p/q \in (0, 1)$.
- **Theorem 2 (Matching $o(\log n)$-Round Barrier for All Universal TMs):** For *every* universal TM $U$ (regardless of tape alphabet), $\mathrm{DSPACE}(n) \subseteq \mathrm{P}^{R_{KS_U}}_{o(\log n)\text{-}tt} \implies \mathrm{P} \not\subseteq \bigcap_{\epsilon > 0} \mathrm{DSPACE}(n^\epsilon)$ (and $\mathrm{DSPACE}(\log^2 n) \subseteq \mathrm{P}^{R_{KS_U}}_{o(\log \log n)\text{-}tt} \implies \mathrm{P} \neq \mathrm{L}$), proving asymptotic optimality of Theorem 1's $\Theta(\log n)$ adaptive rounds for unconditional proofs.
- **Theorem 3 (Exact Query-Hit Equivalence for All Universal TMs):** For *every* universal TM $U$ (cell-space or bit-space), $\mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}} \iff \mathrm{ZPP}^{R_{KS_U}} = \mathrm{P}^{R_{KS_U}} \iff \forall c \ge 1,\; \exists M \in \mathrm{P}^{R_{KS_U}}$ making a `YES`-answered query of length $\ge n^c$ on $0^n$ for all large $n \iff \exists f \in \mathrm{FP}^{R_{KS_U}}$ outputting $f(0^n) \in R_{KS_U} \cap \{0,1\}^n$.
- **Theorem 4 (Refutation of Symmetry of Information & Ronneburger's Block-Extension Property):** Resolves Ronneburger (2004, §5.5, p. 77) for a universal TM $U'$ (ABKMR06 Def. 6), establishing multiplicative Symmetry-of-Information failure ($KS_{U'}(xy) \le \epsilon n$ vs. $KS_{U'}(x), KS_{U'}(y \mid x) \ge \frac{9}{10} n$) and block-extension failure ($u \in R_{KS_{U'}}$ with $uy \notin R_{KS_{U'}}$ for all $1 \le |y| \le \lfloor 0.85 |u| \rfloor$).
- **Explicit Open Scope:** Whether $\mathrm{PSPACE} \subseteq \bigcap_U \mathrm{P}^{R_{KS_U}}$ holds for *every* universal TM simultaneously, and whether $\exists U_{\mathrm{bit}}$ works under strictly bit-weighted space ($s_{\mathrm{bits}} = s_{\mathrm{cells}} \cdot \lceil \log_2 |\Gamma| \rceil$), remain open; proving $\exists U,\; \mathrm{PSPACE} \not\subseteq \mathrm{P}^{R_{KS_U}}$ implies $\mathrm{P} \neq \mathrm{PSPACE}$.

