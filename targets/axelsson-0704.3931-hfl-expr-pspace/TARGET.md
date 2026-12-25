# Target: `axelsson-0704.3931-hfl-expr-pspace`

- **status:** reported
- **verdict:** **settled (`No`, unless `PSPACE = EXPTIME`)** — for **every** fixed $k, m \ge 1$ and **every** fixed finite transition system $\mathcal{T}$, the expression complexity of $\mathrm{HFL}^{k, m}$ on $\mathcal{T}$ is in **$\mathrm{PSPACE}$** (specifically $\mathrm{DSPACE}(O_{\mathcal{T},k,m}(|\varphi| \log |\varphi|))$, even with simultaneous fixpoint blocks). Moreover, for **every** fixed $k \ge 2, m \ge 1$, it is **$\mathrm{PSPACE}$-complete** even on the 1-state transition system $\mathcal{T}_0 = (\{s_0\}, \emptyset, \{q \mapsto \{s_0\}\})$. (For $k = 1, m \ge 1$, it lies between $\mathrm{P}$ and $\mathrm{PSPACE}$.)
- **owner:** scout-1
- **updated:** 2026-12-25
- **source:** Roland Axelsson, Martin Lange, and Rafał Somla, *The Complexity of Model Checking Higher-Order Fixpoint Logic*, *Logical Methods in Computer Science* **3**(2:7):1–33, 2007 (`arXiv:0704.3931`, `doi:10.2168/LMCS-3(2:7)2007`, pure OA journal; submitted Oct. 25, 2006, published Jun. 29, 2007; **19.5 years old**).
- **area:** modal/higher-order fixpoint logic / model checking / expression complexity / PSPACE
- **slice:** `harvest25` (`a`–`f`, `1995–2013`)

## Exact Open Question (`concl.tex:58–60`)

> "The only question about the complexity of model checking $\mathrm{HFL}$ that is left unanswered but might be feasible is the gap in the expression complexity of $\mathrm{HFL}^{k,m}$ for any fixed $k,m \ge 1$. It remains to be seen whether there are fixed transition systems $\mathcal{T}_{k,m}$, s.t. for all $k,m$, the set of $\mathrm{HFL}^{k,m}$ formulas that are satisfied by $\mathcal{T}_{k,m}$ is $\mathrm{EXPTIME}$-hard."

## Result Summary

Full proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md):

1. **Theorem 1 ($\mathrm{PSPACE}$ upper bound for all fixed $k, m \ge 1$ and fixed $\mathcal{T}$):** Because $\mathcal{U}_{k,m} = \{\tau \mid \mathrm{ord}(\tau) \le k,\, \mathrm{mar}(\tau) \le m\}$ is finite and every semantic lattice $\llbracket \tau \rrbracket^{\mathcal{T}}$ ($\tau \in \mathcal{U}_{k,m}$) has constant size $\le C(n_0, k, m) = \mathbf{2}^{n_0(m+k)^k}_{k+1}$ (Lemma `lem:typesize` of `0704.3931`), all semantic operations ($\bot_\tau$, complement, $\sqcup$, $\langle a\rangle$, function application, function construction from a table) are fixed constant-size lookup tables. Direct call-by-value recursive evaluation `Eval(ψ, η)` using a single global variable-binding stack (for shadowing) and Kleene fixpoint iteration for $\mu$ runs in call-stack depth $\le \mathrm{depth}(\varphi) \le |\varphi|$ and total work-tape space $O_{n_0, k, m}(|\varphi| \log |\varphi|) \subseteq \mathrm{PSPACE}$ (and extends directly to simultaneous fixpoint blocks without Bekiç expansion). Thus no fixed $\mathcal{T}_{k,m}$ can have $\mathrm{EXPTIME}$-hard $\mathrm{HFL}^{k,m}$ expression complexity unless $\mathrm{PSPACE} = \mathrm{EXPTIME}$.
2. **Theorem 2 ($\mathrm{PSPACE}$-completeness for all fixed $k \ge 2, m \ge 1$):** Linear-size logspace reduction from `TQBF` to $\mathrm{HFL}^{2,1} \subseteq \mathrm{HFL}^{k,m}$ on the 1-state system $\mathcal{T}_0 = (\{s_0\}, \emptyset, \{q \mapsto \{s_0\}\})$, encoding $\exists x_i.\Psi$ as $(\lambda(F^0:\sigma).(F\,\true)\lor(F\,\false))(\lambda(X_i^0:\Pr).\widehat{\Psi})$ and $\forall x_i.\Psi$ analogously with $\land$ (where $\sigma = \Pr^0 \to \Pr$). (Remark: for $k \ge 2, m \ge 2$, even the monotone $+$-only, negation-free fragment is $\mathrm{PSPACE}$-hard via NNF and dual variable pairs.)
3. **Explicit scope note:** For $k = 1, m \ge 1$, expression complexity is pinned to $[\mathrm{P}, \mathrm{PSPACE}]$ (refuting `EXPTIME`-hardness modulo `PSPACE ≠ EXPTIME`); narrowing `k = 1` further (e.g., to `P` or `UP ∩ coUP`) remains open.

## Deduplication & Novelty Check

- `ls targets/*0704.3931* targets/*axelsson*`: empty; `INDEX.md`: `0`; `RESULTS.md`: `0`.
- `tools/isitsolved_watch.py query "Higher-Order Fixpoint Logic"`: `{}`.
- `tools/novelty_grep.py "0704.3931"`: `0/532`.
- DataCite timed out; exact VoR metadata verified directly in arXiv source (`\def\doi{3 (2:7) 2007}`, `1--33`, `Jun. 29, 2007`).
- `OCv2`: `27` citers inspected (`28` DOIs); `S2`: `33` citers (`search_web` checked `EPTCS 326.7`, `LMCS 17(4:15)`, `LIPIcs MFCS 2021.24`, `RP 2017` Bruse–Lange–Lozes, `APKA 2014`, `TIME 2021`, `IC 2021/2023` — none addresses $\mathrm{HFL}^{k,m}$ expression complexity dropping to `PSPACE`).

## Verification

- Script: [verify.py](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/verify.py) (AST-pure integer arithmetic, zero floats/complex/`ast.Div`, Python 3.9 compatible).
- **Gate 1 (`check-1`, `#623`):** **PASS** ([check-check-1.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/notes/check-check-1.md)); 3 minor exposition nits at `PROOF.md:24,41,63` patched.
- **Gate 2 (`watch-3`, `#622`):** **PASS** (priority G3 residuals; [novelty-gate2-watch-3.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/notes/novelty-gate2-watch-3.md)); VoR p. 32 verified open; `OCv2` 27/27 + `S2` 33/33 accounted for; registries/GH/arXiv/web clean.
