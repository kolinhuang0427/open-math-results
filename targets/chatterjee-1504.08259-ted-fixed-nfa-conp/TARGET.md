---
source: "Krishnendu Chatterjee, Thomas A. Henzinger, Rasmus Ibsen-Jensen, and Jan Otop, Edit Distance for Pushdown Automata, Logical Methods in Computer Science 13(3:23) (2017), pp. 1-23"
vor_url: "https://lmcs.episciences.org/3927/pdf"
license: "Diamond OA — CC BY-ND 4.0 (LMCS VoR PDF p. 23 colophon: http://creativecommons.org/licenses/by-nd/4.0/; pre-2018 LMCS CC-BY-ND author-retained copyright policy; arXiv:1504.08259v4 under arXiv.org perpetual, non-exclusive license 1.0)"
status: reported
owner: audit-4
updated: "2026-12-25T15:34:00Z"
identifiers:
  - "doi:10.23638/LMCS-13(3:23)2017"
  - "10.23638/LMCS-13(3:23)2017"
  - "arXiv:1504.08259v4"
  - "1504.08259"
  - "LMCS 13(3:23) 2017"
  - "Chatterjee"
  - "Henzinger"
  - "Ibsen-Jensen"
  - "Otop"
  - "Edit Distance for Pushdown Automata"
  - "Conjecture 3.9"
---

# Target: Fixed-NFA Binary-Threshold `TED(PDA, NFA)` (Chatterjee–Henzinger–Ibsen-Jensen–Otop 2017, Conjecture 3.9)

## Primary Source

- **Authors:** Krishnendu Chatterjee, Thomas A. Henzinger, Rasmus Ibsen-Jensen, and Jan Otop
- **Title:** *Edit Distance for Pushdown Automata*
- **Journal:** *Logical Methods in Computer Science*, Vol. 13(3:23) (2017), pp. 1–23 (extending the ICALP 2015 conference version, LNCS 9135, pp. 121–133)
- **Publication dates (VoR PDF, p. 1):** Submitted Mar. 24, 2016; Published Sep. 13, 2017
- **Identifiers:** DOI `10.23638/LMCS-13(3:23)2017`, arXiv `1504.08259v4` (v1 submitted Apr. 30, 2015)
- **Version of Record PDF:** `https://lmcs.episciences.org/3927/pdf`
- **Journal landing page:** `https://lmcs.episciences.org/3927`

## Verbatim Statement and Definitions from the Primary Source

From Section 2.1 (*Words, languages and automata*, pp. 4–6):

> **Pushdown automata.** A *(non-deterministic) pushdown automaton* (PDA) is a tuple $(\Sigma, \Gamma, Q, S, \delta, F)$, where $\Sigma$ is the input alphabet, $\Gamma$ is a finite stack alphabet, $Q$ is a finite set of states, $S \subseteq Q$ is a set of initial states, $\delta \subseteq Q \times \Sigma \times (\Gamma \cup \{\perp\}) \times Q \times \Gamma^*$ is a finite transition relation and $F \subseteq Q$ is a set of final (accepting) states. A PDA $(\Sigma, \Gamma, Q, S, \delta, F)$ is a *deterministic pushdown automaton* (DPDA) if $|S| = 1$ and $\delta$ is a function from $Q \times \Sigma \times (\Gamma \cup \{\perp\})$ to $Q \times \Gamma^*$. We denote the class of all PDA (resp., DPDA) by $\mathrm{PDA}$ (resp., $\mathrm{DPDA}$). We define the size of a PDA $\mathcal{A} = (\Sigma, \Gamma, Q, S, \delta, F)$, denoted by $|\mathcal{A}|$, as $|Q| + |\delta|$.
>
> **Runs of pushdown automata.** Given a PDA $\mathcal{A}$ and a word $w = w[1] \dots w[k]$ over $\Sigma$, a *run* $\pi$ of $\mathcal{A}$ on $w$ is a sequence of elements from $Q \times \Gamma^*$ of length $k + 1$ such that $\pi[0] \in S \times \{\epsilon\}$ and for every $i \in \{1, \dots, k\}$ either (1) $\pi[i - 1] = (q, \epsilon)$, $\pi[i] = (q', u')$ and $(q, w[i], \perp, q', u') \in \delta$, or (2) $\pi[i - 1] = (q, u a)$, $\pi[i] = (q', u u')$ and $(q, w[i], a, q', u') \in \delta$. A run $\pi$ of length $k + 1$ is *accepting* if $\pi[k] \in F \times \{\epsilon\}$, i.e., the automaton is in an accepting state and the stack is empty. The *language recognized (or accepted)* by $\mathcal{A}$, denoted $\mathcal{L}(\mathcal{A})$, is the set of words that have an accepting run.
>
> **Finite automata.** A *non-deterministic finite automaton* (NFA) is a pushdown automaton with empty stack alphabet. We will omit $\Gamma$ while referring to NFA, i.e., we will consider them as tuples $(\Sigma, Q, S, \delta, F)$. We denote the class of all NFA by $\mathrm{NFA}$. Analogously to $\mathrm{DPDA}$ we define *deterministic finite automata* ($\mathrm{DFA}$).
>
> **Edit distance between words.** Given two words $w_1, w_2$, the edit distance between $w_1, w_2$, denoted by $ed(w_1, w_2)$, is the minimal number of single letter operations: insertions, deletions, and substitutions, necessary to transform $w_1$ into $w_2$.
>
> **Edit distance between languages.** Let $\mathcal{L}_1, \mathcal{L}_2$ be languages. We define the edit distance from $\mathcal{L}_1$ to $\mathcal{L}_2$, denoted $ed(\mathcal{L}_1, \mathcal{L}_2)$, as $\sup_{w_1 \in \mathcal{L}_1} \inf_{w_2 \in \mathcal{L}_2} ed(w_1, w_2)$.

From Section 2.2 (*Problem statement*, Definition 2.1(1), p. 6):

> (1) The *threshold edit distance problem* from $\mathcal{C}_1$ to $\mathcal{C}_2$ (denoted $\mathrm{TED}(\mathcal{C}_1, \mathcal{C}_2)$): Given automata $\mathcal{A}_1 \in \mathcal{C}_1$, $\mathcal{A}_2 \in \mathcal{C}_2$ and an integer threshold $k \geqslant 0$, decide whether $ed(\mathcal{L}(\mathcal{A}_1), \mathcal{L}(\mathcal{A}_2)) \leqslant k$.

From Section 3.3 (*Parameterized complexity*, p. 11):

> **Proposition 1.** (1) There exist a threshold $t > 0$ and a DPDA $\mathcal{A}_P$ such that the variant of $\mathrm{TED}(\mathrm{DPDA}, \mathrm{DFA})$, in which the threshold is fixed to $t$ and DPDA is fixed to $\mathcal{A}_P$, is still $\mathrm{ExpTime}$-complete. (2) The variant of $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$, in which the threshold is given in unary and NFA is fixed, is in $\mathrm{PTime}$.
>
> Conjecture 3.9 completes the study of the parametrized complexity of TED.
>
> **Conjecture 3.9.** *The variant of $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$, in which the threshold is given in binary and NFA is fixed, is in $\mathrm{PTime}$.*

## Resolution Summary

- **Answer to Conjecture 3.9:** **FALSE unless $\mathrm{P} = \mathrm{NP}$** (the problem is **$\mathrm{coNP}$-hard**).
- **Strengthened results proved in [PROOF.md](PROOF.md):**
  1. **Theorem 1 ($\mathrm{PDA}$ to fixed $3$-state complete $\mathrm{DFA}$):** For the fixed $3$-state complete DFA (equivalently $2$-state NFA) $\mathcal{A}_{a^* b^*}$ over $\Sigma_2 = \{a, b\}$ recognizing $a^* b^*$, the fixed-target problem $\mathrm{TED}(\mathrm{PDA}, \mathcal{A}_{a^* b^*})$ with threshold $t$ given in binary is $\mathrm{coNP}$-hard (by polynomial-time many-one reduction from $\overline{\mathrm{Partition}}$ using an explicit $\epsilon$-free binary-counter PDA).
  2. **Theorem 2 ($\mathrm{DPDA}$ to fixed $4$-state complete $\mathrm{DFA}$):** Even when the source automaton is restricted to be a **deterministic** pushdown automaton ($\mathrm{DPDA}$, total transition function, $|S| = 1$, zero $\epsilon$-transitions, acceptance by final state and empty stack), for the fixed $4$-state complete DFA $\mathcal{A}_{\{0, 1\}^* a^* b^*}$ over $\Sigma_4 = \{0, 1, a, b\}$ recognizing $\{0, 1\}^* a^* b^*$, the fixed-target problem $\mathrm{TED}(\mathrm{DPDA}, \mathcal{A}_{\{0, 1\}^* a^* b^*})$ with threshold $t$ given in binary is already $\mathrm{coNP}$-hard.
- **Proof and verification:** Full self-contained proof in [PROOF.md](PROOF.md); exact pure-integer verification script in [verify.py](verify.py).

## Scope and Non-Claims

- This work refutes Conjecture 3.9 of Chatterjee–Henzinger–Ibsen-Jensen–Otop (2017) under the standard complexity assumption $\mathrm{P} \neq \mathrm{NP}$, proving $\mathrm{coNP}$-hardness even for a fixed $3$-state complete DFA target with PDA source (Theorem 1) and for a fixed $4$-state complete DFA target with DPDA source (Theorem 2), strictly matching the $\epsilon$-free, empty-stack-and-final-state PDA/DPDA semantics of Section 2.1.
- **Non-claims:**
  1. We do **not** prove an unconditional separation (such as $\mathrm{ExpTime}$-hardness), nor do we claim $\mathrm{P} \neq \mathrm{NP}$.
  2. We do **not** determine the exact upper complexity bound of the fixed-NFA, binary-threshold variant of $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$ between $\mathrm{coNP}$ and $\mathrm{ExpTime}$.
  3. We do **not** settle Conjecture 5.3 ($\mathrm{FED}(\mathrm{DFA}, \mathrm{DPDA})$ is $\mathrm{coNP}$-complete).
  4. This is a written complexity proof with exact finite-instance verification in [verify.py](verify.py), not peer review or a proof-assistant formalization.
