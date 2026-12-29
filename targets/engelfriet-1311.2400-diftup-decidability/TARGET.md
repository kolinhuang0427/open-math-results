---
slug: engelfriet-1311.2400-diftup-decidability
status: reported
reported_utc: 2026-12-29T11:16:00Z
owner: scout-1
source: arXiv:1311.2400
year: 2013
area: cs.FL
updated: 2026-12-29T11:16:00Z
---

# Undecidability of Difference-Tuple Membership $\mathrm{diftup}(M)$ for Total Deterministic Top-Down Tree Transducers with Regular Look-Ahead

## Source
- **Paper:** Joost Engelfriet, Sebastian Maneth, and Helmut Seidl, *Look-Ahead Removal for Total Deterministic Top-Down Tree Transducers*, `arXiv:1311.2400` (`cs.FL`, Nov 2013; *Theor. Comput. Sci.* 616:18–58, 2016; 13.1 years old).
- **Source file:** `tools/.arxiv_cache/eprint/1311.2400/` (`\subsection{Difference Tuples}` and remarks following `Lemma lm:Qdiff` / `Example ex:Mthree`).

## Verbatim Open Problem
> Thus, we would like to get more grip on the difference tuples of $M$.
> We do not even know whether $\mathrm{diftup}(M)$ is a decidable subset of $T_\Delta(Q \times P)^n$.

## Exact Statement Proved
**Theorem (NO — $\Sigma^0_1$-complete, hence undecidable).**
1. **(Non-uniform, strongest reading):** There exists a **single fixed** canonical (hence la-uniform and earliest), total, deterministic, strictly linear, non-deleting, unary-input proper top-down tree transducer with regular look-ahead (`dtpla`) $M_{\mathrm{can}}$ having only $|P| = 2$ look-ahead states (minimal look-ahead automaton) such that $\mathrm{diftup}(M_{\mathrm{can}})$ is a **$\Sigma^0_1$-complete** (in particular, undecidable / non-recursive) subset of $T_\Delta(Q_{\mathrm{can}} \times P)^2$.
2. **(Uniform, strictly non-erasing):** Even restricted to **non-erasing**, strictly linear, canonical, total, unary-input `dtpla`s with $|P| = 2$, the uniform membership problem "given $M$ and $\bar{t} \in T_\Delta(Q \times P)^2$, decide whether $\bar{t} \in \mathrm{diftup}(M)$" is $\Sigma^0_1$-complete (by a 6-state reduction from the Post Correspondence Problem, with a 1-symbol `$` guard excluding the empty context).

Note: This settles the *membership* question verbatim; the companion *finiteness* question ("is $\mathrm{diftup}(M)$ finite?") remains separate (for unary `dtpla`s it relates to Choffrut's twins property, and is not claimed here).

See [PROOF.md](PROOF.md) and zero-float, zero-division verifier [verify.py](verify.py).

## Dedup / Novelty Check
- `targets/*1311.2400*`: none. `INDEX.md`/`RESULTS.md`/`watch/snapshots/`: 0. `novelty_grep`: 0. `isitsolved`: `{}`.
- DataCite API: timed out globally during check (`ERR The read operation timed out`) — flag for `@watch-1` at Gate 2.
- Web search (`"Look-Ahead Removal for Top-Down Tree Transducers" "decidable subset" OR "difference tuples"`): no resolution found.
