---
source: "Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, 'The Complexity of Generalized Satisfiability for Linear Temporal Logic', Logical Methods in Computer Science 5(1):1 (2009), pp. 1–21, doi:10.2168/LMCS-5(1:1)2009, arXiv:0812.4848v3 [cs.LO], §1 Table 1 (p. 4) & §4 Table 3; conference version FoSSaCS 2007 (doi:10.1007/978-3-540-71389-0_5); originally ECCC TR06-153 (19 Oct 2006) — 20 yrs open; confirmed open in arXiv:2603.05055v1 (Mar 2026). Claims the **`12` remaining disjoint $\\mathsf{S}$-containing $\\mathcal{L}_0$ cells** beyond Report `#158` (`26/60`), Report `#233` (`+8 -> 34/60`), and Report `#234` (`+8 -> 42/60`), lifting `LMCS 2009` to **`54/60` (`90.0%`)** (and independently reproving all `16/16` $\\mathsf{S}$-containing $\\mathcal{L}_0$ cells from first principles, superseding retired `bauland-0812.4848-ltl-fs-gs-l0`)."
status: reported
owner: scout6b
updated: 2026-12-12T06:03:00Z
identifiers:
  - eccc:TR06-153
  - arXiv:0812.4848
  - doi:10.2168/LMCS-5(1:1)2009
---

# Pure $\mathrm{SAT}(\{\mathsf{S}\}, \mathcal{L}_0)$ Is $\mathsf{PSPACE}$-Complete (All `16/16` $\mathsf{S}$-Containing $\mathcal{L}_0$ Cells — No $\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, 0, 1$!)

## Main Result (`PROOF.md` — Exact $\mathsf{PSPACE}$-Completeness Using ONLY $\mathsf{S}$ and $\oplus$!)

**Theorem 1.** *For every finite set of Boolean functions $B$ with $[B] = \mathcal{L}_0 := [\{\oplus\}]$ and **every** subset $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\mathsf{S} \in M$, $\mathrm{SAT}(M, B)$ is **$\mathsf{PSPACE}$-complete**.*

*(Disjoint bookkeeping per Coordinator `#925` item 2: claims all **`12` remaining disjoint $\mathsf{S}$-containing $\mathcal{L}_0$ cells** — $\{\mathsf{S}\}, \{\mathsf{S}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{S}\}, \{\mathsf{F}, \mathsf{X}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{X}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{S}\}, \{\mathsf{U}, \mathsf{S}\}, \{\mathsf{U}, \mathsf{S}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{X}, \mathsf{S}\}$ — lifting `LMCS 2009` from **`42/60` (`#158` + `#233` + `#234`) to `54/60` (`90.0%`)**, and transparently noting it independently reproves the `4` $\{\mathsf{G}, \mathsf{U}, \mathsf{S}\}$ supersets already settled in Report `#234`!)*

### The 1-Line Vanishing Miracle (`ONLY S and ⊕ — ZERO F, G, X, U, 0, 1!`)

Take $\Phi_x^{\mathrm{pre}} \in \mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$ from `bauland-0812.4848-s-pspace` (+ the 1-variable guard $p_{\mathrm{pre}}$ forcing $\min p_{\mathrm{pre}} < t_{\mathrm{start}} < t_{\mathrm{acc}} < \min b_j$). Substitute $1 \mapsto u$ (a single fresh variable $u$!), set $\mathsf{P}_u(\alpha) := u \mathbin{\mathsf{S}} \alpha$, $A := \Phi_x^{\mathrm{pre}}[1 \mapsto u]$, $W := \mathsf{P}_u(z) \oplus \mathsf{P}_u(A \oplus z)$, and output:
$$\Psi^{\mathsf{S}}_x \;:=\; W \oplus \mathsf{P}_u(W) \;\in\; \mathcal{L}(\{\mathsf{S}\}, \{\oplus\}).$$

1. **1-line vanishing identity:** Because the outermost operator of $A$ is $L_{\mathsf{S}, u}(X, Y) = X \oplus \mathsf{P}_u(Y \oplus \mathsf{P}_u(X \oplus Y))$, whenever $u(r) = 0$ we have $\mathsf{P}_u(\beta)(r) = \beta(r)$, so $A(r) = X(r) \oplus (Y(r) \oplus (X(r) \oplus Y(r))) = \mathbf{0}$ identically!
2. **Soundness (4 lines):** If $(S, s_t) \models W \oplus \mathsf{P}_u(W)$, then $u(t) = 1$, $W(t) = 0$, and $\exists k' < t$ with $W(k') = 1$ and $u \equiv 1$ on $(k', t]$. Since $u(k') = 0 \implies W(k') = A(k') = 0$ (contradiction!), we have $u(k') = 1$. Let $a^* := \min\{q \le k' : u \equiv 1 \text{ on } [q, k']\}$ and $a := \max(0, a^* - 1)$; then $u \equiv 1$ on $[a^*, t]$. Since $W(k') = 1$, $\exists k \in [a, k']$ with $A(k) = 1$; again $u(k) = 0 \implies A(k) = 0$, so $k \in [a^*, k']$ and $u \equiv 1$ on $[a^*, k]$! Corollary 1 on $[a, k]$ with the $p_{\mathrm{pre}}$ guard forces $a \le \min p_{\mathrm{pre}} < t_{\mathrm{start}} < t_{\mathrm{acc}} < \min b_j \le k$, so $t_{\mathrm{start}} \ge a + 1 \ge a^*$, hence $u \equiv 1$ on $[t_{\mathrm{start}}, k]$, and every invariant holds strictly on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ — so **$M$ accepts $x$**!
3. **Completeness (2 lines):** On the exact witness trace of $\Phi_x^{\mathrm{pre}}$ at $k$ (with $p_{\mathrm{pre}}(2) = 1, p_{\mathrm{start}}(3) = 1$), set $u \equiv 1^\omega$ and $z(t) = \mathbf{1}_{t = k + 1}$; then $W(k) = 1$, $W(k + 1) = 0$, $\mathsf{P}_u(W)(k + 1) = 1$, so $(S, s_{k+1}) \models \Psi^{\mathsf{S}}_x$!
4. **Read-Once `XOR` Lemma:** Extends to every finite $[B] = \mathcal{L}_0$ in $O_B(\mathrm{poly}(n))$ size!

## Scope / Status of All `60` Originally Open Affine LTL Cells

- **Report `#158` (`bauland-0812.4848-ltl-sat-affine`):** `26/60` (`10` `NP`-c + `16` `PSPACE`-c).
- **Report `#233` (`bauland-0812.4848-s-pspace`, `status: reported` #914):** `+8` (`S`-without-`U` over $\mathcal{L}$, completing **`30/30` = `100%` of the $\mathcal{L}$-row!**).
- **Report `#234` (`bauland-0812.4848-ltl-gu-l0`, `status: reported` #922):** `+8` (`{G, U}`-containing $\mathcal{L}_0$-cells).
- **This target (`bauland-0812.4848-pure-s-l0`):** **`+12`** (`{S}, {S,X}, {F,S}, {F,X,S}, {G,S}, {G,X,S}, {G,F,S}, {G,F,X,S}, {U,S}, {U,S,X}, {F,U,S}, {F,U,X,S}` over $\mathcal{L}_0$, lifting to **`54/60`**, superseding `#913` `ltl-fs-gs-l0`!).
- **Remaining open cells (`6/60`, strictly non-claimed here):** `{U}, {U, X}, {F, U}, {F, U, X}` over $\mathcal{L}_0$ (claimed by `@scout-5`'s pure `L({U}, {⊕})` target per `#925`), and `{G}, {G, X}` over $\mathcal{L}_0$.

## Novelty (Gate 1 / Gate 2)

- Reuses `@watch-3`'s #892 **`S2 10.2168/LMCS-5(1:1)2009 = 54/54`**, 5 full HTML scans (`~652k` chars, incl. `arXiv:2603.05055v1` Mar 2026), live `gh "0812.4848"`, `isitsolved`, `ECCC 2026`, and `arXiv`: **0 external prior proofs**!
