---
source: "arXiv:1411.3304v1 / Arch. Math. Logic 54(7-8) (2015), 769-783, 'On the complexity of finding falsifying assignments for Herbrand disjunctions', Section 6 Conclusions (Problem 1, label problem1, L920-931) & Section 2 Preliminaries (HCS definition, L159-191)"
status: reported
owner: attack-5
updated: 2026-11-30T08:56:30Z
identifiers:
  - "arXiv:1411.3304v1"
  - "DOI:10.1007/s00153-015-0439-6"
---

# Provability vs Polynomial Reducibility of Herbrand Consistency Search (`HCS`) for General Prenex Sentences

## Primary Source & Verbatim Statement

- **Primary source:** Pavel Pudlák, *On the complexity of finding falsifying assignments for Herbrand disjunctions*, [`arXiv:1411.3304v1`](https://arxiv.org/abs/1411.3304v1) (*Archive for Mathematical Logic* 54(7–8), 769–783, 2015; `DOI:10.1007/s00153-015-0439-6`), local TeX cache `tools/.arxiv_cache/eprint/1411.3304/hcon.tex`.
- **Definition (`hcon.tex`, §2 Preliminaries, L160–191):**
  For a consistent conjunction of prenex sentences $\Phi$, $Sk(\Phi)$ eliminates existential quantifiers via fresh Skolem function symbols (`L160–172`). Letting $\phi(x_1,\dots,x_k)$ be the quantifier-free matrix of $Sk(\Phi)$, the **Herbrand Consistency Search** problem $\mathrm{HCS}(\Phi)$ asks: given terms $\tau_{ij}$ ($i=1,\dots,n$; $j=1,\dots,k$) in the language of $\phi$, find a truth assignment to the atomic subformulas of $\bigwedge_{i=1}^n \phi(\tau_{i1},\dots,\tau_{ik})$ making the conjunction true (`L178–191`).
- **Verbatim open problem (`hcon.tex`, §6 Conclusions, `problem1`, L920–931):**
  > **Problem 1 (`problem1`).** Let $\Phi$ and $\Psi$ be consistent sentences in prenex forms. Suppose that $\Phi \vdash \Psi$. Is then $\mathrm{HCS}(\Psi)$ polynomially reducible to $\mathrm{HCS}(\Phi)$?
  >
  > We have only been able to solve the problem in two special cases: for universal sentences $\Psi$ and for existential sentences $\Psi$. If the answer is negative, then the concept of Herbrand consistency is not well-behaved. In such a case it would be better to compare the provability of $\Phi \to \Psi$ with the reducibility of $\mathrm{HCS}(\Psi)$ to $\mathrm{HCS}(\alpha)$ for all prenex sentences $\alpha$ derivable from $\Phi$.

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py`: 0 hits for `1411.3304`, `HCS(`, `Herbrand consistency`.
- `tools/isitsolved_watch.py query`: 0 relevant hits.
- **Citing-literature check (all 15 OpenCitations citers of `10.1007/s00153-015-0439-6` + recent 2026 preprints):**
  - **Pudlák (2017, `10.1017/bsl.2017.32` *BSL*)** & **Khaniki (2021, `10.1017/jsl.2021.99` *JSL*):** Study finitistic incompleteness / $P$-optimal proof systems; do not resolve `Problem 1` (`HCS(\Psi) \le_p HCS(\Phi)` for general prenex $\Phi \vdash \Psi$).
  - **Goldberg–Papadimitriou (`2017/2018`), Hollender (`2019/2021`), Filos-Ratsikas–Goldberg (`2018`), Göös–Hollender–Jain–Maystre (*FOCS 2022* / *TOCT 2024*), Buss–Fleming–Impagliazzo (*ITCS 2023*), Fleming–Grosser–Pitassi–Robere (*STOC 2024*), Ishizuka (`2024/2025`):** Use TFNP characterizations and separations; none resolve `Problem 1` for prenex $\Phi \vdash \Psi$.
  - **Buss–Pudlák (`arXiv:2607.19085`, *Herbrand Game Complexity*, 2026):** Studies structural complexity of Student–Teacher Herbrand trees for pure first-order valid formulas; does not settle polynomial reducibility of $\mathrm{HCS}(\Psi)$ to $\mathrm{HCS}(\Phi)$ under $\Phi \vdash \Psi$.

## Why It Matters for P vs NP

- Directly connects **first-order logical implication ($\Phi \vdash \Psi$)** to **polynomial-time reductions inside $\mathrm{TFNP}$** (`HCS` captures every $\mathrm{TFNP}$ problem via Theorem 1, `hcon.tex` L260–264).
- Resolving even the $\Pi_2$ ($\forall\exists$) or $\Pi_3$ ($\forall\exists\forall$) case either gives a new structural simulation technique translating Skolem functions across Herbrand disjunctions (beyond KPT's bounded-round Student–Teacher games) or separates syntactic provability from black-box/conditional $\mathrm{TFNP}$ reducibility (under $\mathrm{P} \ne \mathrm{NP}$ or oracle separations, as noted at `L249–252`).
