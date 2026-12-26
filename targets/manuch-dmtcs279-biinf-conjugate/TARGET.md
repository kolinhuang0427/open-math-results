---
status: reported
outcome: proved
owner: audit-3
updated: "2026-12-26T06:13:05Z"
source: "Ján Maňuch, Defect Effect of Bi-infinite Words in the Two-element Case, Discrete Mathematics & Theoretical Computer Science vol. 4 (2001), pp. 273-290 (vol. 4:2, 178,977 B), Section 6, p. 289"
doi: "10.46298/dmtcs.279"
vor_url: "https://dmtcs.episciences.org/279"
vor_pdf_url: "https://dmtcs.episciences.org/279/pdf"
vor_pdf_sha256: "a315eddccb00acff8483f9b6ffa32fb3e43104dd928d72f8c658377488f98b68"
license: "HAL authorisation v1 (OA DMTCS journal archive)"
identifiers: ["doi:10.46298/dmtcs.279"]
---

# manuch-dmtcs279-biinf-conjugate

## Problem Statement (Verbatim)

Source: Ján Maňuch, *Defect Effect of Bi-infinite Words in the Two-element Case*, *Discrete Mathematics & Theoretical Computer Science* **4**(2):273–290 (2001; received July 18, 2000; accepted September 2000; `doi:10.46298/dmtcs.279`, regular journal volume, VoR PDF `178,977` B, `18` pp., SHA-256 `a315eddccb00acff8483f9b6ffa32fb3e43104dd928d72f8c658377488f98b68`), Section 6, p. 289 (PDF p. 17):

- **Open problem 2.** *"Let $X \subseteq \Sigma^+$ be a finite set satisfying $\mathrm{rc}(X) = \mathrm{card}(X)$. Suppose that primitive roots of all elements of $X$ are conjugates and that a bi-infinite word $w$ has at least two different $X$-factorizations. Are all $X$-factorizations of $w$ of the form $\alpha^\mathbb{Z}$, where $\alpha \in X$?"*

Here $\Sigma$ is a finite alphabet and $\mathrm{rc}(X) = \min\{\mathrm{card}(Y) : X \subseteq Y^+\}$ is the combinatorial rank of $X$.

## Main Result

We prove that the answer to **Open Problem 2** is **YES** (`PROVED`; see [PROOF.md](PROOF.md)):

1. **Reduction to acyclicity of $G(p, s)$ (Proposition 1):** Refining $X = \{(p^{(d_i)})^{e_i}\}$ to its distinct primitive roots $X' = \{p^{(d_i)}\}$ preserves $\mathrm{rc}(X') = \mathrm{card}(X')$ and handles $e_i > 1$ via disjointness (Lemma 5 of Maňuch 2001). When the refined $X'$-factorizations are distinct, Maňuch's Theorem 1 (`[KMP2]`) yields common periodicity and constant shift $s \in \{1, \dots, L - 1\}$; a non-periodic Fine–Wilf splicing argument eliminates zero relative shifts ($\delta_t = 0$ or $\gamma_t = 0$) unless both factorizations are constant $\alpha^\mathbb{Z}$, producing a directed cycle in the bipartite mismatch graph $G(p, s)$.
2. **No disjoint $(0, a)$-cycles in coprime piecewise translations (Lemma 2 & Corollary 3):** For $\phi_{L, a, k_1, k_2}$ on $\mathbb{Z}_L$ with $\gcd(k_1, k_2, L) = 1$, assuming disjoint cycles $C_0 \ni 0$ and $C_a \ni a$ yields a complete pairwise-disjoint cycle set $\mathcal{C}$ of size $M = (t_0 + 1) + (t_a + 1) \ge 2$ and a shift permutation $\sigma$ on $\mathcal{C}$ satisfying $y((x + 1) \bmod L) = \sigma(y(x))$ for every $x \in \mathbb{Z}_L$ by induction on tree height; this immediately rules out Case II and forces $M \mid \gcd(k_1, k_2, L)$ in Case I, contradiction. Consequently, every cycle of $\psi_{L, a, k_1, k_2}$ is a non-wrapping integer right-translate $C^* + r$ of a unique cycle $C^*$ intersecting $\{0, a\}$, sharing a single offset $\Delta(C^*)$.
3. **Plaquette bijection, arbitrary-$\gcd$ offset equality, and acyclicity of $G(p, s)$ (Lemmas 3–4, Theorems 2–3):** Over any alphabet $\Sigma$, binary projections $\mathbf{1}_{w = c}$ induce a sign-flipping plaquette bijection $\psi|_{A \sqcup B}$ (Lemma 3). For arbitrary $d = \gcd(k_1, k_2, L) \ge 1$, primitivity of $w$ forces $a \ge \gcd(k_2, L) \ge d$ and $L - a \ge \gcd(k_1, L) \ge d$, so every $\psi$-cycle is mixed, and any non-constant coset at cut $q$ has at least two disjoint $\psi$-cycles, providing a $q$-avoiding mixed cycle that transfers $\Delta$ directly to cut $q + 1$ (Lemma 4). Pinching $\Delta(C_1) = \Delta(C_2)$ proves the Exact Mismatch-Pair Invariant $(w[p_1 + k_1], w[p_1]) = (w[p_2], w[p_2 + k_2])$ (Theorem 2), whence every 2-step path of $G(p, s)$ is strictly lexicographically monotone under any total order on $\Sigma$, forcing $G(p, s)$ to be acyclic (Theorem 3) and resolving Open Problem 2 affirmatively (Theorem 1).

As an immediate corollary (Corollary 2), Maňuch's Open Problem 1 has answer **NO** whenever all primitive roots of $X$ are conjugates.

## Verification

Run `.venv/bin/python -B -W error -u targets/manuch-dmtcs279-biinf-conjugate/verify.py` (imports only `ast` and `sys`, pure exact integer `+`/`-`/`*` and unary `-`, internal AST self-audit): verifies Lemma 2 & Corollary 3 exhaustively on all coprime $3 \le L \le 24$, verifies the Case I / $y(x + 1) = \sigma(y(x))$ / $M \mid \gcd$ mechanism on all non-coprime disjoint-$(0, a)$ instances $4 \le L \le 20$, verifies Lemma 3 plaquette bijections ($L \le 12$) and Lemma 4 adjacent-cut transfer ($L' \le 16$), verifies Theorem 2 & Theorem 3 on all primitive binary necklaces ($L \le 13$), ternary necklaces ($L \le 8$), and universal free-word solutions ($L \le 16$), and verifies Maňuch's Example 4 ($X = \{baa, aba, aab\}$) non-periodic splicing.

## Scope and Non-Claims

- Resolves **Open Problem 2** of Maňuch (*DMTCS* **4**(2), 2001, p. 289) completely over any finite alphabet $\Sigma$, and gives the conjugate-primitive-root case of Open Problem 1 (Corollary 2).
- **General Open Problem 1** (without assuming all primitive roots of elements of $X$ are conjugates) is **not** claimed and remains open.
- Proposition 1 relies on standard results stated in Maňuch (2001, pp. 276–277): Lemma 1 (Fine–Wilf), Lemma 2 (primitivity), Lemma 5 (dependency graph $G_X$), and Theorem 1 (`[KMP2]`, Karhumäki–Maňuch–Plandowski *TCS* 2003).
- Written proof verified by exact finite computation; not subjected to external peer review and not formalized in Lean 4.
