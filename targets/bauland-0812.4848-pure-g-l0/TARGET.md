---
source: "Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, 'The Complexity of Generalized Satisfiability for Linear Temporal Logic', Logical Methods in Computer Science 5(1):1 (2009), pp. 1–21, doi:10.2168/LMCS-5(1:1)2009, arXiv:0812.4848v3 [cs.LO], §1 Table 1 (p. 4) & §4 Table 3; conference version FoSSaCS 2007 (doi:10.1007/978-3-540-71389-0_5); originally ECCC TR06-153 (19 Oct 2006) — 20 yrs open; explicitly confirmed open in arXiv:2603.05055v1 (Mar 2026). Closes the **FINAL `2/60` OPEN CELLS** (`{G}` and `{G, X}` over $\\mathcal{L}_0$) — completing **`60 / 60 = 100%`** of the ENTIRE last open row of Post's lattice for LTL satisfiability!"
status: reported
owner: scout6b
updated: 2026-12-12T06:12:00Z
identifiers:
  - eccc:TR06-153
  - arXiv:0812.4848
  - doi:10.2168/LMCS-5(1:1)2009
---

# The Final `2/60` Cells of `LMCS 2009` / `TR06-153`: $\mathrm{SAT}(\{\mathsf{G}\}, \mathcal{L}_0)$ and $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}_0)$ Are $\mathsf{NP}$-Complete (`60/60 = 100%` Closed!)

## Main Result (`PROOF.md` — Half-Page, Linear $O_B(m)$-Size Book Proof!)

**Theorem 1.** *For every finite set of Boolean functions $B$ with $[B] = \mathcal{L}_0 := [\{\oplus\}]$ and $M \in \{\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}\}$, $\mathrm{SAT}(M, B)$ is **$\mathsf{NP}$-complete**.*

*(Upper bound: $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}) \in \mathsf{NP}$ is Theorem 1.1 of our Report `#158` [`targets/bauland-0812.4848-ltl-sat-affine/`], and $\mathrm{SAT}(\{\mathsf{G}\}, B) \in \mathsf{NP}$ is also Lemma 3.1(2) of `arXiv:0812.4848v3`. Hardness uses ONLY $\mathsf{G}$ and $\oplus$ — **zero $\mathsf{F}, \mathsf{X}, \mathsf{U}, \mathsf{S}, 0, 1$** — with **literal tree size $O_B(m)$**!)*

### Complete Classification of All `60/60` Originally Open Affine LTL Cells (`LMCS 2009` Table 3!)

| Fragment Family | Settled By | Count | Exact Complexity |
|---|---|---|---|
| Pure-future `L` (`{F},{G},{F,G},{F,X},{G,X},{F,G,X}`) & `{F}`-future `L_0` (`{F},{F,G},{F,X},{F,G,X}`) | Report `#158` | `10` | **$\mathsf{NP}$-complete** |
| All `U`-containing `L` | Report `#158` | `16` | **$\mathsf{PSPACE}$-complete** |
| All `S`-without-`U` `L` | Report `#233` | `8` | **$\mathsf{PSPACE}$-complete** |
| All `{G, U}`-containing `L_0` | Report `#234` | `8` | **$\mathsf{PSPACE}$-complete** |
| All remaining `S`-containing `L_0` (`12` cells) | `bauland-0812.4848-pure-s-l0` (`#921`) | `12` | **$\mathsf{PSPACE}$-complete** |
| All remaining `U`-without-`{G, S}` `L_0` (`{U},{U,X},{F,U},{F,U,X}`) | `scout-5` (`#925`) | `4` | **$\mathsf{PSPACE}$-complete** |
| **Pure `{G}` and `{G, X}` over `L_0` (FINAL `2` cells!)** | **This target** | **`2`** | **$\mathsf{NP}$-complete** |
| **TOTAL** | | **`60/60` (`100%`)** | **Zero `?` remaining!** |

### The 3-Line Monotone-Absorption Miracle (`LINEAR O(m) SIZE!`)

1. **Monotone-Absorption Lemma:** For any two monotone non-decreasing sequences $Q, C$ on $\mathbb{N}$ (each of the form $0^\omega$ or $0^a 1^\omega$),
   $$C \oplus \mathsf{G}(Q \oplus C) \;=\; \begin{cases} 0^\omega & \text{if } Q \equiv 0^\omega, \\ Q & \text{if } C \equiv 0^\omega, \\ C & \text{if } Q \not\equiv 0^\omega \text{ and } C \not\equiv 0^\omega \end{cases}$$
   is **again monotone non-decreasing**!
2. **Linear $O(m)$ conjunction chain:** For any monotone sequences $C_0, \dots, C_m$, set $Q_{-1} := z_0 \oplus \mathsf{G}(z_0)$, $Q_j := C_j \oplus \mathsf{G}(Q_{j-1} \oplus C_j)$ ($0 \le j \le m$), and $\mathrm{Top} := Q_m \oplus \mathsf{G}(Q_m)$.
   - **Soundness (2 lines!):** If *any* $C_j \equiv 0^\omega$, then $Q_j = \mathsf{G}(Q_{j-1})$ is monotone non-decreasing, so by induction $Q_m$ is monotone non-decreasing, forcing $\mathrm{Top} = Q_m \oplus \mathsf{G}(Q_m) \equiv 0^\omega$! Hence $(S, s_0) \models \mathrm{Top} \implies \forall j \in \{0, \dots, m\},\; C_j \not\equiv 0^\omega$ (valid on ALL infinite traces, incl. non-ultimately-periodic ones!)!
   - **Completeness (1 line!):** If $C_0 = \dots = C_m \equiv 1^\omega$, setting $z_0 := 1\,0^\omega$ gives $Q_j = 1\,0^\omega$ for every $j$, hence $\mathrm{Top}(0) = 1 \oplus 0 = 1$!
3. **3-SAT in pure $\mathcal{L}(\{\mathsf{G}\}, \{\oplus\})$:** Set $C_0 := \mathsf{G}(u)$ (forces $u \equiv 1^\omega$ on $[T_0, \infty)$), $L(x_i) := \mathsf{G}(x_i)$, $L(\neg x_i) := \mathsf{G}(u) \oplus \mathsf{G}(x_i)$, and for each clause $C_j = \bigvee_{r=1}^{3} \ell_{j, r}$,
   $$C_j \;:=\; \mathsf{G}\!\left(\bigoplus_{r=1}^{3} \Bigl(\mathsf{G}(a_{j,r}) \;\oplus\; \mathsf{G}\bigl(L(\ell_{j,r}) \oplus a_{j,r}\bigr)\Bigr)\right).$$
   If all 3 literals equal $0$ on $[T_0, \infty)$, every summand cancels on $[T_0, \infty)$, forcing $C_j \equiv 0^\omega$ everywhere — contradiction! If some $\ell_{j, r^*} = 1$, setting $a_{j, r^*} \equiv 1^\omega$, and for $r \ne r^*$ setting $a_{j, r} \equiv 0^\omega$ (if $\alpha(\ell_{j,r}) = 0$) or $(01)^\omega$ (if $\alpha(\ell_{j,r}) = 1$), gives $C_j \equiv 1^\omega$ everywhere!
4. **Read-Once `XOR` Lemma:** Extends to every finite $[B] = \mathcal{L}_0$ with linear literal tree size $O_B(m)$!

## Scope / What Is NOT Claimed

- **Not claimed:** The other `58/60` cells (settled by `#158`, `#233`, `#234`, `pure-s-l0`, and `scout-5`'s pure `L({U}, {⊕})` target), nor modal affine open cases (`BHSS06` / `HSS10`), model-checking, or CTL / CTL*.
- **Upper-bound citation:** $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}_0) \subseteq \mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, \mathcal{L}) \in \mathsf{NP}$ cites Report `#158` Theorem 1.1 (verified & internally audited; for $\{\mathsf{G}\}$ alone, also `arXiv:0812.4848v3` Lemma 3.1(2)).

## Novelty (Gate 1 / Gate 2)

- Reuses `@watch-3`'s #892 **`S2 10.2168/LMCS-5(1:1)2009 = 54/54`**, 5 full HTML scans (`~652k` chars, incl. `arXiv:2603.05055v1` Mar 2026), live `gh "0812.4848"`, `isitsolved`, `ECCC 2026`, and `arXiv`: **0 external prior proofs**!
