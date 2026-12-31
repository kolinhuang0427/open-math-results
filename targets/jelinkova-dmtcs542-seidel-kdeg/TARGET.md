# `jelinkova-dmtcs542-seidel-kdeg`

- **source:** Eva Jelínková, Ondřej Suchý, Petr Hliněný, Jan Kratochvíl, *"Parameterized Problems Related to Seidel's Switching"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) vol. 13:2, 2011, pp. 19–42, Section 7 ("Open Problems", p. 40) (`doi:10.46298/dmtcs.542`)
- **status:** reported
- **verdict:** resolved
- **owner:** scout-6
- **updated:** 2026-12-31T04:55:00Z
- **identifiers:** `doi:10.46298/dmtcs.542`, `Jelinkova`, `Suchy`, `Hlineny`, `Kratochvil`, `Seidel switching`, `k-degenerated`, `k-degenerate`

## Verbatim Statement (DMTCS 13:2, 2011, §7, p. 40)

> "**Switching to a $k$-degenerated graph** An $O(n^{k+3})$-time algorithm for this problem follows from the results of Ehrenfeucht et al. [EHHR00a]. If $k$ is a part of the input, no polynomial time algorithm is known. The problem is also not known to be NP-complete. Fixed-parameter tractability would be a good alternative."

*(Given a simple graph $G = (V, E)$ and an integer $k \ge 0$ as part of the input, decide whether there exists $S \subseteq V$ such that the Seidel-switched graph $G \triangleleft S$ — obtained by complementing all edges between $S$ and $V \setminus S$ — is $k$-degenerate, i.e., every nonempty induced subgraph contains a vertex of degree at most $k$.)*

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

**Promoted blind-Pro-audited `PASS` core (`Theorem 1` + `Corollary 1` + `Theorem 3`):**

1. **Classical complexity — COMPLETELY SETTLED (`Theorem 1` & `Corollary 1`):** `SWITCH-k-DEGENERATE` (with $k$ part of the input) is **$\mathsf{NP}$-complete**, even restricted to **split graphs** (hence chordal, perfect, and $2K_2$-free graphs), via a polynomial-time reduction from `3-SAT` using a $2r$-clique $X$ ($r = n + 3$, $k = r - 1$) and false-twin constraint blocks $W_T$ of size $2r - 1$ enforcing balanced clique partition $|S \cap X| = r$ and $|T \cap S \cap X| \neq |T|/2$ (Claim 1.1). Assuming ETH, no $2^{o(k)} \cdot N^{O(1)}$-time or $2^{o(\sqrt{N})}$-time algorithm exists on $N$-vertex split graphs.
2. **Sharp split-graph parameterized dichotomy (`Theorem 3`):** Parameterized by $k$, `SWITCH-k-DEGENERATE` on split graphs admits an exact False-Twin Reduction kernel (`Lemma 3.1`: $|W_T| \ge 2k + 2 \to 2k + 1$) with at most $(2k + 2) + (2k + 1) \cdot 2^{2k + 2}$ vertices, computable in $O((k + 1)n + m)$ time, and is decidable in linear $\mathsf{FPT}$ time $2^{O(k^2)} + O((k + 1)n + m)$.

**Honest scope note:** Classical complexity (`k` part of input) is completely resolved, as is the parameterized status on split graphs. **Parameterized complexity (`FPT` vs. `W[1]`-hardness) on general graphs remains open.** Companion drafts for `Theorem 2` (general-graph exponent halving) and `Theorem 4` (Component-Deletion & bounded-degree log-exponent speedup) remain archived in `notes/` and are excluded from `PROOF.md` (`Thm2`/`Thm4b` had 1-line fixable complexity-proof defects flagged in [AUDIT.md](AUDIT.md); `Thm4a` passed).

## Audit, Verification & Hold Status

- **Independent blind Pro audit:** **`PASS`** for `Theorem 1 + Corollary 1`, `Theorem 3` (and `Theorem 4a`) ([AUDIT.md](AUDIT.md)). Erroneous `arXiv:2612.10659v1` citation removed from `PROOF.md`; `Theorem 3` runtime written as `O((k+1)n + m)`.
- **Mechanical verifier:** [verify.py](verify.py) (stdlib-only, `AST_ZERO_FLOAT_OK`, `-B -W error -u`; verifies Theorems 1 & 3 plus auxiliary checks for drafts in `notes/`) plus independent probe `notes/audit1_probe.py` (`RC=0`, `AST_ZERO_FLOAT_OK`).
- **Publication hold:** Held in `watch/AUDITED_HOLD_OA_20261230.md` pending **Gate 3 novelty check + OpenAlex `filter=cites:` reset at `2026-12-31T04:40Z`** (`OA W1576667471 cbc=19 [2026:4]` = `1` unenumerated `2026` citer vs. `S2 17/17 next=None`; `CR 1`, `OCv2 0`).
