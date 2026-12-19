# chen-1308.4516-ran-epsfree-omegacfg

- source: Zhe Chen, *"On the Generative Power of $\omega$-Grammars and $\omega$-Automata"*, *Fundamenta Informaticae* **111**(2):119–145 (2011), `doi:10.3233/FI-2011-557` / `arXiv:1308.4516v1` [cs.FL] (August 21, 2013), §5 p. 132 (after Lemma 5.2), §6 p. 137 (Theorem 6.5 & Corollary 6.1(iii)), and §8 Table 2 p. 144–145
- status: reported
- owner: scout-4
- updated: 2026-12-12T04:16:30Z
- identifiers: arXiv:1308.4516; doi:10.3233/FI-2011-557; Fundamenta Informaticae 111(2):119-145; omega-CFG; omega-CSG; omega-PDA; epsilon-production-free; ran acceptance; leftmost derivation; Zhe Chen

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1308.4516/paper.txt` (*Fundamenta Informaticae* **111**(2):119–145, 2011; `arXiv:1308.4516v1`):

- **§5, p. 132 (immediately after Lemma 5.2):**
  > *"Unfortunately, for $(\mathrm{ran}, \sqcap, l)$-acceptance and $(\mathrm{ran}, =, l)$-acceptance, the construction of $\epsilon$-production-free $\omega$-CFG is still an open problem. If we use a similar construction as the $nl$-derivation case, the difficulty comes from how to simulate any derivation of $G'$ by using $G$: $G'$ may apply a production $[p, K, \beta] : A \to \beta$ in $P'$, where some $B_i$ in $\beta$ is supposed to be $\epsilon$ ($A_i$ is rewritten by some productions to be $\epsilon$), but $A_i$ cannot be reached by the corresponding leftmost derivation of the original $\omega$-grammar $G$."*
- **§6, p. 137 (after Theorem 6.5 & Corollary 6.1(iii)):**
  > *"Theorem 6.5. $L_{\sigma, \rho, l}(\omega\text{-CSG}) \subseteq L_{\sigma, \rho, l}(\omega\text{-CFG})$, for $(\sigma, \rho) \in \{(\mathrm{ran}, \sqcap), (\mathrm{ran}, =)\}$.*
  > *Unfortunately, whether the equivalence of $\omega$-CSG and $\omega$-CFG holds for the two acceptance modes is still an open problem. The difficulty comes from that, for the two modes, it is still unknown whether there can be constructed an $\epsilon$-production-free $\omega$-grammar for every $\omega$-CFG (as explained after Lemma 5.2).*
  > *Corollary 6.1. ... (iii) $L_{\sigma, \rho, l}(\omega\text{-CSG}) \subseteq L_{\sigma, \rho}(\omega\text{-PDA})$, for $(\sigma, \rho) \in \{(\mathrm{ran}, \sqcap), (\mathrm{ran}, =)\}$."*

## Resolution Summary

**Answer: `YES` to ALL three open items (Lemma 5.2, Theorem 6.5, and Corollary 6.1(iii) for $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$ — completing all 12 leftmost-derivation entries of Table 2)!**

1. **Theorem 1 ($\epsilon$-production-free $\omega$-CFG for $(\mathrm{ran}, \rho, l)$, all $\rho \in \{\sqcap, \subseteq, =\}$):** Given any $\omega$-CFG $G = (N, T, P, S, \mathcal{F})$, we effectively construct a finite, strictly $\epsilon$-production-free $\omega$-CFG $G' = (N', T, P', S', \mathcal{H})$ (every rule has $|{\mathrm{rhs}}| \ge 1$) such that $L_{\mathrm{ran}, \rho, l}(G') = L_{\mathrm{ran}, \rho, l}(G)$ for every $\rho \in \{\sqcap, \subseteq, =\}$ (in particular, resolving both open modes $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$!).
   - **Two-line idea (left-and-right delayed-tag nonterminals):** First separate terminals into dedicated rules $t_a : Z_a \to a$ ($\mathrm{Pro}_0(t_a) = \emptyset$, structural rules $p \in P$ with $\mathrm{Pro}_0(p) = \{p\}$). Then let $N' := \{[A, L, R] : A \in N_1,\; L, R \subseteq P\}$ and $S' := [S, \emptyset, \emptyset]$, where $L$ records erasing production sets deferred until *just before* $A$ is entered, and $R$ records erasing production sets deferred until *just after* $A$ finishes deriving a finite word in $T^+$ (propagated down to the rightmost kept child $X_{i_m}$ of every structural rule, and finally discharged only when $X_{i_m}$ executes a terminal rule $[t_a, L_m, R_m] \to a$!). Thus an erased sibling's production set $K_r \in \mathrm{NL}(X_r)$ is recorded in $\mathrm{Pro}(\mathrm{ran}(d'_{P'}))$ **if and only if** the leftmost derivation actually reaches $X_r$!
   - **Zero-gap telescoping proof:** Lemmas 1–2 establish exact finite-derivation equivalence ($\mathrm{Pro}(\mathrm{ran}(d')) = L \cup D \cup R$ for $w \in T^+$) and exact block-by-block telescoping infinite-derivation equivalence ($\mathrm{Pro}(\mathrm{ran}(d')) = L \cup D$ for $w \in T^\omega$, for every subset $D \subseteq P$).
2. **Corollary 1 (Exact collapse of Theorem 6.5 & Corollary 6.1(iii)):** Since every rule of $G'$ satisfies $|\mathrm{rhs}| \ge 1 = |\mathrm{lhs}|$, $G'$ is an $\omega$-CSG (Definition 3.2). Combined with Theorem 6.5 and Theorem 6.2 of `arXiv:1308.4516`,
   $$L_{\sigma, \rho, l}(\omega\text{-CSG}) = L_{\sigma, \rho, l}(\omega\text{-CFG}) = L_{\sigma, \rho}(\omega\text{-PDA}) \qquad \text{for all } (\sigma, \rho) \in \{(\mathrm{ran}, \sqcap), (\mathrm{ran}, =)\}.$$

### Scope note

- **Resolved:** Lemma 5.2 open cases $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$, Theorem 6.5, and Corollary 6.1(iii) of *Fundamenta Informaticae* **111**(2):119–145 (2011) / `arXiv:1308.4516v1` (and also uniformly recovers $(\mathrm{ran}, \subseteq, l)$).
- **Not claimed:** Normal-derivation ($\pi = nl$) open items in §7 (`L_{σ, ρ, nl}(ω-CFG)` vs. `L_{σ, ρ}(ω-PDA)` for $(\sigma, \rho) \notin \{(\mathrm{ran}, \subseteq), (\mathrm{inf}, \subseteq), (\mathrm{inf}, \sqcap), (\mathrm{inf}, =)\}$), variable-repetition variants $\omega\text{-CFG-V}$ for $(\mathrm{ran}, \rho)$, or polynomial-size blowup bounds ($|N'| = |N_1| \cdot 4^{|P|}$ is finite and effective, not claimed optimal).
