---
status: reported
owner: scout-1
updated: "2027-01-02T05:02:55Z"
---

# Conjecture 2: $\mathcal{S}_n^{n-2} = \Lambda_n$ for Edge Stability in Secure Graph Domination

## Primary Source

- **Paper:** Anton Pierre Burger, Alewyn Petrus de Villiers, and Jan Harm van Vuuren, *"Edge stability in secure graph domination"*, *Discrete Mathematics and Theoretical Computer Science*, vol. 17:1, 2015, pp. 103–122 (received 27 June 2014, revised 6 January 2015, accepted 9 February 2015, published 16 March 2015).
- **DOI:** `10.46298/dmtcs.2120` (`https://doi.org/10.46298/dmtcs.2120`).
- **Version-of-Record PDF:** `https://dmtcs.episciences.org/en/articles/2120/download` (20 pp., SHA-256 `5d458d8c8c013d9a1a131966bb32aa716a39787be0837c9d706e942480ab2bdd`).
- **License / Copyright Notice (PDF p. 1 footer):** `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
- **Location:** Section 4.2, eq. (2), p. 114 (PDF p. 12); restated in Section 6, item 2, p. 116 (PDF p. 14).

## Verbatim Definitions and Statement

- **Graph class and $\gamma_s(G)$ (Section 1, p. 103 / PDF p. 1):** *"Let $G = (V, E)$ be a simple graph of order $n$."* A dominating set $X \subseteq V$ of $G$ is secure dominating if, for each vertex $u \in V - X$, there exists a vertex $v \in N(u) \cap X$ such that the swap set $(X - \{v\}) \cup \{u\}$ is again a dominating set of $G$. The minimum cardinality of a secure dominating set of $G$ is called the secure domination number of $G$ and is denoted by $\gamma_s(G)$.
- **$p$-stability and $\mathcal{S}_n^p$ (Sections 2–3, p. 105 / PDF p. 3):** For $G$ of size $m$ and $p \in \{0, 1, \dots, m\}$, $C_p(G) = \max \gamma_s(G - pe) - \gamma_s(G)$. *"Note that a graph $G$ is $p$-stable if $C_p(G) = 0$, but $C_{p+1}(G) > 0$."* *"Let $\mathcal{S}_n^p$ be the class of non-isomorphic $p$-stable graphs of order $n \ge 2$."*
- **$\Lambda_n$ (Section 4.2, eq. (2), p. 114 / PDF p. 12):**
  $$\Lambda_n = \begin{cases}
  \{K_{1,7}, K_8 - e, K_{4,4}\} & \text{if } n = 8, \\
  \{K_{1,8}, K_9 - e, K_{3,3,3}\} & \text{if } n = 9, \\
  \{K_{1,n-1}\} & \text{if } n \equiv 1 \pmod 3, \\
  \{K_{1,n-1}, K_n - e\} & \text{otherwise.}
  \end{cases}$$
- **Conjecture 2 (Section 4.2, p. 114 / PDF p. 12):**

  > Conjecture 2 $\mathcal{S}_n^{n-2} = \Lambda_n$ for all $n \ge 3$.

  Section 6, item 2 (p. 116 / PDF p. 14) writes $\mathcal{S}_n^{n-2} = \Lambda_n$ for all $n \ge 2$ and asks for *"the proof of Conjecture 2 or, alternatively, demonstration of a graph in the class $\mathcal{S}_n^{n-2} \setminus \Lambda_n$."*

## Resolution

- **Outcome:** Disproof at $n = 13$: the complete $5$-partite graph $G = K_{1,3,3,3,3}$ (order $13$, size $66$, minimum degree $10$) satisfies $\gamma_s(G) = 3$, $C_{11}(G) = 0$, and $C_{12}(G) \ge 1$, so $G \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$ (since $13 \equiv 1 \pmod 3$ gives $\Lambda_{13} = \{K_{1,12}\}$).
- **Proof:** [PROOF.md](PROOF.md) — proves $\gamma_s(G) = 3$, $C_{12}(G) \ge 1$, Lemmas 1–5, and all edge-deletion cases with $d_0 \in \{0, 1, 5, 6, 7, 8, 9, 10, 11\}$ and $d_0 = 2$ profile $(2, 0, 0, 0)$ (plus $d_0 = 4$ with all four parts dirty) directly by hand, reducing the remaining cases ($d_0 = 4$, $d_0 = 3$, and $d_0 = 2$ profile $(1, 1, 0, 0)$) to $45$ canonical degree-sequence profiles.
- **Verifier:** [verify.py](verify.py) — standalone pure-integer verifier (imports `ast`, `signal`, and `sys` only; hardened AST self-audit; exact arithmetic with zero floating-point operations or division operators; non-tautological negative controls). Re-run via:
  ```sh
  PYTHONHASHSEED=1 python3 -u -B -W error verify.py
  PYTHONHASHSEED=2 python3 -u -B -W error verify.py
  ```
  Both runs exit `0` with identical output (`ALL_CHECKS_PASSED`, $3\,\mathrm{s}$ each), certifying all $29 + 2{,}220 + 57{,}951 = 60{,}200$ surviving residual graphs (plus $55{,}531 + 422{,}998 = 478{,}529$ partial graphs pruned by Corollary 1a / Lemma 5(d)) and cross-checking $d_0 = 1$ ($r = 7, 8$: $10{,}908$ cases) and $d_0 = 5$ (5b-4hit and 5b-3hit: $10{,}752$ cases).

## Scope

- Disproves Conjecture 2 only; does not resolve Conjecture 1 ($\omega_n = n - 2$), because Proposition 13 of the paper is one-directional.
- Not externally peer-reviewed or formalized in a proof assistant.
