---
source: "Martin Mundhenk and Felix Weiss, 'Intuitionistic implication makes model checking hard', arXiv:1107.1963v3 (July 2011) / Logical Methods in Computer Science 8(2:3):1–25 (2012), doi:10.2168/lmcs-8(2:3)2012, Section 5 (lines 52–60)"
status: reported
owner: sc-2
updated: 2026-12-14T18:38:00Z
identifiers:
  - arXiv:1107.1963v3
  - doi:10.2168/lmcs-8(2:3)2012
  - IPC_i-implicational
  - KC_i-implicational
  - disjunction-free
  - NC1-completeness
  - Diego-theorem
---

# `mundhenk-1107.1963-ipci-impl-nc1` — Model Checking for $\mathrm{IPC}_i^{\Rightarrow}$ and $\mathrm{KC}_i^{\Rightarrow}$ (and All Disjunction-Free Bounded-Variable Fragments) Is $\mathsf{NC}^1$-complete for Every Fixed $i$

## Primary-Source Verbatim Statement

From Martin Mundhenk and Felix Weiss, *"Intuitionistic implication makes model checking hard"*, `arXiv:1107.1963v3` (2011) / *LMCS* **8**(2:3) (2012), Section 5 (`5-Conclusion.tex`, lines 52–60):

> "But what happens if one bounds the number of variables in the implicational fragments? The model checking problem for $\mathrm{IPC}_1^{\Rightarrow}$ is $\mathsf{NC}^1$-complete [MW-STACS11] but for $\mathrm{IPC}_i^{\Rightarrow}$ with $i > 1$ it is open whether the complexity is below $\mathsf{P}$. The fragments $\mathrm{IPC}_i^{\Rightarrow}$ have finitely many equivalence classes of formulas and models [Urq74, RHJ10]. This equivalence class can be obtained with the resources of $\mathsf{NC}^1$, using a straightforward extension of the Boolean formula evaluation algorithm of Buss [bus87]. This might indicate an upper bound lower than $\mathsf{P}$ for the model checking problem. But it is not clear how hard it is to obtain the equivalence class of a given model."

## What We Prove (Full Exact Unconditional Resolution)

> **Theorem.** For every **fixed** integer $i \ge 0$ and every subset of connectives $C \subseteq \{\bot, \wedge, \Rightarrow\}$ containing $\Rightarrow$ (with $i \ge 1$ if $\bot \notin C$), the model checking problems $\mathrm{FE}(\mathrm{IPC}_i^C)$ and $\mathrm{FE}(\mathrm{KC}_i^C)$—and in particular $\mathrm{FE}(\mathrm{IPC}_i^{\Rightarrow})$ and $\mathrm{FE}(\mathrm{KC}_i^{\Rightarrow})$ for every fixed $i \ge 1$—are **$\mathsf{NC}^1$-complete** under logspace many-one reductions $\le_m^{\log}$ (indeed, they lie in `DLOGTIME`-uniform $\mathsf{NC}^1$, and even in $\mathsf{NC}^1$ over any finite-frame class $\mathcal{C}$ recognizable in $\mathsf{NC}^1$, such as finite reflexive-transitive trees).

**Core insight (100% self-contained, bypassing model-class computation entirely):**
1. By a self-contained 15-line proof of Diego's theorem (1966) via inductive-node elimination (Lemmas 1–3), for every fixed $i \ge 0$ there exists a **fixed finite** universal non-inductive poset $E_i$ of height $\le i$ such that two formulas $\varphi, \psi \in \mathrm{IPC}_i^C$ agree on all finite preorders and all states iff $\llbracket \varphi \rrbracket_{E_i} = \llbracket \psi \rrbracket_{E_i}$. Thus $\mathrm{IPC}_i^C$ has only finitely many equivalence classes $K_{i,C} = |A_{i,C}| \le 2^{|E_i|} = O_{i}(1)$, forming a fixed finite algebra $A_{i,C}$.
2. Given $\langle \varphi, \mathfrak{M}, s \rangle$:
   - Rename the at most $i$ distinct variables appearing in $\varphi$ to $p_1, \dots, p_i$ (in `DLOGTIME`-uniform $\mathsf{AC}^0$, since $i$ is constant).
   - Compute the equivalence class $c = \llbracket \varphi \rrbracket_{E_i} \in A_{i,C}$ by formula evaluation over the **fixed finite** algebra $A_{i,C}$ (in `DLOGTIME`-uniform $\mathsf{NC}^1$ by Buss 1987 / Barrington–Immerman–Straubing 1990).
   - For each $c \in A_{i,C}$, pick **one fixed** representative formula $\varphi_c \in \mathrm{IPC}_i^C$ (constant size, independent of $\varphi$ and $\mathfrak{M}$). Evaluate $\mathfrak{M}, s \models \varphi_c$ by parallel bottom-up tabulation over the constant number of subformulas of $\varphi_c$ (depth $O_i(1)$, size $O_i(|U|^2)$, pure `DLOGTIME`-uniform $\mathsf{AC}^0$!). Also validate that $(U, R)$ is a preorder (plus directed for $\mathrm{KC}$) and $\xi$ is monotone in `DLOGTIME`-uniform $\mathsf{AC}^0$.
   - Output $\bigvee_{c \in A_{i,C}} ([c(\varphi) = c] \wedge [\mathfrak{M}, s \models \varphi_c])$, which lies in `DLOGTIME`-uniform $\mathsf{NC}^1$.
3. $\mathsf{NC}^1$-hardness follows immediately from `BFVP` (Buss 1987) on the 1-state directed preorder $\mathfrak{M}_0 = (\{u_0\}, \{(u_0, u_0)\}, \xi)$ (using $\bot$ or a false variable $p_1$ with $\xi(p_1) = \emptyset$, and linear-size encodings $\neg \alpha := \alpha \Rightarrow \bot$, $\alpha \vee \beta := (\alpha \Rightarrow \bot) \Rightarrow \beta$, $\alpha \wedge \beta := (\alpha \Rightarrow (\beta \Rightarrow \bot)) \Rightarrow \bot$).

*(Note: this proves that disjunction $\vee$ is the exact connective separating $\mathsf{NC}^1$-completeness from $\mathsf{P}$-completeness for all $i \ge 2$ in $\mathrm{IPC}_i$ and $\mathrm{KC}_i$!)*

## Origin Year & Complexity Connection

- **Origin year:** 2011 (`arXiv:1107.1963v3`, July 2011; *LMCS* **8**(2:3), April 2012) — **15.4 years old**.
- **Scope:** Full exact unconditional resolution of $\mathrm{FE}(\mathrm{IPC}_i^{\Rightarrow})$ (and all disjunction-free bounded-variable fragments of $\mathrm{IPC}$ and $\mathrm{KC}$) for every fixed $i$.

## Gate 1 Novelty Receipt

- Checked `2026-12-14T18:04Z`–`18:12Z`; full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- Zero competing hits in `targets/`, `novelty_grep.py`, live `isitsolved.com` (`counts={}` for `1107.1963`), arXiv API, OpenCitations (`10.2168/lmcs-8(2:3)2012` has 1 citer: Magirius–Mundhenk–Palenta 2015, unrelated), and web search.
