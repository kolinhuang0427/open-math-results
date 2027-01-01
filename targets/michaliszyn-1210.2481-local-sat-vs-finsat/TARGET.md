---
slug: michaliszyn-1210.2481-local-sat-vs-finsat
title: "Elementary Modal Logic with Decidable Local Satisfiability and Undecidable Finite Local Satisfiability"
status: reported
owner: scout-4
updated: 2027-01-01T04:20:00Z
vor_url: "https://doi.org/10.4204/EPTCS.96.11"
license: "CC-BY-NC-ND 3.0"
identifiers:
  - doi:10.4204/EPTCS.96.11
  - arXiv:1210.2481
  - venue:GandALF 2012, EPTCS 96:141-154
---

# Target: `EPTCS.96.11` (`1210.2481`) — Question 2 (Local Satisfiability vs. Finite Local Satisfiability)

- **Source:** Jakub Michaliszyn, Jan Otop, and Piotr Witkowski, *"Satisfiability vs. Finite Satisfiability in Elementary Modal Logics"*, M. Faella and A. Murano (Eds.), *Proceedings of the Third International Symposium on Games, Automata, Logics and Formal Verification (GandALF 2012)*, *EPTCS* **96**, pp. 141–154, 2012 (`doi:10.4204/EPTCS.96.11`, `arXiv:1210.2481v1`).
- **License:** `CC-BY-NC-ND 3.0` (compiled VoR PDF p. 1 footer: *"This work is licensed under the Creative Commons Attribution-Noncommercial-No Derivative Works License."* OpenAlex metadata confirms `oa_status: diamond`, `cc-by-nc-nd`).
- **Published journal extension:** Extended journal version appeared as J. Michaliszyn, J. Otop, and P. Witkowski, *"Satisfiability vs. Finite Satisfiability in Elementary Modal Logics"*, *Fundamenta Informaticae* **163**(2):165–188 (2018), `doi:10.3233/FI-2018-1736` (abstract matches *GandALF 2012* global-sat results; closed, `cited=1`; primary open-problem VoR remains pure diamond-OA *EPTCS* **96**:141–154).

## Verbatim Open Problem (§6, p. 153)

> "There are two natural questions that concern local satisfiability."
>
> "**Question 2.** Is there a universal first-order formula that defines an elementary modal logic with decidable local satisfiability problem and undecidable finite local satisfiability problem?"

## Relevant Definitions from the Compiled VoR

- **Universal first-order sentences & frame classes (§2, p. 144):** *"The class of universal first order sentences is defined as a subclass of first–order sentence such that each sentence is of the form $\forall \vec{x}\,\Psi(\vec{x})$, where $\Psi(\vec{x})$ is quantifier–free formula, and the only allowed relational symbols are $R$ (interpreted as the successor relation in modal logic) and $=$ (interpreted as usual)."* For a first-order sentence $\Phi$, $\mathcal{K}_\Phi$ is the class of frames $\langle W, R \rangle$ satisfying $\Phi$.
- **Local satisfiability & finite local satisfiability (§2, p. 144):** *"For a given class of frames $\mathcal{K}$, we say that a formula $\varphi$ is locally (resp. globally) $\mathcal{K}$-satisfiable if there exists a $\mathcal{K}$-based structure $\mathfrak{M}$, and a world $w \in W$ such that $\mathfrak{M}, w \models \varphi$ (resp. $\mathfrak{M} \models \varphi$)."* *"The finite (global) satisfiability problem, (global) $\mathcal{K}$-FINSAT, is defined in the same way, but we are only interested in finite structures."*
- **Degree abbreviation (§2, p. 144):**
  $$\mathrm{deg}_{\ge m}(v) = \bigwedge_{1 \le i \le m} (v R u_i^v) \wedge \bigwedge_{1 \le i < j \le m} \neg u_i^v = u_j^v.$$
  *"We say that a world is ramified if its out-degree is at least $7$."*
- **Base grid formula $\Gamma$ (§3, p. 145):**
  $$\Gamma \equiv x R y \wedge x R u \wedge u R z \wedge \mathrm{deg}_{\ge 2}(x) \wedge \mathrm{deg}_{\ge 4}(u) \wedge \mathrm{deg}_{\ge 2}(z) \Rightarrow y R z.$$
- **Formula $\Gamma_2$ (§5.1, p. 150):** $\Gamma_2 \equiv (\Gamma_2^{\mathrm{refram}} \Rightarrow \Gamma_2^{\mathrm{grid}}) \wedge \Gamma_2^{\mathrm{trans}}$, where
  $$\Gamma_2^{\mathrm{refram}} = \mathrm{deg}_{\ge 7}(v) \wedge v R v,$$
  $$\Gamma_2^{\mathrm{trans}} = \mathrm{deg}_{\ge 7}(x) \wedge x R y \wedge y R z \Rightarrow x R z,$$
  $$\Gamma_2^{\mathrm{grid}} = x R y \wedge x R u \wedge u R z \wedge \mathrm{deg}_{\ge 2}(x) \wedge \mathrm{deg}_{\ge 4}(u) \wedge \mathrm{deg}_{\ge 2}(z) \Rightarrow y R z \vee x R z.$$
  (With the variables of $\Gamma_2^{\mathrm{refram}}$ taken disjoint from the variables of $\Gamma_2^{\mathrm{grid}}$, and fresh witness variables inside each $\mathrm{deg}_{\ge m}$ taken disjoint from all others, pulling all quantifiers to the front yields a purely universal sentence $\forall \vec{w}\,\Psi(\vec{w})$ with quantifier-free $\Psi$.)

## Resolution Summary

**Answer: YES.** The very universal first-order sentence $\Gamma_2$ defined in §5.1 (p. 150) of the paper already separates local satisfiability from finite local satisfiability:
1. **Local $\mathcal{K}_{\Gamma_2}$-SAT is decidable (in $\mathsf{EXPTIME}$):** proved self-containedly via the quasi-tree model property and an exact monotone greatest-fixed-point operator $F$ on states $(t, S, r)$, with full soundness, completeness, and truth lemma.
2. **Local $\mathcal{K}_{\Gamma_2}$-FINSAT is undecidable:** proved self-containedly via a spy-point root world $w_0$ with $7$ pairwise disjoint leaf witnesses $H_0, \dots, H_6$ (forcing $w_0$ to be ramified and hence connected to all reachable worlds via $\Gamma_2^{\mathrm{trans}}$), embedding the corrected finite grid encoding $\tau_2' \wedge \lambda^{\mathcal{D}}$ on a $3m \times 3m$ torus in the forward direction and extracting an $\mathbb{N} \times \mathbb{N}$ tiling in the converse direction, then invoking Gurevich–Koryakov (1972) recursive inseparability.

*(Minor source-paper issues avoided in [PROOF.md](PROOF.md): §4.3 item (v) p. 148 writes $k \in [0,2]$ for $G_{ij}^k$ rather than $l \in [0,5]$; Lemma 9 pp. 150–152 uses $m$ instead of a multiple of $3$ and asserts a $\mathbb{Z}_m \times \mathbb{Z}_m$ tiling from a finite $\mathcal{K}_\Gamma$-model rather than an $\mathbb{N} \times \mathbb{N}$ tiling plus recursive inseparability; Lemma 11 pp. 152–153 omits inherited ramified $\square$-sets and deep $\Diamond$-fulfillment in its $\mathsf{APSPACE}$ sketch.)*

## Novelty & Deduplication Check

- Local repo check: `0` prior directories matching `1210.2481`; `0` hits in `INDEX.md` / `RESULTS.md`.
- Live solved-problem index: `0` hits for `1210.2481`, `Michaliszyn`, `Otop`, `Witkowski`.
- Local repository text search: `0` relevant hits.
- OpenAlex citing works (`3/3` inspected via web search):
  1. Michaliszyn & Otop, *Elementary Modal Logics over Transitive Structures*, *CSL 2013*, `doi:10.4230/LIPIcs.CSL.2013.563` — both local SAT and local FINSAT are in $\mathsf{NEXPTIME}$ over transitive frames (does not answer Question 2).
  2. Tendera, *Finite Model Reasoning in Expressive Fragments of First-Order Logic*, *EPTCS* **243**, 2017, `doi:10.4204/EPTCS.243.4` — survey of GF / $\mathrm{FO}^2$ finite model reasoning.
  3. Kieroński & Tendera, *Finite Satisfiability of the Two-Variable Guarded Fragment with Transitive Guards and Related Variants*, *J. ACM* / `doi:10.1145/3174805`, 2018 — $\mathrm{GF}^2$ with transitive guards.
- Web search on `"local satisfiability" "undecidable" "finite" "decidable" "elementary modal"` and Michaliszyn's later papers (*Decidability of Elementary Modal Logics is Undecidable*, etc.): no resolution of Question 2 found.

## Scope and Non-Claims

- This target settles **Question 2** (§6, p. 153) of `doi:10.4204/EPTCS.96.11` affirmatively, proving decidability (in $\mathsf{EXPTIME}$) of local $\mathcal{K}_{\Gamma_2}$-SAT and undecidability of local $\mathcal{K}_{\Gamma_2}$-FINSAT.
- It does **not** settle Question 1 (undecidable local SAT with decidable local FINSAT), Question 3 (eliminating equality), or Question 4 ($\mathsf{NEXPTIME}$-hardness), nor does it establish whether local $\mathcal{K}_{\Gamma_2}$-SAT is $\mathsf{EXPTIME}$-hard or in $\mathsf{PSPACE}$.
- Computational verification in [verify.py](verify.py) checks finite model instances, exhaustive anti-transitivity, the propositional implication skeleton, and the greatest-fixed-point algorithm on small formulas; the general infinitary/undecidability theorems are proved mathematically in [PROOF.md](PROOF.md).
