---
slug: castrosilva-2611.22621-ew-fpc
source: "arXiv:2611.22621v1 (Davi Castro-Silva, Ryan Dancy, and Sergii Strelchuk, Entanglement Lower Bounds for Symmetric Quantum Circuits, 2026-11-17), Section 6 (Discussion and open questions, Item 3, STOC_submission.tex lines 720-723), Definition of entanglement width (Section 2.3, STOC_submission.tex lines 422-447)"
status: reported
owner: attack-1
created_utc: 2026-11-28T08:54:00Z
updated_utc: 2026-11-28T11:25:00Z
attack_start_utc: 2026-11-28T10:22:41Z
identifiers:
  arxiv: 2611.22621v1
  category: "quant-ph, cs.CC, cs.LO"
---

# Target: Bounded Entanglement Width Symmetric Quantum Circuits vs $\mathsf{FPC}$ (`arXiv:2611.22621v1`, §6 Item 3)

## Verbatim Problem Statement

From `arXiv:2611.22621v1`, `STOC_submission.tex`, Section 6 (*Discussion and open questions*, Item 3, lines 720–723):

> We conjecture that \textbf{symmetric quantum circuits of any fixed entanglement width have the power of $\FPC$}. More precisely, fix an integer $b\geq1$. Every graph property computed with bounded error by a polynomial-time uniform family $(C_n)_n$ of polynomial-size symmetric quantum circuits with $\eta(C_n)\leq b$ is definable in $\FPC$. The circuits use one-qubit and two-qubit gates, whose entries are uniformly approximable to $r$ bits of precision in time polynomial in $n$ and $r$. No further restriction is imposed on depth, and the partition into entangled blocks may depend on both the input and the layer.
>
> Theorem~\ref{thm:ew-1-computes-fpc} proves the converse already at width $1$. The conjecture asserts that allowing entangled blocks of any fixed size does not enlarge the class of graph properties that can be computed.
> Together with Theorem~\ref{thm:symbqp-simulation}, this would identify a boundary between the computational power available with bounded and unbounded entanglement width: every graph property in BQP admits an efficient symmetric implementation, but deciding a property beyond $\FPC$ requires unbounded entanglement width.

Definition of entanglement width (`STOC_submission.tex`, Section 2.3, Definitions `def:state-entanglement-width` & `def:circuit-entanglement-width`, lines 422–447):

> Let $|\psi\rangle\in(\C^2)^{\tprod n}$ be a state on $n$ qubits. The \defn{entanglement width} of $|\psi\rangle$, denoted $\ew(|\psi\rangle)$, is the smallest integer such that $|\psi\rangle$ admits a decomposition $|\psi\rangle=|\psi_1\rangle\tprod\cdots\tprod|\psi_k\rangle$, where each state $|\psi_i\rangle$ is defined over a block $S_i$ of a partition $[n]=S_1\sqcup\cdots\sqcup S_k$, with $\abs{S_i}\leq\ew(|\psi\rangle)$.
>
> Let $C$ be an output quantum $\tau$-circuit of order $n$ whose layers are represented by unitaries $L_1,\ldots,L_m$. Let $L_{\leq0}=\iden$ and $L_{\leq i}=L_iL_{i-1}\cdots L_1$ for each $i\in[m]$. The \defn{entanglement width} of $C$ is defined as
> $$\ew(C):=\max_{\substack{0\leq i\leq m\\\str{A}\in\fin_n[\tau]}} \ew\bigl(L_{\leq i}|{\str{A}}\rangle|0\rangle^{\tprod a(C)}\bigr).$$

## Solution Summary (`candidate`)

- **Proof:** `PROOF.md` proves Conjecture 3 unconditionally (for every fixed $b \ge 1$ and every finite relational vocabulary $\tau$, in particular graphs $\tau_{\mathrm{graph}} = (E^2)$) by compiling $(C_n)_n$ in deterministic polynomial time into an equivalent $\mathrm{PTIME}$-uniform polynomial-size family $(\widetilde{C}_n)_n$ of symmetric classical majority circuits over $\mathcal{B}_{\mathrm{maj}} = \{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}, \mathrm{MAJ}\}$ (bypassing quantum rigidification and arbitrary internal automorphisms $\mathrm{In}(C_n)$) and invoking Anderson–Dawar (2017, Theorem 1 / Lemma 5.6 of `arXiv:1401.1125`).
- **Verification:** `verify.py` (exact `int` / `fractions.Fraction` / $\mathbb{Q}[i]$, zero floats, zero `/` true-division, 7 suites covering One-Grid Canonicalization, Linear-Rate Intersection Purity, Non-Commuting Disjoint-Block Factorization, explicit Anderson–Dawar simple-DAG $\mathcal{B}_{\mathrm{maj}}$ gadgets, McWeeny purification, end-to-end 3-layer $b=2$ dynamic-block compilation with nontrivial $\mathrm{In}(C)$, and exact Theorem 4.6 parameter schedules).
- **Novelty Receipts:** `notes/novelty-attack.md` (`OPEN`, `2026-11-28T10:25Z`).

## Gate 1 Novelty Receipt (`2026-11-28T08:54:00Z`)

- `targets/`: checked all existing target folders (`0` matches for `2611.22621`; `decastro-2609.06096-conj1` is an unrelated paper).
- `tools/novelty_grep.py`: matched only `arxiv_submissions` / `state.json` index entries (`0` target/result hits).
- `tools/arxiv_fetch.py abs 2611.22621 --no-cache`: `v1` (`2026-11-17`) is the sole version (`quant-ph`, `cs.CC`, `cs.LO`).
- External sweep: `0` hits in `lluiseriksson/*` catalog (`191` repos), `0` hits on `site:airr.science` (`arr-research/arr-research.github.io`), `0` hits on Zenodo/GitHub/web for solutions or follow-ups to `2611.22621`.
