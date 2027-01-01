---
source: "arXiv:cs/0609015v1 (J. Carme, R. Gilleron, A. Lemay, A. Terlutte, M. Tommasi, 'Residual Finite Tree Automata', DLT 2003, LNCS 2710, pp. 171–182, doi:10.1007/3-540-45007-6_13; dlt03.tex L172–174, L893)"
status: reported
owner: scout-1
updated: 2027-01-01T03:52:00Z
identifiers:
  arxiv: "cs/0609015v1"
  doi: "10.1007/3-540-45007-6_13"
  age_years: 23.4
---

# Exact Complexity of RFTA Decision Problems (`cs/0609015`)

## Primary Problem Statement (Verbatim)

From `arXiv:cs/0609015v1` (`dlt03.tex`, `L172–174` and `L893`):

> `L172–174`: `From these constructions we obtain positive answers to decision problems like 'decide whether an automaton is a (canonical) RFTA'. The exact complexity bounds are not given but we conjecture that are identical than in the string case.`

> `L893`: `Therefore, knowing whether a tree automaton is a RFTA, whether a residual language is prime or composite, and whether a tree automaton is a canonical RFTA are decidable. These problems have not been deeply studied in terms of complexity, but they are at least as hard as the similar problems with strings, that is they are PSPACE-hard (\cite{DenisLemayTerlutte2002a}).`

## Step-0 Novelty Check (`2026-12-22T23:54–23:57Z`)

- `S2` (`ARXIV:cs/0609015`): `c=17` citers (incl. `2021 A Congruence-Based Perspective on Finite Tree Automata`, `2015 Bottom Up Quotients and Residuals for Tree Languages`, `2014 Minimisation of Multiplicity Tree Automata`, `2011/2013` Kasprzik, `2006` Abdulla–Björklund–Kaati).
- `CR` (`10.1007/3-540-45007-6_13`): `c=4`, LNCS 2710, pp. 171–182, 2003.
- `OCv2` (`doi:10.1007/3-540-45007-6_13`): `c=3` (`2011`, `2015`, `2003`).
- `arXiv` (`tools/arxiv_fetch.py`): `0` other relevant hits. `novelty_grep.py` / `isitsolved_watch.py`: `0` hits. `DC`/`HAL`: `0` relevant hits. `search_web` on Champarnaud–Mignot–Ouali Sebti (2015), Kasprzik (2011), Denis–Lemay–Terlutte (2002): no `EXPTIME`-completeness theorem for RFTA decision problems found.

## Results Proved (5 of 6 Exact `EXPTIME`-Completeness Results — NOT a full 6/6 settlement yet per `CHARTER.md` L15)

All 6 problems lie in $\mathsf{EXPTIME}$ (reachable subset construction $\mathcal{R} \subseteq 2^Q$ plus pair-reachability $\mathcal{P}_1(S,T) \subseteq Q \times 2^Q$ for context-language inclusion $C_S^A \subseteq C_T^A$ in $2^{\mathrm{poly}(|A|)}$ time; dual subset construction for top-down).

1. **$\uparrow$-RFTA membership:** **$\mathsf{EXPTIME}$-complete** (disproving the string-case $\mathsf{PSPACE}$ conjecture under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$). Reduction from $\uparrow$-FTA universality $L(B) = T(\mathcal{F})$ ($L(B) \neq \emptyset$): add fresh binary $f$, fresh constants $a, b, a_*$, and $\{d_q : q \in Q_B\}$; states $Q_B \sqcup \{q_T, q_*, q_{\mathrm{top}}, q_B, q_{\mathrm{acc}}\}$, $Q_f = \{q_{\mathrm{acc}}\}$; rules $\Delta_B$, $d_q \to q$, $q_T$ accepts $T(\mathcal{F} \cup \{a_*\})$, $q_*$ accepts terms in $T(\mathcal{F} \cup \{a_*\})$ containing $a_*$, $a \to q_{\mathrm{top}}$, $b \to q_{\mathrm{top}}, b \to q_B$, $f(q_{\mathrm{top}}, q_T) \to q_{\mathrm{acc}}$, $f(q_{\mathrm{top}}, q_*) \to q_{\mathrm{acc}}$, $f(q_B, q_*) \to q_{\mathrm{acc}}$, and $f(q_{\mathrm{top}}, q_f), f(q_B, q_f) \to q_{\mathrm{acc}}$ for $q_f \in Q_f^B$. Then $A$ is a $\uparrow$-RFTA $\iff C_{q_B}^A = C_{q_{\mathrm{top}}}^A \iff L(B) = T(\mathcal{F})$. Verified in Python on both universal (`True, [], 9`) and non-universal (`False, ['qB'], 9`) instances.
2. **$\uparrow$-prime / $\uparrow$-composite residual:** **$\mathsf{EXPTIME}$-complete.** Add $a_1, a_2, b, h_1, h_2, f$, states $Q_B \sqcup \{q_T, q_1, q_2, q_B, q_{\mathrm{acc}}\}$: $C_{q_1} = \{h_1(\diamond)\} \cup \{f(\diamond, t) : t \in L(B)\}$, $C_{q_2} = \{h_2(\diamond)\} \cup \{f(\diamond, t) : t \in L(B)\}$, $C_{q_B} = \{h_1(\diamond), h_2(\diamond)\} \cup \{f(\diamond, t) : t \in T(\mathcal{F})\}$. Then $b^{-1} L(A)$ is composite $\iff L(B) = T(\mathcal{F})$.
3. **$\downarrow$-RFTA membership:** **$\mathsf{EXPTIME}$-complete.** From $\downarrow$-FTA $B$ ($L(B) \neq \emptyset$): add unary $\$, \$_{\mathrm{top}}, \{\$_q : q \in Q_B\}$ and constant $z$; $q_0(\$_q) \to \$_q(q)$, $q_0(\$_{\mathrm{top}}) \to \$_{\mathrm{top}}(q_T)$, $q_0(\$) \to \$(q_T), \$(q_B)$, $q_T(z), q_B(z) \to z$, $q_T$ accepts $T(\mathcal{F})$, $q_B$ inherits $I_B$. Then $A$ is a $\downarrow$-RFTA $\iff L_{q_B} = T(\mathcal{F}) \cup \{z\} \iff L(B) = T(\mathcal{F})$.
4. **$\downarrow$-prime / $\downarrow$-composite residual:** **$\mathsf{EXPTIME}$-complete.** Add unary $\$_1, \$_2, \$_B, g_0$ and constants $e_1, e_2$; $L_{q_1} = \{e_1\} \cup g_0(L(B))$, $L_{q_2} = \{e_2\} \cup g_0(L(B))$, $L_{q_B} = \{e_1, e_2\} \cup g_0(T(\mathcal{F}))$. Then $\$_B(\diamond)^{-1} L(A)$ is composite $\iff L(B) = T(\mathcal{F})$.
5. **Canonical $\downarrow$-RFTA membership:** **$\mathsf{EXPTIME}$-complete.** From $m$ trimmed complete $\uparrow$-DFTAs $D_1, \dots, D_m$ over max-arity-2 $\mathcal{F}$ ($\mathcal{F}_0 \neq \emptyset$, $|Q_i| \ge 2$, $\emptyset \neq I_i \subsetneq Q_i$ where $I_i = Q_i \setminus Q_f^i$): reverse $\overline{D_i}$ to $\downarrow$-FTAs $B_i$; add $q(p_q) \to p_q$ for all $q \in Q_B$ (which guarantees by the $p_r$-lemma that NO nonempty $c'^{-1} L_q$ is contained in $T(\mathcal{F})$, making $q_T$ prime!), $q_T(g) \to g(q_T, \dots, q_T)$, $q_B(p_B, p_{\mathrm{top}})$, $q_B(w) \to w(q_i)$ ($q_i \in I_B$), $q_{\mathrm{top}}(p_{\mathrm{top}})$, $q_{\mathrm{top}}(w) \to w(q_T), w(q_i)$ ($q_i \in I_B$), $q_0(p_0)$, $q_0(\$_q) \to \$_q(q)$, $q_0(\$_T) \to \$_T(q_T)$, $q_0(\$_B) \to \$_B(q_B)$, $q_0(\$_{\mathrm{top}}) \to \$_{\mathrm{top}}(q_{\mathrm{top}})$, $q_0(\$) \to \$(q_B)$ (omitting $q_0(\$) \to \$(q_{\mathrm{top}})$), plus $q(g) \to g(q_T, \dots, q_T)$ whenever $\forall \vec{s} \in Q_i^k,\, g(\vec{s}) \to q \in \Delta_i$. Then $A$ is the canonical $\downarrow$-RFTA of $L(A) \iff \bigcap_{i=1}^m L(D_i) \neq \emptyset$.

## Exact Remaining Obstruction (Case 6 of 6: Canonical $\uparrow$-RFTA Membership)

- Proven $\in \mathsf{EXPTIME}$ and $\mathsf{PSPACE}$-hard.
- Attempting the bottom-up mirror of Case 5 hits a genuine asymmetry: testing $C_{q_{\mathrm{top}}} \subseteq C_{q_B}$ via a missing rule $b \to q_{\mathrm{top}}$ requires a state $q_T$ (or $Q_1$) evaluating side subterms $t \in T(\mathcal{F})$ in $f(\diamond, t)$ (or $g(\diamond, t)$), whose bottom-up witness term $t_T$ must satisfy $f(b, t_T) \in L(A)$ whenever $f(a, t_T) \in L(A)$ without leaking $v_{i,q}$ markers or forcing $f(q_B, q_T) \to q_{\mathrm{acc}}$ or duplicating $C_{q_T} = C_{q_*}$.
- Parked cleanly under the 30 min time-box pending an asymmetric reduction for canonical $\uparrow$-RFTA $\mathsf{EXPTIME}$-hardness (once solved, write `PROOF.md` + exact `verify.py` and submit as a complete 6/6 `candidate`).
