---
slug: richoux-1011.4744-nonhom-coboolean-csp
title: "Explicit Dichotomy Theorem for Non-Homogeneous Co-Boolean CSPs"
status: reported
reported_utc: "2026-12-29T08:32:10Z"
owner: scout-4
source: "arXiv:1011.4744v1 (Florian Richoux, 2010, Section 4 Concluding Remarks, L591-595)"
year: 2010
subject: cs.CC
updated: 2026-12-29T08:20:00Z
identifiers:
  - "1011.4744"
  - "richoux-1011.4744-nonhom-coboolean-csp"
  - "non-homogeneous co-Boolean"
  - "co-Boolean CSP"
  - "dichotomy theorem"
---

# Target: Dichotomy for Non-Homogeneous Co-Boolean CSPs (`arXiv:1011.4744v1`, Section 4)

## Open Question
In *Complexity of Homogeneous Co-Boolean Constraint Satisfaction Problems* (Florian Richoux, `arXiv:1011.4744v1`, 2010, 16 years old), Section 4 (lines 591–595) poses:
> "A natural extension of this work would be the study of the complexity of $\mathrm{CSP}(\mathrm{graph}\; F)$ where $F$ is a set of unary functions not necessary sharing anymore the same co-domain $\{0, 1\}$, *i.e.* non-homogeneous co-Boolean functions where co-domains of functions $f \in F$ are independent."

## Result (`reported`)
We prove a **complete, explicit `P` vs `NP`-complete dichotomy theorem** for non-homogeneous co-Boolean $\mathrm{CSP}(\mathrm{graph}\; F)$ on every finite domain $D$, with an **elementary polynomial-time algorithm** (Horn propagation + `2-SAT` + Gaussian elimination over $\mathbb{F}_2$) that does **not** invoke Bulatov–Zhuk (2017/2020):

1. **Multi-Sorted Boolean Reduction (Theorem 1):** Pass to the core $\mathrm{graph}\; G = \mathrm{core}(\mathrm{graph}\; F)$ on $D' \subseteq D$ with all constants $\mathrm{cst}_{D'}$ added, and let $G_0 = G \setminus \mathrm{cst}_{D'}$ (each $f \in G_0$ still has $|\mathrm{im}(f)| = 2$). Construct the bijection graph on the 2-element codomains $\mathcal{B} = \{\mathrm{im}(f) : f \in G_0\}$ (edges given by $h|_{B_1} : B_1 \to B_2$ bijective for $h \in G_0$), with connected components $\mathcal{C}_1, \dots, \mathcal{C}_s$. Orienting each component yields a multi-sorted Boolean CSP $\mathcal{M}(G_0)$ on $s$ sorts $S_1, \dots, S_s \cong \{0,1\}$ with one relation $R \subseteq \prod_{r=1}^s \{0,1\}^{k_r}$, all constants $\{0\}, \{1\}$ on each sort, and negation $\neg_r$ on the subset $N_{\mathrm{neg}} \subseteq \{1,\dots,s\}$ of components containing an odd (swapping) cycle. Then $\mathrm{CSP}(\mathrm{graph}\; F) \equiv_p \mathrm{CSP}(\mathcal{M}(G_0))$. (If $G_0 = \emptyset$, $\mathrm{CSP}(\mathrm{graph}\; F) \in \mathsf{P}$ trivially.)

2. **Explicit `3-WNU` Dichotomy & Elementary Algorithm (Theorem 2):** $\mathrm{CSP}(\mathrm{graph}\; F)$ is in **$\mathsf{P}$** **if and only if** there exists a tuple of idempotent Boolean `3-WNU` operations
   $$\mathbf{w} = (w_1, \dots, w_s) \in \mathrm{Pol}\bigl(\mathcal{M}(G_0)\bigr), \qquad w_r \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\} \;\; \forall r \in \{1,\dots,s\}$$
   (note $r \in N_{\mathrm{neg}}$ forbids $\land_3, \lor_3$). Otherwise $\mathrm{CSP}(\mathrm{graph}\; F)$ is **`NP`-complete**.
   - **Tractability ($\Leftarrow$):** Flipping $0 \leftrightarrow 1$ on $\lor_3$-sorts partitions the sorts into `SL` ($\land_3$), `MAJ` ($\mathrm{maj}_3$), and `AFF` ($\mathrm{xor}_3$). Horn propagation on the `SL`-projections computes the unique minimum $x^*$ (which works for all constraints simultaneously via $q(a,b) = w(a,b,b) = (x_a \land x_b, y_b, z_a)$), and the residual at $x = x^*$ splits as a Cartesian product $R^{\mathrm{MAJ}} \times R^{\mathrm{AFF}}$ solved independently by `2-SAT` and Gaussian elimination over $\mathbb{F}_2$.
   - **Intractability ($\Rightarrow$):** By Lemma 2 (4-line non-self-dual $\implies \land/\lor$ argument, Post's lattice on $SD_2$ subclones, and the 5-step absorption construction), if every induced Boolean clone $\mathcal{C}_r$ on sort $S_r$ is strictly larger than the projection clone $I_2$, then $\mathrm{Pol}(\mathcal{M}(G_0))$ contains a Boolean `3-WNU` tuple $\mathbf{w} \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}^s$. Contrapositively, absence of such $\mathbf{w}$ yields a single sort $r^*$ with $\mathcal{C}_{r^*} = I_2$, so every polymorphism of the equivalent single-sorted structure $\mathcal{U}$ on $\bigsqcup_{r=1}^s S_r$ restricts on the 2-element sort $S_{r^*}$ to a projection. Hence `1-in-3 SAT` ($R_{1/3} \subseteq S_{r^*}^3$) is preserved by $\mathrm{Pol}(\mathcal{U})$ and pp-definable in $\mathcal{U}$ (Geiger 1968 / Bodnarchuk–Kaluzhnin–Kotov–Romov 1969), so $\mathrm{CSP}(\mathrm{graph}\; F)$ is **`NP`-complete** by Jeavons (1998, `th:jeavons` in `1011.4744`) + Schaefer (1978) (equivalently Bulatov–Jeavons–Krokhin 2005 Corollary 7.3 on the 2-element subalgebra $S_{r^*}$).

*Special-case check:* For $s = 1$, Theorem 2 recovers Richoux's homogeneous co-Boolean dichotomy (`1011.4744`, Theorem `th:dicho`) verbatim (since for $s=1$ with $G$ a core and constants, $\land_3/\lor_3$ on the single sort corresponds to $a \preceq b$ on the unique codomain $\{0,1\}$!).

*Scope caveat:* Uses classical foundations (`BJK05` Theorems 4.4 & 4.7 for core/constants, Post's lattice for $SD_2$ subclones, and Geiger 1968 / BKKR 1969 + Jeavons 1998 + Schaefer 1978 / `BJK05` Corollary 7.3 for hardness); the reduction, the $\forall r\,(\mathcal{C}_r \neq I_2) \implies$ `3-WNU` theorem, and the polynomial-time algorithm are completely self-contained. Co-ternary CSPs (`1011.4744` L595–601) are outside scope.

## Artifacts
- Proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/richoux-1011.4744-nonhom-coboolean-csp/PROOF.md) (`SHA-256: f5174a281258d8152c9c69ffdbfdba4aeb747ea9a7d58cf4b5d8b161df887ea0`)
- Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/richoux-1011.4744-nonhom-coboolean-csp/verify.py) (`SHA-256: a459ee61da42a6d88785131c103d23cd55c3e7812c9205f61e8b02d46718889f`)
- Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/richoux-1011.4744-nonhom-coboolean-csp/notes/probe-scout-4-2026-12-23.md)

## Dedup & Novelty Receipt (Gate 1 pre-screen)
- UTC start: `2026-12-23T15:13:36Z`
- `ls targets/*1011.4744* targets/*richoux*`: none.
- `grep -F "1011.4744" INDEX.md RESULTS.md`: none.
- `isitsolved_watch.py query --no-fail 1011.4744 richoux`: `{}`.
- `novelty_grep.py 1011.4744 richoux "co-Boolean" "co-ternary"`: 0 hits.
- `api.datacite.org/dois`: only `10.48550/arxiv.1011.4744` itself (`0` follow-ups).
- `search_web`: checked `"Florian Richoux" "co-Boolean" OR "co-ternary" OR "non-homogeneous" CSP dichotomy`, `"non-homogeneous" "co-Boolean" OR "co-ternary" "constraint satisfaction" OR "unary functions"`, `"Florian Richoux" "CSP" OR "constraint satisfaction" 2011..2026`, `"unary functions" "dichotomy" "co-Boolean" OR "graphs of unary functions" "CSP"` — no published dichotomy for non-homogeneous co-Boolean CSPs found.
- Not covered: full Semantic Scholar / citing-paper sweep of `1011.4744` and `Bulatov–Jeavons 2003` multi-sorted Boolean CSP papers (delegated to Gate 2 watcher).
