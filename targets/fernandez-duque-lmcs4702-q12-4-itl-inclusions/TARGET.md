---
status: reported
owner: audit-4
updated: "2026-12-25T19:33:00Z"
source: "David Fernández-Duque, 'The intuitionistic temporal logic of dynamical systems', Logical Methods in Computer Science 14(3:3) (2018), pp. 1–35 (Submitted: Apr. 24, 2017; Published: Jul. 20, 2018)"
vor_url: "https://lmcs.episciences.org/4702"
license: "CC BY 4.0 — verbatim on VoR PDF p. 35 colophon: 'This work is licensed under the Creative Commons Attribution License. To view a copy of this license, visit https://creativecommons.org/licenses/by/4.0/'"
identifiers:
  doi: "10.23638/LMCS-14(3:3)2018"
  arxiv: "1611.06929v7"
---

# Resolution of Question 12.4: Inclusions Between $\mathrm{ITL}^e$, $\mathrm{ITL}^r$, and $\mathrm{ITL}^m$

## Problem Statement

Following David Fernández-Duque (*Logical Methods in Computer Science* 14(3:3) 2018, pp. 1–35, Sections 2–4 and 11–12):

- **Languages (§3, pp. 6, 11):** Over a countably infinite set $\mathbb{P}$ of propositional variables, the full intuitionistic temporal language $\mathcal{L}^\mathrm{I}$ is given by
  $$\phi, \psi ::= \bot \mid p \mid \phi \land \psi \mid \phi \lor \psi \mid \phi \Rightarrow \psi \mid \circ \phi \mid \diamond \phi \mid \Box \phi \mid \exists \phi \mid \forall \phi,$$
  with $\sim \phi := (\phi \Rightarrow \bot)$ and $\phi \Leftrightarrow \psi := (\phi \Rightarrow \psi) \land (\psi \Rightarrow \phi)$. The main fragment is $\mathcal{L}^\mathrm{I}_\diamond := \mathcal{L}^\mathrm{I} \upharpoonright \{\circ, \diamond, \forall\}$ (noting $\exists \phi \equiv \sim \forall \sim \phi$ over all dynamical systems by Lemma 3.7, p. 8).
- **Dynamical topological models (Definition 3.1, p. 7):** A *dynamical (topological) system* is a triple $X = (|X|, \mathcal{T}_X, f_X)$ where $(|X|, \mathcal{T}_X)$ is a topological space and $f_X : |X| \to |X|$ is continuous. A *valuation* $\llbracket \cdot \rrbracket^X : \mathcal{L}^\mathrm{I} \to \mathcal{T}_X$ maps each propositional variable to an open set and satisfies:
  $$\llbracket \bot \rrbracket = \emptyset, \quad \llbracket \phi \land \psi \rrbracket = \llbracket \phi \rrbracket \cap \llbracket \psi \rrbracket, \quad \llbracket \phi \lor \psi \rrbracket = \llbracket \phi \rrbracket \cup \llbracket \psi \rrbracket, \quad \llbracket \phi \Rightarrow \psi \rrbracket = \big((|X| \setminus \llbracket \phi \rrbracket) \cup \llbracket \psi \rrbracket\big)^\circ,$$
  $$\llbracket \circ \phi \rrbracket = f_X^{-1}\llbracket \phi \rrbracket, \quad \llbracket \diamond \phi \rrbracket = \bigcup_{n < \omega} f_X^{-n}\llbracket \phi \rrbracket, \quad \llbracket \Box \phi \rrbracket = \left(\bigcap_{n < \omega} f_X^{-n}\llbracket \phi \rrbracket\right)^\circ,$$
  $$\llbracket \exists \phi \rrbracket = |X| \text{ if } \llbracket \phi \rrbracket \neq \emptyset \text{ (else } \emptyset\text{)}, \qquad \llbracket \forall \phi \rrbracket = |X| \text{ if } \llbracket \phi \rrbracket = |X| \text{ (else } \emptyset\text{)}.$$
  A formula $\phi$ is *valid* on $X$ ($X \models \phi$) if $\llbracket \phi \rrbracket^X = |X|$ for every valuation on $X$, and valid on a class $\Omega$ of dynamical systems if $X \models \phi$ for all $X \in \Omega$ (Definition 3.3, p. 7).
- **Classes of dynamical systems and their logics (pp. 6, 10, 27–33):**
  - **Expanding frames / Alexandroff systems ($\mathrm{ITL}^e$, $\mathrm{ITL}^e_\diamond$):** Dynamical systems whose underlying space is an Alexandroff space (arbitrary intersections of open sets are open; equivalently, the down-set topology $\mathcal{D}_\preceq$ of a preorder with a monotone map $f_X$, Definition 2.3 & Lemma 2.5, p. 6; §4, p. 10).
  - **Poincaré recurrent systems ($\mathrm{ITL}^r$, $\mathrm{ITL}^r_\diamond$):** Dynamical systems in which every nonempty open set $U \subseteq |X|$ contains a *recurrent point*, i.e., some $x \in U$ and $n > 0$ with $f_X^n(x) \in U$ (§11.2, p. 30).
  - **Minimal systems ($\mathrm{ITL}^m$, $\mathrm{ITL}^m_\diamond$):** Dynamical systems containing no proper nonempty closed $f_X$-invariant subset — equivalently, in which every forward orbit $\{f_X^n(x) : n < \omega\}$ is dense in $|X|$ (Definition 11.1 & Proposition 11.3, pp. 27–28).

In Section 12 (*Concluding Remarks*, p. 32), immediately after summarizing all inclusions among the logics depicted in Figure 9 (p. 33), Fernández-Duque states:

> *"Only the following questions are left open by this analysis:*
>
> ***Question 12.4.** Do the inclusions $\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$ or $\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$ hold?*
>
> *Other than Question 12.4, Figure 9 is complete (in the sense that all inclusions are shown), and remains complete if we replace the logics by the respective $\mathcal{L}^\mathrm{I}_\diamond$ fragments."*

## Resolution

Both parts of Question 12.4 are settled completely — and with opposite answers — in both the full language $\mathcal{L}^\mathrm{I}$ and its $\mathcal{L}^\mathrm{I}_\diamond$ fragment, completing Figure 9 (p. 33):

1. **$\mathrm{ITL}^e \subseteq \mathrm{ITL}^r$: NO** (and **$\mathrm{ITL}^e_\diamond \subseteq \mathrm{ITL}^r_\diamond$: NO**).
   The Alexandroff-valid formula $\varphi_{3.6} := \forall(\sim p \lor \diamond p) \Rightarrow (\sim \diamond p \lor \diamond p) \in \mathrm{ITL}^e_\diamond \subseteq \mathrm{ITL}^e$ (Example 3.6, p. 8) is falsified on an explicit countable metric dynamical system $(X, f_X)$ in $\mathbb{R}^2$ consisting of a fixed point $(0, 0)$ approached by periodic cycles of growing lengths $2k$ ($k \ge 1$). Every point of $X$ is periodic (and $f_X$ is even a probability-preserving homeomorphism), so $(X, f_X)$ is Poincaré recurrent, yet $(0, 0) \notin \llbracket \varphi_{3.6} \rrbracket^X$.
2. **$\mathrm{ITL}^e \subseteq \mathrm{ITL}^m$: YES** (and **$\mathrm{ITL}^e_\diamond \subseteq \mathrm{ITL}^m_\diamond$: YES**; moreover both inclusions are strict since $\exists p \Rightarrow \diamond p \in \mathrm{ITL}^m_\diamond \setminus \mathrm{ITL}^e_\diamond$).
   We prove that on every minimal dynamical model $X$, $\Box$ satisfies the exact local fixed-point law $\llbracket \Box \alpha \rrbracket^X = \llbracket \alpha \rrbracket^X \cap f_X^{-1}\llbracket \Box \alpha \rrbracket^X$, and whenever $\llbracket \Box \alpha \rrbracket^X \neq \emptyset$ it equals the raw intersection $\bigcap_{n < \omega} f_X^{-n}\llbracket \alpha \rrbracket^X$ and is dense in $|X|$. Consequently, the finite $\Sigma$-quasimodel construction $Q = X/\Sigma$ (Sections 7–10) extends verbatim to $\Box$, and contains a unique maximal-type leaf moment $m_{\max}$ that is universally reachable in $Q$. Unwinding $Q$ over the countable set $|A|$ of paths ultimately following a fixed witness loop $L$ at $m_{\max}$ with the coordinatewise down-set (Alexandroff) topology gives an Alexandroff dynamical model $A$ falsifying the same formula $\varphi \in \mathcal{L}^\mathrm{I}$ — because the leaf collapse $v_r \preceq_Q m_{\max} \implies v_r = m_{\max}$ forces every defect-revoking path to merge into the target path at $m_{\max}$ and simultaneously realize all $\diamond$ and $\Box$ obligations.

## Files

- [PROOF.md](PROOF.md) — Complete, self-contained proof of both parts of Question 12.4 in both $\mathcal{L}^\mathrm{I}$ and $\mathcal{L}^\mathrm{I}_\diamond$.
- [verify.py](verify.py) — Pure-integer computational verifier checking: exact integer-scaled geometry, isolation, periodicity, and $2$-Lipschitz continuity of $(X, f_X)$ for $1 \le k \le 30$; exhaustive validity of $\varphi_{3.6}$ on all finite Alexandroff dynamical models up to $3$ worlds; the Minimal $\Box$-Fixed-Point and Density lemmas on Figure 7 ($\mathfrak{m}$) and all finite minimal Alexandroff models up to $3$ worlds; and the explicit $m_{\max}$-leaf unwinding construction on a concrete $3$-world irrational-rotation quasimodel (contrasted against Example 5.6's non-minimal quasimodel).

## Scope and Non-Claims

- This target resolves **Question 12.4** (p. 32) in full for both $\mathcal{L}^\mathrm{I}$ and $\mathcal{L}^\mathrm{I}_\diamond$ ($\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$, $\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$, $\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$, $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$), completing Figure 9 (p. 33).
- **Non-claims:** We do *not* claim to resolve Questions 12.1 (axiomatization of $\mathrm{ITL}^c$), 12.2 (exact complexity of $\mathrm{ITL}^c_\diamond$), 12.3 (tractable variants), 12.5 (decidability/complexity of the unknown entries of Table 2, such as $\mathrm{ITL}^r$ or $\mathrm{ITL}^h$), or 12.6 (decidability of Kremer's $\mathrm{ITL}^c_\Box$). Nor do we claim that every minimal countermodel can be replaced by a *finite* Alexandroff countermodel (our unwinding $A$ is a countable Alexandroff dynamical model).
