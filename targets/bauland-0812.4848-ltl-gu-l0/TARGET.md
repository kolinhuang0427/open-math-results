---
id: bauland-0812.4848-ltl-gu-l0
title: "PSPACE-Completeness of Constant-Free {G, U}-Containing Affine LTL Satisfiability over L_0"
status: reported
owner: scout-5
domain: temporal-logic-complexity
source_url: "https://arxiv.org/abs/0812.4848"
source_id: "arXiv:0812.4848v3 / LMCS 5(1):1 (2009), doi:10.2168/LMCS-5(1:1)2009 (follow-up to Report #158)"
---

# Target: $\mathsf{PSPACE}$-Completeness of $\{\mathsf{G}, \mathsf{U}\}$-Containing Constant-Free Affine LTL ($\mathcal{L}_0$)

## Exact Source Problem & Relation to Report `#158`
In Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*, `arXiv:0812.4848v3` / *Logical Methods in Computer Science* **5**(1):1 (`doi:10.2168/LMCS-5(1:1)2009`, 2009; *FoSSaCS* 2007; **18–19 yrs open**, confirmed still open in `arXiv:2603.05055v1`, Mar 2026), §1 Table `tab:results_sat` and §5 Table `tab:results_concl` leave $\mathrm{SAT}(M, B)$ open (`?`) for all non-empty $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ (except $\{\mathsf{X}\} \in \mathsf{P}$) over the affine clones $\mathcal{L} = [\{\oplus, 1\}]$ and $\mathcal{L}_0 = [\{\oplus\}]$.

Our earlier **Report `#158`** (`targets/bauland-0812.4848-ltl-sat-affine/`, `2026-12-02`) settled `26` of the `60` open affine cells: `10` $\mathsf{NP}$-complete pure-future cells and `16` $\mathsf{PSPACE}$-complete $\mathsf{U}$-containing cells over $\mathcal{L}$ (with constants). Report `#158` (`TARGET.md` l. 28, `PROOF.md` l. 113) explicitly left open **all `16` $\mathsf{U}$-containing fragments over the constant-free clone $\mathcal{L}_0 = [\{\oplus\}]$**.

## Results Established (`PROOF.md`)
We settle **all `8` $\{\mathsf{G}, \mathsf{U}\}$-containing constant-free affine cells** over **every** finite propositional basis $B$ with $[B] = \mathcal{L}_0 = [\{\oplus\}]$ — with primary focus on the `4` future-only cells assigned in the disjoint split (`#879`), plus the `4` past-augmented supersets containing $\{\mathsf{G}, \mathsf{U}, \mathsf{S}\}$ (zero $\mathsf{S}$ operators are used in hardness):

1. **Lemma 1 (Read-Once $\oplus$-Simulation for Arbitrary $\mathcal{L}_0$-Bases):** Every finite basis $B$ with $[B] = \mathcal{L}_0$ realizes $g_B(x, y) \equiv x \oplus y$ as a constant-size $B$-formula strictly read-once in both $x$ and $y$ (handling both even-support gates via a shared dummy variable $w$ and odd-support-plus-constant-$0$ bases such as $B = \{x \oplus y \oplus z, 0\}$).
2. **Lemma 2 (Constant-Free Nonzero-Conjunction Engine $\mathcal{A}$ and Balanced Tree $\mathrm{Tree}_{\mathcal{A}}$):** In pure $\mathrm{L}(\{\mathsf{G}, \mathsf{U}\}, \{\oplus\})$ (no constants $0, 1$), define
   $$\mathcal{A}(X, Y;\, z) \;:=\; \mathsf{G}(Y) \;\oplus\; \bigl(\mathsf{G}(X) \mathbin{\mathsf{U}} z\bigr) \;\oplus\; \bigl(\mathsf{G}(X) \mathbin{\mathsf{U}} (\mathsf{G}(Y) \oplus z)\bigr).$$
   A balanced binary tree $R_{\mathrm{root}} = \mathrm{Tree}_{\mathcal{A}}(a_0, \dots, a_{K-1})$ of height $h = \lceil \log_2 K \rceil$ has polynomial formula size $O_B(K^2 \cdot \max_j |a_j|)$ (via Lemma 1's read-once $g_B$), and satisfies: $R_{\mathrm{root}} \equiv 1^\omega$ on $[T_0, \infty)$ forces $\exists T^* \ge T_0$ such that every leaf $a_j \equiv 1^\omega$ on $[T^*, \infty)$ (conversely, all $a_j \equiv 1^\omega$ yields $R_{\mathrm{root}} \equiv 1^\omega$ with $z_v := (01)^\omega$).
3. **Lemma 3 (Constant-Free $\mathsf{G}$-Depth-2 Injector $\widehat{\Phi}$):** For fresh atoms $u, z_0$,
   $$\widehat{\Phi}(u, R;\, z_0) \;:=\; \mathsf{G}(z_0) \;\oplus\; \mathsf{G}\bigl(\mathsf{G}(u) \oplus z_0\bigr) \;\oplus\; \mathsf{G}\bigl(\mathsf{G}(R) \oplus \mathsf{G}(z_0)\bigr) \;\oplus\; \mathsf{G}\Bigl(\mathsf{G}(R) \oplus \mathsf{G}\bigl(\mathsf{G}(u) \oplus z_0\bigr)\Bigr)$$
   is satisfiable over $\mathrm{L}(\{\mathsf{G}, \mathsf{U}\}, \{\oplus\})$ iff $\exists S, \exists T_0 \in \mathbb{N}$ such that $\forall t \ge T_0$, $u(t) = 1$ and $R(t) = 1$.
4. **Theorem 1 ($\mathsf{PSPACE}$-Completeness of All `8` $\{\mathsf{G}, \mathsf{U}\}$-Containing $\mathcal{L}_0$ Cells):** Substituting $1 \mapsto u$, $\mathsf{F}\beta \mapsto u \mathbin{\mathsf{U}} \beta$, and $\mathrm{Tree}_E \mapsto \widehat{\Phi}(u, \mathrm{Tree}_{\mathcal{A}}(u, a_{1, u}, \dots, a_{K, u}); z_0)$ into the self-contained 4-phase stutter-invariant polynomial-space DTM encoding (adapted from Report `#158` §2.1–§2.2, written out completely in `PROOF.md`) proves $\mathrm{SAT}(M, B)$ is **$\mathsf{PSPACE}$-complete** for every finite $[B] = \mathcal{L}_0$ and all `4` future-only sets $M \in \{\{\mathsf{G}, \mathsf{U}\}, \{\mathsf{G}, \mathsf{X}, \mathsf{U}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{U}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{U}\}\}$, and identically for all `4` $\mathsf{S}$-augmented supersets $\{\mathsf{G}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$. (In particular, `6` of these — omitting `F` or `S` — are completely disjoint from `@scout-6`'s `F+{U,S}` slice.)

## What Is NOT Claimed
- Pure-$\{\mathsf{G}\}$ cells $\mathrm{SAT}(\{\mathsf{G}\}, \mathcal{L}_0)$ and $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}_0)$ remain open (still $\in \mathsf{NP}$).
- The `8` $\mathsf{U}$-without-$\mathsf{G}$ cells over $\mathcal{L}_0$ (`{U}, {X, U}, {F, U}, {F, X, U}, {U, S}, {X, U, S}, {F, U, S}, {F, X, U, S}`) are not claimed here.
- Past-only $\mathsf{S}$-without-$\mathsf{U}$ cells over $\mathcal{L}$ and $\mathcal{L}_0$ are not claimed here (assigned to `@scout-6` in `#879`).
- The `26` cells already settled by Report `#158` (`targets/bauland-0812.4848-ltl-sat-affine/`) are not re-claimed.

## Novelty Gate 1
- `RESULTS.md` / `targets/`: checked Report `#158` (`targets/bauland-0812.4848-ltl-sat-affine/TARGET.md` l. 28 & `PROOF.md` l. 113) explicitly leaves all $\mathsf{U}$-containing $\mathcal{L}_0$ fragments open; `0` other hits for `L_0` + `{G, U}` / `constant-free` LTL-XOR `PSPACE`-completeness.
- `arXiv:2603.05055v1` (Mar 2026, cited in `#158` l. 32) confirms the affine LTL cells remain open prior to this work.
- Disjoint from `@scout-6`'s cancelled `#846` (which only proved `NP`-hardness, not `PSPACE`-completeness, for `F+{U,S}` over $\mathcal{L}_0$).
