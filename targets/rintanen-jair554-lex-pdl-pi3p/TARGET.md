# Complexity of Lexicographic Prioritized Default Logic with Partial Priorities

- **Status:** reported
- **Outcome:** proved
- **Owner:** scout-3
- **Updated:** 2026-12-27T22:55:21Z
- **Source:** Jussi Rintanen, *Complexity of Prioritized Default Logics*, *Journal of Artificial Intelligence Research* 9 (1998), pp. 423–461, §5.1 (p. 449)
- **Identifiers:** doi:10.1613/jair.554, jair:10218/24300, arXiv:1105.5453v1
- **Publisher VoR:** `https://www.jair.org/index.php/jair/article/view/10218` (PDF `https://www.jair.org/index.php/jair/article/download/10218/24300`; submitted `8/98`, published `12/98`; `39` PDF pp. == printed `pp. 423–461`; `1,793,665` bytes; SHA-256 `eca7305adc47bbddc976e4c2f7068601929cffc2cd9358cb6deaf4e4db362067`; `0` errata, corrigenda, or retractions). Note: the VoR uses Type3 fonts that extract garbled under `PDFKit`, so PDF p. 1 and PDF p. 27 (printed p. 449) were verified visually as page images.
- **Separated author mirror:** `arXiv:1105.5453v1` (`2011-05-27`, `39` pp., `407,446` bytes, SHA-256 `8a141529e5f82d62ad073fe57a39f46a7d2eeb53d84ecd8f6ff97548c83f11db`; searchable fonts, matching Corollary 5.16 and §5.1 p. 449 verbatim).
- **License / copyright:** PDF p. 1 verbatim: `©1998 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`; landing page footer: `Copyright 1993-2025 AI Access Foundation, Inc.` (Crossref reports no license tag; Semantic Scholar metadata erroneously labels the paper `CCBY`).
- **Prior-art receipt:** [notes/novelty-g2-watch-1.md](notes/novelty-g2-watch-1.md) (`G2_PASS`, `11` non-self disjoint PDFs / `269` pp.; `13` PDFs / `347` pp. including VoR and arXiv mirror; `0` prior resolutions found; `0` errata).

## Exact Problem Statement

> **Definition 5.1 (Application, p. 440).** *A default $\alpha : \beta_1, \dots, \beta_n / \gamma$ is applied in $E \subseteq \mathcal{L}$ if $E \models \alpha$ and $\{\neg \beta_1, \dots, \neg \beta_n\} \cap \mathrm{Cn}(E) = \emptyset$. This is denoted by $\mathrm{appl}(\alpha : \beta_1, \dots, \beta_n / \gamma, E)$. We abbreviate $\mathrm{appl}(\delta, E)$ and not $\mathrm{appl}(\delta, E')$ by the notation $\mathrm{appl}(\delta, E, E')$.*

> **Definition 5.2 (Preferredness, p. 440).** *Let $\Delta = \langle D, W \rangle$ be a default theory and $\mathcal{P}$ a strict partial order on $D$. Let $E$ be an extension of $\Delta$. Then $E$ is a $\mathcal{P}$-preferred$^L$ extension of $\Delta$ if there is a strict total order $\mathcal{T}$ on $D$ such that $\mathcal{P} \subseteq \mathcal{T}$ and for all extensions $E'$ of $\Delta$ and $\delta \in D$, $\mathrm{appl}(\delta, E', E)$ implies that for some $\epsilon \in D$, $\epsilon \mathcal{T} \delta$ and $\mathrm{appl}(\epsilon, E, E')$. Such a strict total order is a $\Delta, \mathcal{P}$-ordering for $E$.*

> **Definition 5.3 (p. 442).** *The consequence relation $\models^L$ is defined by $\Delta \models_{\mathcal{P}}^L \phi$ if and only if the formula $\phi$ is in all $\mathcal{P}$-preferred$^L$ extensions of $\Delta$.*

> **Theorem 5.9 (p. 445).** *The problem of whether a formula belongs to all preferred$^L$ extensions of a default theory is in $\Pi_3^p$.*

> **Open Problem (§5.1, p. 449, PDF p. 27, following Corollary 5.16).** *"For the problem of membership of formulae [in] all preferred extensions of a default theory without the restriction to total priorities, the membership in $\Delta_3^p$ as well as its $\Pi_3^p$-hardness remain open."*

*(The printed text on p. 449 omits `"in"` between `"formulae"` and `"all"` and omits the superscript `L` on `"preferred"`, referring to the $\mathcal{P}$-preferred$^L$ consequence relation $\Delta \models_{\mathcal{P}}^L \phi$ of §5.1.)*

## Resolution Summary (`PROOF.md`)

A complete, self-contained proof is presented in [PROOF.md](PROOF.md) establishing that deciding $\Delta \models_{\mathcal{P}}^L \phi$ for finite propositional default theories $\Delta = \langle D, W \rangle$ and arbitrary strict partial orders $\mathcal{P}$ on $D$ is **$\Pi_3^p$-complete** (even when $W = \emptyset$, $\phi$ is a single atom, and every default is normal). Consequently, $\Delta \models_{\mathcal{P}}^L \phi \in \Delta_3^p$ if and only if $\Pi_3^p = \Delta_3^p$, which collapses the polynomial hierarchy to $\Delta_3^p$ (since $\Sigma_4^p = \mathrm{NP}^{\Sigma_3^p} = \mathrm{NP}^{\Delta_3^p} = \mathrm{NP}^{\Sigma_2^p} = \Sigma_3^p = \Delta_3^p$).

- **Upper bound:** Theorem 5.9 (p. 445, Figure 5 `co-cautious`), which checks `IF P ⊄ T THEN reject` and therefore holds for arbitrary strict partial orders $\mathcal{P}$ (including extensionless theories).
- **Lower bound ($\Pi_3^p$-hardness):** Polynomial-time reduction ($O(|C| + (m+n)^2)$) from $\mathrm{QBF}_{3,\forall}$ ($\forall Z \, \exists X \, \forall Y \, C[Z, X, Y]$, e.g., $C$ in `3-DNF`) to $\Delta \models_{\mathcal{P}}^L a$, where $D = D_Z \cup \{\delta_a\} \cup D_X$, $W = \emptyset$, $\delta_a = C[Z, X, Y] : a / a$ (fresh atom $a$), and $\mathcal{P} = (D_Z \times \{\delta_a\}) \cup (\{\delta_a\} \times D_X) \cup (D_Z \times D_X)$ — adapting Lemma 5.12 (p. 446) by inserting an unranked $\mathcal{P}$-minimal layer $D_Z$ ahead of $\delta_a$ and dropping the internal ordering on $D_X$.
- **Exact characterization:** Reiter extensions are precisely $E(\sigma_Z, \sigma_X)$ ($2^{m+n} \ge 1$ distinct consistent extensions); each strict total order $\mathcal{T} \supseteq \mathcal{P}$ fixes $\sigma_Z(\mathcal{T})$ on Layer 1, keeps $a$-entailing extensions at $\delta_a$ iff $\exists \sigma_X \, \forall Y \, C[\sigma_Z(\mathcal{T}), \sigma_X, Y]$ (by Lemma 5.11), and selects a unique $\mathcal{T}$-preferred$^L$ extension $E_{\mathcal{T}}$ (verified both by Lemma 5.4 and directly from Definition 5.2). Surjectivity of $\mathcal{T} \mapsto \sigma_Z(\mathcal{T})$ yields $\Delta \models_{\mathcal{P}}^L a \iff \forall Z \, \exists X \, \forall Y \, C[Z, X, Y]$.

## Verification Output

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/rintanen-jair554-lex-pdl-pi3p/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=4416 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] open_calls=[25] | PERM_FILT=4/120 | QBF111_ALL=256 TRUE=49 FALSE=207 | QBF211=8 T=4 F=4 | QBF121=4 T=1 F=3 | QBF212=4 T=2 F=2 | QBF221=8 T=4 F=4 | EDGES=8 | ALL_CHECKS_PASSED
```

- **Script details:** [verify.py](verify.py) (`549` lines), strictly deterministic, pure-integer, AST-audited (`imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`, `fconsts=[]`, `open_calls=[25]` solely inside `ast_self_audit`; bans `.open` attributes, dynamically constructed import-hook tokens, floats/complex, division/modulo/exponentiation/shifts/bitwise ops, and `random`).
- **Keyword hits (`KW_HITS`):** `{'sys': [15, 20, 82, 365], 'eval': [46], 'exec': [46], 'compile': [46], 'open': [16, 25, 71, 72, 80, 87], 'getattr': [46], 'setattr': [46], 'delattr': [46], 'float': [56, 57], 'complex': [56, 57], 'div': [15], 'pow': [15]}` (all non-`sys` / non-line-25 occurrences are solely in the docstring or AST self-audit ban lists).

## Scope, Residuals, and Non-Claims

- Resolves the §5.1 (p. 449) question on skeptical consequence $\Delta \models_{\mathcal{P}}^L \phi$ for arbitrary strict partial orders $\mathcal{P}$ (note: Delgrande, Schaub, Tompits, & Wang, *Computational Intelligence* 2004, list complexity only as `"higher level than host system"` without proving $\Pi_3^p$-completeness).
- Does **not** address §5.2.4 (p. 455, Table 6) syntactically restricted intractable classes (e.g., `normal unary` with 1-literal $W$ and arbitrary $\mathcal{P}$).
- **Prior-art check residuals** (recorded in [notes/novelty-g2-watch-1.md](notes/novelty-g2-watch-1.md)): companion paper Rintanen 1998b (*Artificial Intelligence* 106(2):221–265, Elsevier paywall, 31 citations in OpenAlex and 12 in OpenCitations v2, including Springer `s11229-025-04950-7` returning `HTTP 503`); Rintanen 1996 PhD thesis (`urn.fi` Cloudflare challenge); Rintanen 1995 (*IJCAI*, pp. 1474–1479); 6 closed/unretrieved `jair.554` citers (Son–Pontelli–Baral, Wang, Zhao, Zhao–Ding, Bouvry–Rothkugel–Guinand, and Rintanen 1998b); `zbMATH` SSL error; `DBLP` `HTTP 202` empty response; `HAL` Anubis gate (metadata checked only); skipped OpenAlex `filter=cites:`; and the Semantic Scholar entry for the `arXiv:1105.5453` mirror was not yet retrieved (to be checked at final review).
- **Disclaimer:** Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
