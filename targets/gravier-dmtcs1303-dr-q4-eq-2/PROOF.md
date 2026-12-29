# Proof: Exact Value $D_R(Q_4) = 2$ (Gravier et al. 2017, Theorem 1.1(3) & §6)

> **Disclaimer:** This proof and its accompanying computational certificate and verifier are **not externally peer-reviewed and not formalized in Lean 4**.
>
> **Nature of proof:** This is a **complete, exhaustive, symmetry-reduced computer-assisted proof** of $D_R(Q_4) = 2$: every mathematical step is proved analytically below, and the finite backward-induction winning strategy is certified by `dr_q4_cert.txt` (`1,241` lines, `35,102` bytes, SHA-256 `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`) and exhaustively verified by the pure-integer script `verify.py`. No trust in the search program that discovered `dr_q4_cert.txt` is required.

## Problem Statement

Source: Sylvain Gravier, Kahina Meslem, Simon Schmidt, and Souad Slimani, *"A New Game Invariant of Graphs: the Game Distinguishing Number"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**) **vol. 19:1**, #2, 2017 (`doi:10.23638/DMTCS-19-1-2`, `dmtcs:1303`, `arXiv:1410.3359v7`, `hal-01158039v3`, 15 pp.).

- **Distinguishing game:** On a finite graph $G = (V, E)$ with palette $\{1, \dots, d\}$ ($d \in \mathbb{N}^*$), two players—**Rascal** and **Gentle**—alternately choose an uncolored vertex and assign it any color in $\{1, \dots, d\}$ (no passing; non-surjective colorings are permitted). Once all vertices are colored, **Gentle** wins if the resulting coloring $c : V \to \{1, \dots, d\}$ is *distinguishing* (i.e., $c \circ \varphi = c \implies \varphi = \mathrm{id}$ for all $\varphi \in \operatorname{Aut}(G)$); otherwise **Rascal** wins. The invariant $D_R(G)$ (written $D_{\mathcal{R}}(G)$ in the paper) is the least $d$ for which Gentle has a winning strategy when Rascal moves first.
- **Theorem 1.1(3) (p. 2):** *"We have $2 \le D_{\mathcal{R}}(Q_4) \le 3$."*
- **§6 Conclusion (p. 14):** *"For the hypercube of dimension $4$, determining if $D_{\mathcal{R}}(Q_4)$ is equal to $2$ or $3$ remains open."*

## Main Theorem

**Theorem.** $D_R(Q_4) = 2$.

Combined with Theorem 1.1(1)–(2) of Gravier et al. (2017), this completely determines both game distinguishing numbers for every hypercube $Q_n$ ($n \ge 2$): $D_G(Q_n) = \infty$ for all $n \ge 2$, $D_R(Q_2) = D_R(Q_3) = 3$, and $D_R(Q_n) = 2$ for all $n \ge 4$.

## Complete Proof

### 1. Lower Bound ($D_R(Q_4) \ge 2$)

With $d = 1$ color, the unique complete coloring $c(x) = 1$ is preserved by every non-identity automorphism of $Q_4$ (for example, flipping coordinate $0$: $x \mapsto x \oplus 1$). Hence $D_R(Q_4) \ge D(Q_4) = 2$.

### 2. Exact Automorphism Group $\operatorname{Aut}(Q_4)$

Identify $V(Q_4)$ with $\{0,1\}^4 \cong \{0, 1, \dots, 15\}$ (bit $i$ encodes coordinate $i \in \{0,1,2,3\}$), with an edge $\{u, v\} \in E(Q_4)$ iff the Hamming weight $\operatorname{wt}(u \oplus v) = 1$.

For each permutation $\pi \in S_4$ and translation vector $m \in \{0,1\}^4$, define $\varphi_{\pi, m}(x) = \pi(x) \oplus m$, where bit $\pi(i)$ of $\pi(x)$ equals bit $i$ of $x$. Every $\varphi_{\pi, m}$ is a bijection preserving $\operatorname{wt}(u \oplus v)$, hence belongs to $\operatorname{Aut}(Q_4)$. These $4! \cdot 2^4 = 384$ maps are pairwise distinct: $\varphi_{\pi, m}(0) = m$ recovers $m$, and $\varphi_{\pi, m}(e_i) \oplus m = e_{\pi(i)}$ recovers $\pi$ (where $e_i = 2^i$).

Conversely, let $\varphi \in \operatorname{Aut}(Q_4)$ be arbitrary, and put $m = \varphi(0)$ and $\psi(x) = \varphi(x) \oplus m$. Then $\psi \in \operatorname{Aut}(Q_4)$ fixes $0$, so it preserves graph distance from $0$ (Hamming weight). In particular, $\psi$ permutes the $4$ weight-$1$ vertices $\{e_0, e_1, e_2, e_3\}$ via some $\pi \in S_4$, so $\psi(e_i) = e_{\pi(i)}$. For every $x \in \{0,1\}^4$, the weight $\operatorname{wt}(x)$ together with the distance vector $(d_{Q_4}(x, e_0), \dots, d_{Q_4}(x, e_3))$ uniquely determines $x$, because $d_{Q_4}(x, e_i) = \operatorname{wt}(x \oplus e_i) = \operatorname{wt}(x) + 1 - 2x_i$. Since $\psi$ preserves graph distances and fixes $0$, $\psi(x)$ has the same weight and the same distances to $(e_{\pi(0)}, \dots, e_{\pi(3)})$ as $x$ has to $(e_0, \dots, e_3)$, forcing $\psi(x) = \pi(x)$ for all $x \in \{0,1\}^4$. Thus $\varphi = \varphi_{\pi, m}$, and
$$|\operatorname{Aut}(Q_4)| = 384.$$
The verifier `verify.py` also directly checks that all $384$ maps are distinct edge-preserving bijections of $Q_4$ and that all $16$ distance vectors $(d_{Q_4}(x, e_i))_{i=0}^3$ are distinct.

### 3. Symmetry Reduction Lemma

A *partial $2$-coloring* is a function $s : V(Q_4) \to \{0, 1, 2\}$, where $0$ denotes uncolored and $1, 2$ are the two colors. We encode $s$ as the $32$-bit integer $\sum_{x=0}^{15} s(x) \cdot 4^x$. Let $\operatorname{rem}(s) = |\{x \in V(Q_4) : s(x) = 0\}|$.

Define the group action of $\Gamma = \operatorname{Aut}(Q_4) \times S_2$ (order $768$) on partial $2$-colorings by: for $\gamma = (\varphi, b) \in \operatorname{Aut}(Q_4) \times \{0, 1\}$,
$$(\gamma \cdot s)(x) = \tau_b\bigl(s(\varphi(x))\bigr),$$
where $\tau_0 = \mathrm{id}$ and $\tau_1$ swaps $1 \leftrightarrow 2$ while fixing $0$.

**Lemma (Symmetry invariance of winning positions).** For any partial $2$-coloring $s$, any $\gamma = (\varphi, b) \in \Gamma$, and either player $P \in \{\text{Gentle}, \text{Rascal}\}$ to move, Gentle has a winning strategy from $(s, P)$ if and only if Gentle has a winning strategy from $(\gamma \cdot s, P)$.

*Proof.* First, $\gamma$ preserves $\operatorname{rem}(s)$ and induces a bijection between legal moves from $s$ and legal moves from $\gamma \cdot s$: since both players use the full symmetric palette $\{1, 2\}$, coloring an uncolored vertex $v$ with $c \in \{1, 2\}$ corresponds to coloring the uncolored vertex $\varphi^{-1}(v)$ with $\tau_b(c)$, yielding $\gamma \cdot s'$. Second, when $\operatorname{rem}(s) = 0$, a complete $2$-coloring $c$ is distinguishing iff $\gamma \cdot c$ is distinguishing: for any $\psi \in \operatorname{Aut}(Q_4)$,
$$(\gamma \cdot c) \circ \psi = \gamma \cdot c \iff \tau_b \circ c \circ \varphi \circ \psi = \tau_b \circ c \circ \varphi \iff c \circ (\varphi \psi \varphi^{-1}) = c,$$
since $\tau_b$ is a bijection and $\psi \mapsto \varphi \psi \varphi^{-1}$ is an automorphism of $\operatorname{Aut}(Q_4)$ fixing $\mathrm{id}$. Backward induction on $\operatorname{rem}(s) \in \{0, \dots, 16\}$ completes the proof. $\square$

### 4. Finite Acyclic Winning-Strategy Certificate for $D_R(Q_4) \le 2$

The top-level file `dr_q4_cert.txt` (`1,241` lines, `35,102` bytes, SHA-256 `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`) lists finite sets of partial $2$-colorings:

- $\mathcal{G}_r$ for $r \in \{15, 13, 11, 9, 7, 5\}$ (Gentle to move, $\operatorname{rem}(s) = r$), of sizes:
  $$|\mathcal{G}_{15}| = 1,\; |\mathcal{G}_{13}| = 4,\; |\mathcal{G}_{11}| = 14,\; |\mathcal{G}_9| = 62,\; |\mathcal{G}_7| = 219,\; |\mathcal{G}_5| = 629 \qquad (\text{total } 929),$$
- $\mathcal{R}_r$ for $r \in \{14, 12, 10, 8, 6, 4\}$ (Rascal to move, $\operatorname{rem}(s) = r$), of sizes:
  $$|\mathcal{R}_{14}| = 1,\; |\mathcal{R}_{12}| = 2,\; |\mathcal{R}_{10}| = 6,\; |\mathcal{R}_8| = 23,\; |\mathcal{R}_6| = 68,\; |\mathcal{R}_4| = 199 \qquad (\text{total } 299).$$

Each automorphism $\varphi$ in `dr_q4_cert.txt` is indexed `0..383` in the enumeration order of `build_cube_auts(4)` (lexicographic over $\pi \in S_4$ and `mask` $\in \{0, \dots, 15\}$), and `apply_gamma(s, aut, swap)` computes $(\gamma \cdot s)(i) = \tau_{\text{swap}}(s(\text{aut}[i]))$.

**Claim.** Gentle has a winning strategy from every $(s, \text{Gentle})$ with $s \in \mathcal{G}_r$ ($r \in \{15, 13, 11, 9, 7, 5\}$) and from every $(s, \text{Rascal})$ with $s \in \mathcal{R}_r$ ($r \in \{14, 12, 10, 8, 6, 4\}$), and therefore from the empty board $(s_0, \text{Rascal})$ at $r = 16$.

*Proof (backward induction on $r$, verified exhaustively by `verify.py`).*

1. **Base ($r = 4$, Rascal to move):** For every $s \in \mathcal{R}_4$ ($199$ states), an unpruned exact minimax search over all remaining $4$ plies (Rascal, Gentle, Rascal, Gentle) verifies:
   $$\forall (v_1, c_1)\; \exists (v_2, c_2)\; \forall (v_3, c_3)\; \exists (v_4, c_4)$$
   (ranging over all legal uncolored vertices and colors in $\{1, 2\}$) such that the resulting complete $2$-coloring is not preserved by any of the $383$ non-identity automorphisms of $Q_4$. (The unpruned exact minimax search visits $29,446$ nodes and checks $14,267$ complete $2$-coloring leaves directly.)
2. **Gentle step ($r \in \{5, 7, 9, 11, 13, 15\}$):** For every $s \in \mathcal{G}_r$ ($929$ distinct states total), the certificate specifies an uncolored vertex $v \in \{0, \dots, 15\}$, a color $c \in \{1, 2\}$, an index `rid` with $t \in \mathcal{R}_{r-1}$, and a group element $\gamma = (\varphi, b) \in \Gamma$ such that $\gamma \cdot (s|_{v \mapsto c}) = t$. By the induction hypothesis, Gentle wins from $(t, \text{Rascal})$; by the Symmetry Reduction Lemma, Gentle wins from $(s|_{v \mapsto c}, \text{Rascal})$; thus playing $(v, c)$ wins from $(s, \text{Gentle})$.
3. **Rascal step ($r \in \{6, 8, 10, 12, 14\}$):** For every $s \in \mathcal{R}_r$ ($100$ distinct internal states) and **every** legal move $(v, c)$ of Rascal ($2r$ moves per state; $1,380$ total moves), the certificate gives an index `gid` with $t \in \mathcal{G}_{r-1}$ and a group element $\gamma = (\varphi, b) \in \Gamma$ such that $\gamma \cdot (s|_{v \mapsto c}) = t$. By the induction hypothesis and the Symmetry Reduction Lemma, Gentle wins from $(s|_{v \mapsto c}, \text{Gentle})$ for every legal move of Rascal, hence from $(s, \text{Rascal})$.
4. **Root ($r = 16$, empty board $s_0 \equiv 0$, Rascal to move):** The unique root state in $\mathcal{G}_{15}$ is $s_{\text{root}}$ assigning $0 \mapsto 1$ and all other vertices $0$. For every legal opening move $(v, c)$ of Rascal ($32$ moves), the translation $\varphi(x) = x \oplus v$ and color swap $b = c - 1$ give $\gamma \cdot (s_0|_{v \mapsto c}) = s_{\text{root}} \in \mathcal{G}_{15}$ (`verify.py` checks all $32$ moves directly). By Step 2 and the Symmetry Reduction Lemma, Gentle wins from $(s_0, \text{Rascal})$.

Since $\operatorname{rem}(s)$ strictly decreases at every move ($16 \to 15 \to \dots \to 4 \to 0$), the induction is acyclic and unconditionally sound: no minimality or canonicality assumption on the certificate states is needed, only existence of a valid $\gamma \in \Gamma$ witnessing each transition. $\square$

### 5. Structural Remark: Why the Opening Uses $\mathrm{Bar}$-Pairing (and Why Pure $\mathrm{Bar}$-Pairing Fails)

On the first three rounds ($r = 15, 13, 11$, all $1 + 4 + 14 = 19$ Gentle states in `dr_q4_cert.txt`), Gentle **always** replies on the $\mathrm{Bar}$-antipode $\bar{u} = u \oplus 15$ of Rascal's just-colored vertex $u$:
- **Round 1 ($r = 15$):** Gentle matches Rascal's color on $\bar{u}$, creating the unique canonical monochromatic antipodal pair $\mathcal{R}_{14} = \{\{7:1, 8:1\}\}$.
- **Round 2 ($r = 13$):** On all $4$ non-isomorphic replies of Rascal, Gentle assigns the *opposite* color to $\bar{u}$, forcing the $2$ canonical states in $\mathcal{R}_{12}$ (one $(1,1)$-pair and one $(1,2)$-pair, at Hamming distance $1$ or $2$).
- **Round 3 ($r = 11$):** On all $14$ non-isomorphic replies of Rascal, Gentle again answers on $\bar{u}$ (leaving $6$ canonical states in $\mathcal{R}_{10}$).

By contrast, in a *restricted* game where Gentle is forced to reply on $\bar{u}$ on **all** $8$ rounds, Rascal wins unconditionally: Rascal assigns color $1$ to all $8$ vertices of the $3$-cube $Q_3 = \{x : x_3 = 0\}$ (one vertex per antipodal pair), leaving the opposite $3$-cube $\{x : x_3 = 1\}$ to be $2$-colored by Gentle, which can never eliminate all automorphisms of $Q_3$ because $D(Q_3) = 3$ (a fact also checked explicitly by `verify.py`: $0/256$ distinguishing $2$-colorings of $Q_3$). Thus Gentle's winning strategy succeeds by pairing on $\mathrm{Bar}$ for the opening $3$-pair skeleton and then breaking $\mathrm{Bar}$-pairing in later rounds to evade Rascal's monochromatic-$Q_3$ trap.

### 6. Verification Summary

The pure-integer Python verifier `verify.py` (with AST self-audit rejecting floats, complex literals, true/floor division, modulo, exponentiation, and non-exact modules) independently verifies:
1. SHA-256 of top-level `dr_q4_cert.txt` equals `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`.
2. $|\operatorname{Aut}(Q_3)| = 48$ with $0/256$ distinguishing $2$-colorings ($D(Q_3) \ge 3$) and $|\operatorname{Aut}(Q_4)| = 384$ with $22,656/65,536$ distinguishing $2$-colorings ($D(Q_4) = 2$), plus $D_R(Q_4) \ge 2$.
3. Every opening move ($32$), every Gentle move ($929$), every internal Rascal move ($1,380$), and every `rem = 4` endgame leaf ($199$, solved by unpruned exact minimax checking $14,267$ complete $2$-coloring leaves).
4. All $19$ opening Gentle moves at $r \in \{15, 13, 11\}$ play the $\mathrm{Bar}$-antipode $\bar{u} = u \oplus 15$.
