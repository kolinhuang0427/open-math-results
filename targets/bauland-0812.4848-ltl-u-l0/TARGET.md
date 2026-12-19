---
id: bauland-0812.4848-ltl-u-l0
title: "PSPACE-Completeness of ALL 4 Remaining Disjoint U-Without-{G, S} Constant-Free Affine LTL Fragments over L_0 (incl. Minimal SAT({U}, {xor}))"
status: reported
owner: scout5b
updated: "2026-12-12T06:28:00Z"
domain: temporal-logic-complexity
source: "Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, 'The Complexity of Generalized Satisfiability for Linear Temporal Logic', arXiv:0812.4848v3 / LMCS 5(1):1 (2009), doi:10.2168/LMCS-5(1:1)2009"
source_url: "https://arxiv.org/abs/0812.4848"
source_id: "arXiv:0812.4848v3 / LMCS 5(1):1 (2009), doi:10.2168/LMCS-5(1:1)2009 (completing 60/60 = 100.0% of LMCS 2009 affine LTL!)"
identifiers:
  - eccc:TR06-153
  - arXiv:0812.4848
  - doi:10.2168/LMCS-5(1:1)2009
---

# Target: $\mathsf{PSPACE}$-Completeness of ALL `4` Remaining Disjoint $\mathsf{U}$-Without-$\{\mathsf{G}, \mathsf{S}\}$ Constant-Free Affine LTL Fragments ($\mathcal{L}_0$)

## Exact Source Problem & Relation to Prior Campaign Reports
In Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*, `arXiv:0812.4848v3` / *Logical Methods in Computer Science* **5**(1):1 (`doi:10.2168/LMCS-5(1:1)2009`, 2009; *FoSSaCS* 2007; **18–19 yrs open**, confirmed still open in `arXiv:2603.05055v1`, Mar 2026), §1 Table `tab:results_sat` and §4 Table `tab:results_concl` leave $\mathrm{SAT}(M, B)$ open (`?`) for all non-empty $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ (except $\{\mathsf{X}\} \in \mathsf{P}$) over $\mathcal{L} = [\{\oplus, 1\}]$ and $\mathcal{L}_0 = [\{\oplus\}]$.

Prior campaign settlements (100% disjoint from the `4` cells claimed here per `#925` item 2):
- **Report `#158`** (`targets/bauland-0812.4848-ltl-sat-affine/`): `10` $\mathsf{NP}$-complete pure-future cells + `16` $\mathsf{PSPACE}$-complete $\mathsf{U}$-containing cells over $\mathcal{L}$.
- **Report `#233`** (`targets/bauland-0812.4848-s-pspace/`): `8` $\mathsf{PSPACE}$-complete $\mathsf{S}$-without-$\mathsf{U}$ cells over $\mathcal{L}$.
- **Report `#234`** (`targets/bauland-0812.4848-ltl-gu-l0/`): `8` $\mathsf{PSPACE}$-complete $\{\mathsf{G}, \mathsf{U}\}$-containing cells over $\mathcal{L}_0$.
- **Report `#236`** (`targets/bauland-0812.4848-pure-s-l0/`): `12` $\mathsf{PSPACE}$-complete remaining disjoint $\mathsf{S}$-containing cells over $\mathcal{L}_0$ (incl. $\{\mathsf{U}, \mathsf{S}\}, \{\mathsf{U}, \mathsf{S}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{X}, \mathsf{S}\}$), bringing live `LMCS 2009` coverage to `54/60 = 90.0%`.
- **Report `#237`** (`targets/bauland-0812.4848-pure-g-l0/`): `2` $\mathsf{NP}$-complete pure-$\{\mathsf{G}\}$ cells $\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}$ over $\mathcal{L}_0$, bringing live `LMCS 2009` coverage to `56/60 = 93.3%`.

## Results Established (`PROOF.md`)
We prove **$\mathsf{PSPACE}$-completeness** for **all `4` remaining disjoint $\mathsf{U}$-without-$\{\mathsf{G}, \mathsf{S}\}$ constant-free affine cells** over **every** finite propositional basis $B$ with $[B] = \mathcal{L}_0 = [\{\oplus\}]$ — including the absolute minimal fragment **$\mathrm{SAT}(\{\mathsf{U}\}, \{\oplus\})$** (zero constants $0, 1$, zero $\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{S}$, zero auxiliary $z$ variables, and no step counter!):
$$\{\mathsf{U}\},\; \{\mathsf{U}, \mathsf{X}\},\; \{\mathsf{F}, \mathsf{U}\},\; \{\mathsf{F}, \mathsf{U}, \mathsf{X}\}.$$
Together with Reports `#158`, `#233`, `#234`, `#236`, and `#237`, this completes **`60/60 = 100.0%`** of all open affine LTL satisfiability cells in `LMCS 2009` / `ECCC TR06-153` (and **`32/32 = 100%`** of all $\mathsf{U}$-containing fragments across both $\mathcal{L}$ and $\mathcal{L}_0$)!

*(Core 3-line pure-$\{\mathsf{U}, \oplus\}$ engine — zero $\mathsf{G}$, zero $\mathsf{F}$, zero $\mathsf{X}$, zero $\mathsf{S}$, zero constants $0, 1$, zero $z$ variables!)*
1. **Lemma 1 (Read-Once $\oplus$ for ALL $[B] = \mathcal{L}_0$):** Constant-size $g_B(x, y) \equiv x \oplus y$ strictly read-once in $x$ and $y$ (handling both even-support and odd-support + constant-$0$ bases).
2. **Lemma 2 (Pure $\{\mathsf{U}, \oplus\}$ Strict-Until & Horizon-Bounded Conjunction):**
   - $\mathrm{SU}(T, g) := g \oplus (T \mathbin{\mathsf{U}} g)$ satisfies $\mathrm{SU}(T, g)(i) = 1 \iff g(i) = 0 \land \exists k > i : (g(k) = 1 \land \forall t \in [i, k),\; g(t) = 0 \land T(t) = 1)$.
   - $\mathcal{W}(X, Y;\, g) := g \oplus (X \mathbin{\mathsf{U}} (X \oplus Y)) \oplus (X \mathbin{\mathsf{U}} (X \oplus Y \oplus g))$ preserves the exact closed-open indicator $1_{[i, k)} 0$ across a balanced binary tree $\mathrm{Tree}_{\mathcal{W}}(\sigma; a_0, \dots, a_{K-1}; g)$ of strictly polynomial size $O_B(K^{\log_2 6} \cdot (L + |\sigma|)) \le O_B(K^3 \cdot (L + |\sigma|))$ (`S(h) = 6 S(h-1) + O_B(1)`, since $\log_2 6 < 3$).
3. **Theorem 1 ($\mathsf{PSPACE}$-Completeness via Finite-Horizon Stutter-Invariant DTM):** Writing
   $$\Phi_{\mathrm{run}} := \mathrm{SU}\bigl(\mathrm{Tree}_{\mathcal{W}}(u \oplus \mathrm{acc};\, \mathrm{run\_leaves};\, \mathrm{acc}),\, \mathrm{acc}\bigr), \quad \Phi_x := \mathrm{SU}\bigl(\mathcal{W}(\mathrm{Tree}_{\mathcal{W}}(c_0;\, \mathrm{init\_leaves};\, c_1),\, \mathcal{W}(c_0, \Phi_{\mathrm{run}};\, c_1);\, c_1),\, c_1\bigr)$$
   (where `run_leaves` includes $\mathrm{Gate}(c_2, \mathrm{cur\_done})$ to block $\mathrm{cur\_done}$ spikes on $c_2$-ticks, and `init_leaves` contains $c_0$, $\mathrm{INIT}(x)$ incl. $u \oplus \mathrm{cur\_done}$, and $a_{\mathrm{hit}} := u \oplus ((u \oplus \mathrm{cur\_done}) \mathbin{\mathsf{U}} \mathrm{acc})$) simulates any deterministic polynomial-space TM on a finite prefix $[i, k)$ in size $O_B(S^{1 + \log_2 6}) \le O_B(S^4)$ with **no step counter needed**, proving $\mathrm{SAT}(M, B)$ is $\mathsf{PSPACE}$-complete for all `4` disjoint cells above over every $[B] = \mathcal{L}_0$ (and transparently noting that the exact same $\Phi_x \in \mathrm{L}(\{\mathsf{U}\}, B)$ independently reproves all `16/16` $\mathsf{U}$-containing $\mathcal{L}_0$ cells, including those of `#234` and `#236`!).

## What Is NOT Claimed
- The `26` cells of Report `#158`, `8` cells of Report `#233`, `8` cells of Report `#234`, `12` disjoint cells of Report `#236` (`{S}, {S,X}, {F,S}, {F,X,S}, {G,S}, {G,X,S}, {G,F,S}, {G,F,X,S}, {U,S}, {U,S,X}, {F,U,S}, {F,U,X,S}`), and `2` pure-$\{\mathsf{G}\}$ cells of Report `#237` (`{G}, {G,X}` over $\mathcal{L}_0$, $\mathsf{NP}$-complete) are not re-claimed here (our pure-$\{\mathsf{U}\}$ formula only provides an independent reproof of the `12` $\mathsf{U}$-containing supersets among `#234` and `#236`).

## Novelty Gate 1
- `targets/` / `RESULTS.md`: verified disjoint from `#158`, `#233`, `#234`, and `bauland-0812.4848-pure-s-l0`.
- Reusing `#892` (`S2 10.2168/LMCS-5(1:1)2009 = 54/54` + `5` full HTML scans `~652k` chars incl. `2603.05055v1` Mar 2026 + live `gh "0812.4848"`): `0` external prior `PSPACE`-completeness proofs for any $\mathsf{U}$-containing $\mathcal{L}_0$ fragment.
