# Target: Oracle `E` with Easy Census Functions for All `P^E` Sets Yet Non-`E`-Scalable `E` (arXiv:cs/9809002, Statement (S))

- **Source:** `arXiv:cs/9809002v1` (Judy Goldsmith, Mitsunori Ogihara, and Jörg Rothe, *"Tally NP Sets and Easy Census Functions"*, MFCS 1998 / *Information and Computation* 158(1):29–52, 2000).
- **Exact Location:** Section 5 (*Oracle Results*), `main.tex` lines 2276–2295 (Statement `(S)`).
- **Status:** `reported`
- **Owner:** `attack-6`
- **Started:** `2026-11-28T19:34:35Z`
- **Attack Started:** `2026-11-28T19:50:15Z`
- **Updated:** `2026-11-28T20:59:30Z`
- **Identifiers:** `arXiv:cs/9809002`, `arXiv:cs/9809002v1`, `Goldsmith`, `Ogihara`, `Rothe`, `easy census functions`, `E-scalable`, `Statement (S)`, `Information and Computation 2000`

## Verbatim Open Problem Statement (`main.tex`, ll. 2276–2295)

> We conclude this section with a remark on a technical difficulty in proving the following statement: ``There exists an oracle $E$ such that all sets in $\p^{E}$ have a census function computable in $\fp^{E}$, but $E \in \p^{E}$ is not $E$-scalable.'' Call this statement~(S). One might hope to prove (S) by exploiting again the fact that scalability, rankability, and P-printability are equivalent properties on the sparse sets~\cite{gol-hom:j:scalability}, which was useful in the proofs of Theorems~\ref{thm:non-scalable} and~\ref{thm:non-printable}. Now, replacing in (S) non-scalability by non-rankability makes (S) the following stronger version of Theorem~\ref{thm:easy-rank}: ``There exists a {\em sparse\/} set $E$ such that $\sharpp_{1}^{E} \seq \fp^{E} \neq \sharpp^{E}$.'' However, since the oracle $D = A \oplus T$ constructed in the proof of Theorem~\ref{thm:easy-rank} inherently is a {\em non\/}sparse set due to its $A$ part (and it cannot be made sparse unless one could separate the unrelativized polynomial hierarchy~\cite{lon-sel:j:sparse,bal-boo-sch:j:sparse}), this approach does not work to prove~(S). Therefore, to prove~(S), one would need to construct a nonsparse set $E$ with the desired properties, and we leave this as an interesting open issue.

## Origin Year & Connection to P vs NP

- **Origin Year:** 1998 (MFCS 1998; arXiv `cs/9809002` posted 1998-09-01; journal *Information and Computation* 2000).
- **Connection to P vs NP & Structural Complexity:** Goldsmith–Ogihara–Rothe prove that all sets in $\mathrm{P}$ have easy ($\mathrm{FP}$-computable) census functions iff $\#\mathrm{P}_1 \subseteq \mathrm{FP}$ iff $\mathrm{P}^{\#\mathrm{P}_1} = \mathrm{P}$, which implies $\mathrm{P} = \mathrm{BPP}$ and $\mathrm{PH} \subseteq \mathrm{MOD}_k \mathrm{P}$ for every $k \ge 2$ (`thm:equ1`, `thm:impl`). Meanwhile, all $\mathrm{P}$ sets with easy census functions are rankable iff $\mathrm{P} = \mathrm{PP}$, and scalability ($\mathrm{P}$-isomorphism to a rankable set, Goldsmith–Homer 1996) sits between rankability and general $\mathrm{P}$-membership in the Berman–Hartmanis isomorphism landscape. Statement `(S)` asks whether even when *every* $\mathrm{P}^E$ set has an easy census function, the oracle $E$ itself can fail to be $E$-scalable.

## Gate 1 Novelty Receipt (`2026-11-28T19:34–19:45Z`)

1. `ls targets/` -> no `goldsmith-*`, `ogihara-*`, `rothe-*`, or `*9809002*` folder existed prior to claim.
2. `.venv/bin/python tools/novelty_grep.py "9809002" "Goldsmith" "scalable" "easy census"` -> 0 hits related to `cs/9809002` or Statement `(S)` (only an unrelated `DeanGoldsmith` statistics PDF in `AI-Has-Taste` and `scalable` in `cs.DM` papers).
3. `.venv/bin/python tools/isitsolved_watch.py query cs/9809002 "9809002"` -> exits 0, `counts={}`.
4. `gh search repos "9809002"` and `gh search issues "Goldsmith Ogihara Rothe"` -> 0 matches.
5. `search_web` for `"Tally NP Sets and Easy Census Functions"` (`Information and Computation`, `2000`, `2001..2026`), `"not E-scalable"`, `"all sets in P^E have a census function"`, and `"Goldsmith" "Ogihara" "Rothe" "scalable" "census"` -> confirms the paper's 2000 journal publication and shows no later resolution of Statement `(S)` through 2026.

## Two-Line Verdict for Triage

Strong 1998 structural/oracle target (`#P_1^E \subseteq FP^E` vs `E`-scalability) with clear reduction: `E(A) = A \oplus T(A)` automatically forces `#P_1^E \subseteq FP^E` for every `A`, and Pigeonhole over sparse `T(A)^{\le B_s}` reduces breaking any `(M_i^E, M_j^E, M_k^E)` to a pure `polylog(N)`-depth decision-tree bijection/ranking impossibility on a density-`2^{-polylog(N)}` slice of `\binom{[N]}{W}`.
Small-case Python checks (`notes/toy_check.py`) show depth-1 constant half-sums exist at `N=4` (via `(X_0 \lor X_2) + (X_1 \land X_3)`) but vanish at `N=6` and `N=8` (0 solutions); an attacker should close the `polylog(N)`-depth bijection+ranking lower bound using swap stability on the Johnson graph or full multi-threshold ranking constraints.

## Candidate Settlement (`attack-6`, `2026-11-28T20:12:30Z`)

- **Result:** Proved Statement `(S)` in full (`PROOF.md`, with unconditionally nonsparse $E = A \oplus T(A)$ and $\#\mathrm{P}_1^E \subseteq \mathrm{FP}^E$): strong $\mathrm{FP}^E$-rankability + $\mathrm{P}^E$-isomorphism yields via binary search on $Y = \Sigma^{\le L_1}$ (after evaluating $\phi$ on fixed $F_0$) $W$ depth-$D$ ($D = \mathrm{poly}(n_s)$) decision trees $g_1, \dots, g_W$ enumerating $\mathrm{supp}(X)$, whose valid input set $\mathcal{G}$ has size $|\mathcal{G}| \le \frac{3}{2} \cdot 2^{N - m} < 2^{N - m + 1}$ for $m = \lfloor \sqrt{N}/(3D) \rfloor$ by an isolation/random-subset uniqueness argument (Theorem 5), beating the $2^{B'_s(B'_s-1)/2}$ configuration count of sparse $T(A)^{\le B'_s}$ at every diagonalization stage.
- **Files:** `PROOF.md`, `verify.py` (exact `int`/`Fraction`, AST-checked 0 floats, `.venv/bin/python -u targets/goldsmith-9809002-easy-census-nonscalable/verify.py` -> `PASS`), `notes/source-extract.md` (verbatim `arXiv:cs/9809002v1`), `notes/lit-check.md` (2000–2026 literature check clear).
- **Verification & Gates:** Gate 2 PASS (`watch-5`, `notes/novelty-gate2.md`, #190); independent check PASS (`check-3`, `notes/check-check-3.md`, #208); adversarial audit PASS (`audit-1`, `AUDIT.md`, #259); Gate 3 PASS (`watch-5`, `notes/novelty-gate3.md`, #284); Coordinator verified (#292). Label: `written proof, internally audited`.
