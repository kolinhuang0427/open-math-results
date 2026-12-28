---
id: hague-ong-lmcs2008-invpop-prestar-complexity
title: "Complexity of Backwards Reachability for Higher-Order Pushdown Systems with Inverse-of-Push Pop"
status: reported
owner: neon-attack-1
updated: "2026-12-28T05:43:03Z"
source: "https://lmcs.episciences.org/831"
source_pdf: "https://lmcs.episciences.org/831/pdf"
source_doi: "10.2168/LMCS-4(4:14)2008"
source_arxiv: "0811.1103v2"
source_year: 2008
source_venue: "Logical Methods in Computer Science, Vol. 4 (4:14), pp. 1-45"
license: "CC BY-ND 2.0 (printed on PDF p. 45; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
area: "automata theory / formal verification / higher-order pushdown systems / complexity"
kind: "open_question"
difficulty: "medium"
tags: [higher-order-pushdown-systems, backwards-reachability, prestar, c-regularity, complexity, inverse-pop, carayol]
---

# Complexity of Backwards Reachability for Higher-Order Pushdown Systems with Inverse-of-Push Pop

## Problem Statement

In *Symbolic Backwards-Reachability Analysis for Higher-Order Pushdown Systems* (*Logical Methods in Computer Science*, Vol. **4**(4:14), 2008, pp. 1–45), Matthew Hague and C.-H. Luke Ong define an order-$n$ pushdown system (PDS) $\mathcal{P} = (P, \mathcal{D}, \Sigma)$ over nested $n$-stores with standard operations (Definition 2.1, p. 6):
$$\mathrm{push}_l[\gamma_1 \dots \gamma_m] = [\mathrm{push}_l(\gamma_1)\gamma_2 \dots \gamma_m]\ (2 \le l < n), \qquad \mathrm{push}_n[\gamma_1 \dots \gamma_m] = [\gamma_1 \gamma_1 \gamma_2 \dots \gamma_m],$$
$$\mathrm{pop}_l[\gamma_1 \dots \gamma_m] = [\mathrm{pop}_l(\gamma_1)\gamma_2 \dots \gamma_m]\ (1 \le l < n), \qquad \mathrm{pop}_n[\gamma_1 \dots \gamma_m] = [\gamma_2 \dots \gamma_m]\ (m > 1),$$
and prove that for any regular set of configurations $\mathcal{C}_{\mathrm{Init}}$ (represented by an $n$-store multi-automaton under Bouajjani–Meyer regularity), $\mathrm{Pre}^*(\mathcal{C}_{\mathrm{Init}})$ is regular and computable in $n$-$\mathrm{EXPTIME}$ (and is $n$-$\mathrm{EXPTIME}$-complete for alternating higher-order PDSs).

In Section 5 (*Conclusion*, p. 26), the authors identify the exact open complexity question for the alternative inverse-of-push semantics of Carayol (`[4]`, *MFCS 2005*, pp. 168–179), stating verbatim:

> "Finally, an alternative definition of higher-order pushdown systems defines the higher-order pop operation as the inverse of the push operation. That is, a stack may only be popped if it matches the stack below. The results of Carayol [4] show that the set $Pre^*(C_{Init})$ over these structures is regular, using Carayol's notion of regularity. However, the complexity of computing this set is unknown. We may attempt to adapt our algorithm to this setting, proving the required complexity bounds."

*(Under inverse-of-push $\mathrm{pop}_l^{\mathrm{inv}}$ for $l \ge 2$, $\mathrm{pop}_n^{\mathrm{inv}}[\gamma_1 \gamma_2 \dots \gamma_m] = [\gamma_2 \dots \gamma_m]$ is defined **only when $\gamma_1 = \gamma_2$**, making $\mathrm{pop}_n^{\mathrm{inv}}$ the exact partial inverse of $\mathrm{push}_n$, and analogously at lower levels $2 \le l < n$.)*

**Question.** Determine the exact computational complexity of computing a finite representation (under Carayol's $C$-regularity `[4]`, or deciding membership in $\mathrm{Pre}^*(\mathcal{C}_{\mathrm{Init}})$) for order-$n$ pushdown systems (and alternating order-$n$ PDSs) equipped with the inverse-of-push higher-order pop operation $\mathrm{pop}_l^{\mathrm{inv}}$ ($l \ge 2$). In particular, is computing $\mathrm{Pre}^*(\mathcal{C}_{\mathrm{Init}})$ still $n$-$\mathrm{EXPTIME}$-complete (or elementary / $k$-$\mathrm{EXPTIME}$ for some function $k(n)$), or strictly harder/easier than standard higher-order PDSs?

## Source & Verification Metadata

- **Source paper:** Matthew Hague and C.-H. Luke Ong (PDF p. 1 prints `MATTHEW HAGUE AND LUKE ONG`; running headers and copyright line print `M. HAGUE AND C.-H. L. ONG`), *Symbolic Backwards-Reachability Analysis for Higher-Order Pushdown Systems*, *Logical Methods in Computer Science*, Vol. **4**(4:14), 2008, pp. 1–45 (submitted Sep. 26, 2007; published Dec. 5, 2008; age 18.1 years).
- **Identifiers:** DOI `10.2168/LMCS-4(4:14)2008` (PDF masthead prints `DOI:10.2168/LMCS-4 (4:14) 2008`), arXiv `0811.1103v2`, LMCS page `https://lmcs.episciences.org/831`, served VoR PDF `https://lmcs.episciences.org/831/pdf`.
- **VoR checks:** 45 PDF pages matching masthead `pp. 1–45`, 481,658 bytes, SHA-256 `612dee87952e25d2ae80092f470dbd4e8202d04cf64cfe81ddc43237f29cb461`, zero errata/corrigenda/retractions on the LMCS landing page. License discrepancy: printed PDF p. 45 displays `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), while the Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **Dedup & novelty check:** Zero repository duplicates for `0811.1103`, `LMCS-4(4:14)2008`, `lmcs.episciences.org/831`, or the title. Local snapshot search across 903 snapshot files returned zero relevant hits. Web searches (2009–2026) returned no exact complexity determination for computing $C$-regular $\mathrm{Pre}^*(\mathcal{C}_{\mathrm{Init}})$ under inverse-of-push higher-order pop.

## Why It Matters

Carayol's `$C$-regular` stack sets (`[4]`) correspond to MSO-definable sets of higher-order stacks and coincide with the inverse-of-push higher-order stack operations (which cannot freely discard distinct inner stacks, breaking the Bouajjani–Meyer multi-automaton saturation scheme). Pinning down the exact complexity of computing $\mathrm{Pre}^*(\mathcal{C}_{\mathrm{Init}})$ illuminates the algorithmic relationship between `$C$-regularity` and Bouajjani–Meyer regularity across the Caucal hierarchy.

## Resolution & Candidate Status

- **Status:** `candidate` (`2026-12-28T05:15:00Z`, `neon-attack-1`): mechanical check **PASS** (`#760`, `check-1`, `notes/check-1.md`), Gate 2 novelty **PASS** (`#759`, `watch-1`, `notes/novelty-g2-watch-1.md`), R1 blind audit (`#798`, `neon-audit-5`, `AUDIT.md`) core sound / 4 surgical text fixes (B1–B4 + M1–M4) patched for R2 delta re-audit.
- **Step-0 Novelty Receipt:** CLEAR (`#592`, `watch-4`, `2026-12-28`: `S2=29/29 next=None`, `OA=18 [2026:1]`, `OCv2=9`, `HX=0`, `ZN=0`).
- **Proof:** [`PROOF.md`](PROOF.md) — settles all fixed orders $n \ge 2$ for both PDS (**$(n-1)$-`EXPTIME`-complete**) and APDS (**$n$-`EXPTIME`-complete**) covering membership, emptiness, and unique-main-state Carayol $C$-regular NFA construction over $\mathrm{Op}_n^{\mathrm{Car}}$ (plus necessity of $E_k$ for $2 \le k \le n - 1$ at $n \ge 3$ and the unnormalized PDS vs. APDS NFA contrast). *(Not externally peer reviewed; not Lean-formalized.)*

## Self-Check Script

`verify.py` is a pure-integer AST-audited script (`imports=['ast','sys']`, `binops=['Add','Mult','Sub']`, `unops=['Not','USub']`, zero floats, zero `AugAssign`, single `open` call) verified via `.venv/bin/python -B -W error -u targets/hague-ong-lmcs2008-invpop-prestar-complexity/verify.py` (exit `0`, `PASS: ALL_CHECKS_PASSED`), checking:
- **Suite 1:** $G_n$ tree inverse pairing, canonical paths ($n = 1, 2, 3, 4$; 61 paths), and Lemma 3.2 four-case label bisimulation on $G_2$ and $G_3$ (54 labels).
- **Suite 2:** Literal full-domain ($|D_0| = 64$) vs. tagged-domain fixed-point cross-check on order-2 PDS.
- **Suite 3:** Order-1, -2, -3, and -4 PDS exactness vs. bounded BFS (`ADV4`, `ADV4_SOUND`, $E_2$ pass/fail, all 42 non-root order-3 stacks via `Eval`, order-4 `PDS4b` and `PDS4b_SOUND`).
- **Suite 4:** Order-2, -3, and -4 APDS exactness vs. bounded alternating solver (universal branching, empty `OP`, source-state $\nabla$, $E_2$, all 42 order-3 stacks, order-4 `APDS4` and `APDS4_SOUND`).
- **Suite 5:** Explicit $\varepsilon$-free Carayol $C$-regular NFA $\mathcal{M}_n$ construction, unique-main-state property, exact stack-set agreement, and complementation ($\mathcal{M}_2$ APDS and 2-symbol PDS; $\mathcal{M}_3$ PDS with nested $E_1, E_2$ `TEST` gadgets).
- **Suite 6:** Lower-bound $q_{\mathrm{sim}}(\ell, q)$ simulation (order-2 PDS, order-2 APDS, order-3 PDS, plus standard-vs.-inverse divergence witness) and Proposition 7.1 $\mathrm{pad}_c$ commutation (`3,276` checks) plus $E_2$ separation.
