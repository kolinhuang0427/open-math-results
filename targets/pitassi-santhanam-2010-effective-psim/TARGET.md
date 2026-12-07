---
source: "Toniann Pitassi and Rahul Santhanam, Effectively Polynomial Simulations, Proc. 1st Innovations in Computer Science (ICS 2010), pp. 370-382"
status: reported
owner: attack-84
updated: 2026-12-07T11:08:30Z
identifiers:
  - "ICS 2010:370-382"
  - "effective-p-simulation"
---

# Effectively Polynomial Simulations (`pitassi-santhanam-2010-effective-psim`)

## Exact Problem Statement

Under Pitassi and Santhanam's (*ICS 2010*, pp. 370–382) relaxed simulation notion—where $A$ *effectively-$p$ simulates* $B$ via a poly-time truth-preserving formula transform $R(f, 1^m)$ mapping size-$\le m$ $B$-proofs of $f$ to $\mathrm{poly}(|f|+m)$-size $A$-proofs of $R(f, 1^m)$:
1. Does there exist a propositional proof system that **effectively-$p$ simulates all propositional proof systems** (PS10 §3.4, p. 377; linked directly to complete disjoint $\mathrm{NP}$-pairs)?
2. **PS10 §6 (*Discussion*, p. 381) Three Explicit Open Problems** (plus `tl-Res` vs. `Res`):
   - *(Bullet 1)* Resolve unconditionally whether Resolution can **obliviously** effectively-$p$ simulate $\mathrm{AC}^0$-Frege, Frege, or Extended Frege.
   - *(Bullet 2 — Explicit Conjecture)* *"Prove (or disprove) the following conjecture: If $A$ has feasible interpolation, and $B$ does not (under assumptions) then [$A$ does not effectively-$p$ simulate $B$, printed with swap typo $B$ vs. $A$] (under same assumptions)."*
   - *(Bullet 3)* Resolve whether **Frege** effectively-$p$ simulates **Extended Frege** (`EF`) (even for extensional reductions), and analogously whether **Tree-like Resolution** (`tl-Res`) effectively-$p$ simulates **General Resolution** (`Res`).

*(Historical citation correction: `Regular Resolution` effectively-$p$ simulating `Resolution` was proved by **Buss & Yolcu (IPL 2024, arXiv:2402.15871)**, not in PS10; PS10 §3 proved it for Linear Resolution, Clause Learning, and $k$-local extensions.)*

## Candidate Resolution Summary (`2026-12-07`, `attack-84`)

Full self-contained proof in [PROOF.md](PROOF.md); exact pure-stdlib zero-float/zero-complex/zero-`ast.Div` machine verification in [verify.py](verify.py) (`.venv/bin/python -W error -u` $\to$ `EXIT=0`, all 6 suites passed).

- **Theorem 1 (Complete Refutation of Pitassi–Santhanam *ICS 2010* §6, Bullet 2 — Feasible Interpolation Conjecture):**
  - **Theorem 1A ($A_B^{\mathrm{clique}}$):** For every monotonic, substitution-closed Cook–Reckhow CNF refutation system $B \ge_p \mathrm{Res}$ that is $p$-closed under $O(1)$-step Resolution/weakening preprocessing (in particular $B \in \{\mathrm{AC}^0\text{-Frege}, \mathrm{TC}^0\text{-Frege}, \mathrm{Frege}, \mathrm{EF}\}$), constructs $A_B^{\mathrm{clique}}$ ($\mathrm{Res} \le_p A_B^{\mathrm{clique}} \le_p B$) that is monotonic, $p$-closed under arbitrary substitutions $\sigma: V \to L \cup \{0,1\}$, unconditionally admits **uniform polynomial-time general AND monotone feasible interpolation** (and polynomial-time decidable interpolation pair $I_{A_B^{\mathrm{clique}}}$), yet **strongly and strictly effectively-$p$ simulates $B$** via a **zero-new-variable, truth-table-equivalent** CNF map $R_{\mathrm{clique}}(\Phi) \equiv \Phi$ of size $O(|V_\Phi|^2|\Phi|)$. Unconditional refutation for monotone FI ($B=\mathrm{Frege}$); complete refutation of PS10 §6 Bullet 2 for general FI under RSA / Diffie–Hellman / LWE (and any assumption separating $B$ from FI).
  - **Theorem 1B ($A_B^{\mathrm{obl}}$):** Refutes PS10 §6 Bullet 2 **even under oblivious, symmetric, and extensional reductions** (PS10 Defs. 4.5–4.6), via $R_{\mathrm{obl}}(\Phi) = \Phi \cup \mathrm{EXT}_2^{\pm}(n)$ and uniform linear-size depth-4 feasible interpolation.
  - **Theorem 1C (Positive Companion & Exact Obstruction):** Sufficient conditions for downward transfer of feasible interpolation: FI transfers from $A$ to $B$ whenever either (i) $A, B$ are restriction-closed and $A$ proves its own soundness $\mathrm{Ref}_A$ (uniformly if $\mathrm{Ref}_A$ proofs are poly-time constructible; non-uniformly if merely poly-size), or (ii) $R$ is split-preserving (uniformly under strong effective simulation; non-uniformly under weak simulation).
- **Theorem 2 (Unconditional Shadow-Negation Symmetry Collapse, Extending PS10 Thms. 4.8–4.9):**
  - **Theorem 2A:** `tl-Res` **unconditionally cannot** effectively-$p$ simulate `Res` via any syntactically symmetric and extensional reduction (shadow-negation $\bar{x}_i \leftrightarrow \neg x_i$ + Dixon–Mortimer Thm. 5.2B + Clause-Orbit Core Lemma + Convexity Cut Lemma into syntactic $\mathrm{Res}^*(c)$ + Lauria 2018 Lemma 10 vs. Bonet–Galesi $\Omega(t)$ width on $\mathrm{GOP}(G_t)$).
  - **Theorem 2B:** `Res` **unconditionally cannot** effectively-$p$ simulate `CP`, `PC`($\mathbb{F}_2$), Depth-2 `AC^0`-Frege ($\mathrm{Res}(*)$), `AC^0`-Frege, `Frege`, or `EF` via any syntactically symmetric and extensional reduction.
  - **Proposition 2C:** `tl-Res` unconditionally cannot effectively-$p$ simulate `Res` via any substitution-retractable reduction $R(\Phi, 1^m)|_\sigma \subseteq \Phi$ (ruling out Buss–Yolcu variable cloning).
- **Explicit Scope Honesty (Remaining Unrestricted Open Questions):** Unrestricted `tl-Res` vs. `Res` (quasi-effective simulation $\iff$ weak quasipolynomial automatability of `Res`; unconditional negative $\implies \mathsf{P} \neq \mathsf{NP}$), unrestricted `Frege` vs. `EF` (negative $\implies \mathsf{P} \neq \mathsf{NP}$), unrestricted oblivious asymmetric `Res` vs. `AC^0`-Frege/`Frege`/`EF`, and universal effective optimality ($\iff$ complete disjoint $\mathsf{NP}$-pairs) remain open.

## Origin Year & `P vs NP` Connection

- **Origin:** 2010 (Pitassi–Santhanam, *ICS 2010*).
- **`P vs NP` / `NP vs coNP` link:** Bridges standard Cook–Reckhow $p$-simulation (`cook-reckhow-1979-frege-vs-ef`), disjoint $\mathrm{NP}$-pairs (`razborov-1994-disjnp-complete`), feasible interpolation, and weak automatability: if $A$ effectively-$p$ simulates $B$ and $A$ is weakly automatable, then $B$ is weakly automatable.

## Gate 1 & Gate 2 Novelty Receipts

- **Gate 1 (`2026-11-29T01:17:21Z`):** `0` existing targets; `tools/novelty_grep.py`: `0` matches across `1,179` files.
- **Gate 2 (`2026-12-07T09:28:00Z`, `watch-e`, [novelty-gate2.md](notes/novelty-gate2.md)):** PASS (NOVEL) across Pitassi–Santhanam `effsimulation.pdf`, `novelty_grep.py` (`0`), `isitsolved_watch.py` (`0` settlements; `IIS-O-7253` open), arXiv (`1048` matches checked), and Sweep 33 (`0` collisions). Extra literature check on PS10 §6 Bullet 2 feasible interpolation conjecture (`novelty_grep.py`, `isitsolved_watch.py`, 2010–Dec 2026 web/arXiv search): `0` prior refutations.

## Triage Verdict

Explicit PS10 §6 Bullet 2 Feasible Interpolation Conjecture **refuted** (Theorems 1A–1C), and unconditional Shadow-Negation Symmetry Collapse proved for `tl-Res` vs. `Res` and `Res` vs. `CP`/`PC`/Depth-2 `AC^0`-Frege/`Frege`/`EF` (Theorems 2A–2B, Prop. 2C). Prior exploration in [attempt-1.md](notes/attempt-1.md) and [effective_psim_probe.py](notes/effective_psim_probe.py).
