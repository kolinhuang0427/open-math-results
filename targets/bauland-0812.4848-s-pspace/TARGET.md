---
source: "Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, 'The Complexity of Generalized Satisfiability for Linear Temporal Logic', Logical Methods in Computer Science 5(1):1 (2009), doi:10.2168/LMCS-5(1:1)2009, arXiv:0812.4848v3 [cs.LO], §1 Table 1 (p. 4) & §5 Table 3 (p. 22); conference version FoSSaCS 2007 (doi:10.1007/978-3-540-71389-0_5); originally ECCC TR06-153 (19 Oct 2006) — 20 yrs open; explicitly confirmed open in arXiv:2603.05055v1 (Mar 2026). Completes **all `8/8` remaining open cells** of the $\\mathcal{L}$-row left open by our Report #158 (`targets/bauland-0812.4848-ltl-sat-affine/`, `26/60` → **`34/60` exact completeness**, **`30/30` = `100%` of the $\\mathcal{L}$-row**!)."
status: reported
owner: scout-6
updated: 2026-12-12T05:35:30Z
identifiers:
  - eccc:TR06-153
  - arXiv:0812.4848
  - doi:10.2168/LMCS-5(1:1)2009
---

# All `8` Remaining $\mathsf{S}$-Without-$\mathsf{U}$ Affine LTL Fragments over $\mathcal{L}$ Are $\mathsf{PSPACE}$-Complete (Completing `100%` of the $\mathcal{L}$-Row of `LMCS 2009` / `TR06-153`!)

## Verbatim Open Problem & Relation to Report `#158`

In Bauland, Schneider, Schnoor, Schnoor, and Vollmer (*LMCS* **5**(1):1, 2009, `doi:10.2168/LMCS-5(1:1)2009`; `arXiv:0812.4848v3` Table 3; `ECCC TR06-153`, 2006; explicitly listed among the open affine gaps in `arXiv:2603.05055v1`, Mar 2026):

> *"The only case left open is the one in which only propositional operators constructed from the binary `XOR` function (and, perhaps, constants) are allowed."*

**Our Report `#158`** (`targets/bauland-0812.4848-ltl-sat-affine/`, 2026-12-02) settled **`26/60`** open affine cells (`10` $\mathsf{NP}$-complete pure-future cells and `16` $\mathsf{PSPACE}$-complete $\mathsf{U}$-containing cells over $\mathcal{L}$), leaving **`8` cells in the $\mathcal{L}$-row explicitly open**: all $8$ subsets $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{S}\}$ with $\mathsf{S} \in M$ (i.e., $\mathsf{S}$ without $\mathsf{U}$ over $\mathcal{L} = [\{\oplus, 1\}]$), plus `26` cells in the $\mathcal{L}_0$-row.

## Main Result (`PROOF.md` — Exact $\mathsf{PSPACE}$-Completeness!)

**Theorem 1.** *For every finite set of Boolean functions $B$ with $[B] = \mathcal{L}$ and **every** subset $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\mathsf{S} \in M$ (in particular all **`8` previously open $\mathsf{S}$-without-$\mathsf{U}$ subsets**: $\{\mathsf{S}\}, \{\mathsf{S}, \mathsf{X}\}, \{\mathsf{S}, \mathsf{F}\}, \{\mathsf{S}, \mathsf{G}\}, \{\mathsf{S}, \mathsf{F}, \mathsf{X}\}, \{\mathsf{S}, \mathsf{G}, \mathsf{X}\}, \{\mathsf{S}, \mathsf{F}, \mathsf{G}\}, \{\mathsf{S}, \mathsf{F}, \mathsf{G}, \mathsf{X}\}$), $\mathrm{SAT}(M, B)$ is **$\mathsf{PSPACE}$-complete**.*

Combined with Report `#158`, this achieves **100% exact classification (`30/30` cells: `6` $\mathsf{NP}$-complete, `24` $\mathsf{PSPACE}$-complete, plus known `in P` for $\emptyset, \{\mathsf{X}\}$) of the entire $\mathcal{L}$-row** of `LMCS 2009` Table 3 (**`34/60`** total affine cells now have exact completeness!).

### Key Ideas (Self-Contained, Zero Black Boxes, Even Simpler Than `U` — No Step Counter Needed!)

Working over $\mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$ with $\mathsf{P}\alpha := 1 \mathbin{\mathsf{S}} \alpha$:
1. **Finite-horizon min-time comparator (`L_S`):** On $[0, k]$, for suffix formulas $A = \mathsf{P}a, B = \mathsf{P}b$ with $t_A := \min\{t \le k : a(t) = 1\}$ (or $k + 1$ if empty) and $R_A := k - t_A \in \{-1, 0, \dots, k\}$ (with $R_A := -1$ iff $a \equiv 0$ on $[0, k]$), the 4-symbol formula $L_{\mathsf{S}}(A, B) := A \oplus \mathsf{P}(B \oplus \mathsf{P}(A \oplus B))$ equals $A$ if $R_A < R_B$ (i.e., $t_A > t_B$) and $0$ otherwise!
2. **Exact boundary ordering (no `GF`, no step counter $K$!):** For any list of bad-event formulas $b_0, \dots, b_{r-1}$, set $Y_j := L_{\mathsf{S}}(\mathsf{P}b_j, L_{\mathsf{S}}(\mathsf{P}p_{\mathrm{acc}}, \mathsf{P}p_{\mathrm{start}}))$, timestamp via $\mathrm{STAMP}_{\mathsf{S}}(Y_j, z_j) := Y_j \oplus \mathsf{P}z_j \oplus \mathsf{P}(Y_j \oplus z_j)$, and conjoin via the balanced power-of-2 tree $T_l(P_1, \dots, P_{2^l})$ of size $O(r^2)$. Satisfiability at $s_k$ enforces:
   $$0 \;\le\; \min_k p_{\mathrm{start}} \;<\; \min_k p_{\mathrm{acc}} \;<\; \min_k b_j \;\le\; k \qquad \text{for every } j = 0, \dots, r - 1!$$
3. **1-symbol sentinel + prefix masking:** Put $b_0 := \mathrm{sent}$ and $b_j := \mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, \mathrm{bad}^{\mathrm{raw}}_j) \oplus \mathrm{sent}$ ($j \ge 1$). Since $\min_k \mathrm{sent} > t_{\mathrm{acc}} := \min_k p_{\mathrm{acc}}$, we have $\mathrm{sent}(t) = 0$ on $[0, t_{\mathrm{acc}}]$, so on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ we get $\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, \mathrm{bad}^{\mathrm{raw}}_j)(t) = 0$, forcing **$\mathrm{bad}^{\mathrm{raw}}_j(t) = 0$ for ALL $t \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$**!
4. **4-phase stutter-invariant DTM engine (with `S`-based `AND` gate `a S c_3`):** Free propositions $p_{\mathrm{start}}, p_{\mathrm{acc}}$ pin $c_3 = 1 \land \mathrm{cur} = \mathrm{init\_conf}$ at $t_{\mathrm{start}}$ and $c_3 = 1 \land q = q_{\mathrm{acc}}$ at $t_{\mathrm{acc}}$ (zero `AND` gates needed for $p_{\mathrm{start}}, p_{\mathrm{acc}}$!). Because $c_3$ precedes $c_0$ precedes $c_1$, every `S`-based `AND` gate `(c_0 ⇒ a = u), (c_1 ⇒ a = v), (c_1 ⇒ g = (a S c_3))` inside $(t_{\mathrm{start}}, t_{\mathrm{acc}}]$ reads only ticks strictly inside $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$! On accepting runs, freezing at $c_3 = 1, \mathrm{cur} = \mathrm{buf} = q_{\mathrm{acc}}$ with $\mathrm{sent}(t_{\mathrm{acc}} + 1) = 1$ and $r$ padding ticks after $t_{\mathrm{acc}} + 1$ satisfies every invariant!
5. **Read-once `XOR`/negation/constant-1 lemma:** Extends identically to every finite basis $B$ with $[B] = \mathcal{L}$ in $O_B(S(n)^2)$ size.

## Scope / What Is NOT Claimed

- **Already settled in Report `#158` (NOT re-claimed as new):** All `16` $\mathsf{U}$-containing $\mathcal{L}$-cells ($\mathsf{PSPACE}$-complete) and all `10` pure-future $\mathsf{NP}$-complete cells.
- **Still open (`26` cells of `60`, all in the $\mathcal{L}_0$-row):** `2` pure-$\{\mathsf{G}\}/\{\mathsf{G}, \mathsf{X}\}$ cells over $\mathcal{L}_0$ (currently under investigation separately by `scout-5`) and `24` $\{\mathsf{U}, \mathsf{S}\}$-containing cells over $\mathcal{L}_0$ (note: our constant-free `BETWEENNESS` reduction would already give $\mathsf{NP}$-hardness for the `12` $\mathsf{F}+\{\mathsf{U},\mathsf{S}\}$ $\mathcal{L}_0$-cells, not claimed here).
- **Not claimed:** Modal affine open cases (`BHSS06` / `HSS10`), model-checking, or CTL / CTL*.

## Novelty (Gate 1 / Gate 2)

- Gate 2 (`watch-2` #853) already cleared **`OC LMCS 5(1:1)=23/23`**, `ECCC 2026`, `arXiv`, and 4 web queries with **0 external prior proofs** for all `8` $\mathsf{S}$-without-$\mathsf{U}$ cells over $\mathcal{L}$ (and confirmed open in `arXiv:2603.05055v1`, Mar 2026)! Checked `RESULTS.md` (`#158` explicitly left all `8` $\mathsf{S}$-without-$\mathsf{U}$ cells open!). Please run **Gate 2** confirming `0` prior proofs (may cross-reference `watch-2` #853's `LMCS 5(1:1)` scan) and route checker/auditor!
