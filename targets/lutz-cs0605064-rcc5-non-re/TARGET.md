---
source: "Carsten Lutz and Frank Wolter, 'Modal Logics of Topological Relations', arXiv:cs/0605064v2 [cs.LO] (2006-06-22; Logical Methods in Computer Science 2(2), Paper 5, pp. 1–41, 2006, doi:10.2168/lmcs-2(2:5)2006), §1 (ll. 300–303), §6 (ll. 3240–3242), and §7 Conclusion (ll. 3297–3301)"
status: reported
owner: scout-1
updated: 2026-12-23T06:17:00Z
identifiers:
  - arXiv:cs/0605064v2
  - doi:10.2168/lmcs-2(2:5)2006
  - RCC5
  - L_RCC5(TOP)
  - L_RCC5(R^n, R^n_reg)
  - spatial modal logic
  - recursively enumerable
  - Pi1_1-hard
settlement: "NO (NOT RECURSIVELY ENUMERABLE; Pi^1_1-hard): For every n >= 1 and every class S of concrete RCC5-structures with {R^5(R^n, R^n_reg)} <= S <= {R^5(T, T_reg) : T in TOP}, the modal logic L_RCC5(S) (in particular L_RCC5(TOP) and L_RCC5(R^n, R^n_reg) for every n >= 1) is Pi^1_1-hard and hence not recursively enumerable (nor arithmetical), by a polynomial-size reduction from the Sigma^1_1-complete recurrent N x N domino tiling problem. This refutes the authors' conjecture that L_RCC5(TOP) and L_RCC5(R^n, R^n_reg) are r.e."
---

# Target: Recursive Enumerability of Full Concrete $\mathrm{RCC5}$ Modal Logics (`lutz-cs0605064-rcc5-non-re`)

## Primary-Source Statement (Verbatim)

Source: `arXiv:cs/0605064v2` `[cs.LO]` (`2006-06-22`, journal version *LMCS* 2(2:5), 2006, `doi:10.2168/lmcs-2(2:5)2006`; cached via `tools/arxiv_fetch.py eprint cs/0605064` as `lmcs.tex`, `4370` lines).

**§1 Introduction (ll. 300–303):**
> Finally, we establish the undecidability of a number of modal logics based on the \mn{RCC5} relations. The result is less general and, for example, does not cover the substructure case. Recursive enumerability of \mn{RCC5}-based logics is left as an open problem.

**§6 (ll. 3229–3242):**
> Concering the recursive enumerability of logics based on $\Lmc_\mn{RCC5}$, we only note that a counterpart of Theorem~\ref{repos1} is easily obtained using an analogous proof:
>
> **Theorem 27 (`repos5`).** *For $n>0$, $L_{\mn{RCC5}}(\mathcal{RS}) = L^\Ssf_{\mn{RCC5}}(\mathcal{TOP}) = L_{\mn{RCC5}}^{\mn{S}}(\Rbbm^{n},\Rbbm^{n}_{\mn{reg}})$ are recursively enumerable.*
>
> As already noted, the recursive enumerability of $\mn{RCC5}$ logics determined by full concrete \mn{RCC5}-structures is left as an open problem.

**§7 Conclusion (ll. 3297–3301):**
> Finally, it is an open problem whether $L_\mn{RCC5}(\mathcal{RS})$ and $L_\mn{RCC5}(\Rbbm^n,\Rbbm^n_\mn{reg})$ are recursively enumerable. Although we believe that they are r.e.\ (in contrast to their \mn{RCC8} counterparts), a proof is yet lacking.

*(Discrepancy note: in l. 3298 the authors wrote $L_{\mathrm{RCC5}}(\mathcal{RS})$ where the surrounding context and ll. 3233–3242 clearly mean $L_{\mathrm{RCC5}}(\mathcal{TOP})$, since Theorem 27 at ll. 3233–3238 already proves $L_{\mathrm{RCC5}}(\mathcal{RS}) = L^{\mathrm{S}}_{\mathrm{RCC5}}(\mathcal{TOP}) = L^{\mathrm{S}}_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ is r.e. We settle the full concrete logics $L_{\mathrm{RCC5}}(\mathcal{TOP})$ and $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ for every $n \ge 1$.)*

**Exact Definitions (§2 ll. 423–458, ll. 482–508; §6 ll. 2780–2792, ll. 2850–2879):**
For a topological space $\mathfrak{T} = (U, \mathbb{I})$ with closure $\mathbb{C}(s) = U \setminus \mathbb{I}(U \setminus s)$, let $\mathfrak{T}_{\mathrm{reg}}$ be the set of all non-empty regular closed subsets ($s \neq \varnothing$, $\mathbb{C}\mathbb{I}(s) = s$). (Per fn. 1 l. 448–450, non-empty regular open sets give an equivalent formulation.) The concrete $\mathrm{RCC5}$-structure $\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}})$ has domain $\mathfrak{T}_{\mathrm{reg}}$ and the five mutually exclusive, jointly exhaustive binary relations:
- $(s,t) \in \mathrm{dr}^{\mathfrak{T}} \iff \mathbb{I}(s) \cap \mathbb{I}(t) = \varnothing$,
- $(s,t) \in \mathrm{eq}^{\mathfrak{T}} \iff s = t$,
- $(s,t) \in \mathrm{pp}^{\mathfrak{T}} \iff s \subsetneq t$,
- $(s,t) \in \mathrm{ppi}^{\mathfrak{T}} \iff t \subsetneq s$,
- $(s,t) \in \mathrm{po}^{\mathfrak{T}} \iff \mathbb{I}(s) \cap \mathbb{I}(t) \neq \varnothing \wedge s \not\subseteq t \wedge t \not\subseteq s$.

The modal language $\mathcal{L}_{\mathrm{RCC5}}$ extends classical propositional logic with unary modalities $[\mathrm{dr}], [\mathrm{eq}], [\mathrm{pp}], [\mathrm{ppi}], [\mathrm{po}]$ (with duals $\langle r\rangle\varphi = \neg [r]\neg\varphi$). For a class $\mathcal{S}$ of concrete $\mathrm{RCC5}$-structures, $L_{\mathrm{RCC5}}(\mathcal{S})$ is the set of $\mathcal{L}_{\mathrm{RCC5}}$-formulas valid in all members of $\mathcal{S}$.

**Exact Question:** Are $L_{\mathrm{RCC5}}(\mathcal{TOP})$ and $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ (for $n \ge 1$) recursively enumerable?

## Settlement Summary

**NO — NOT RECURSIVELY ENUMERABLE ($\Pi^1_1$-hard).** For every $n \ge 1$ and every class $\mathcal{S}$ of concrete $\mathrm{RCC5}$-structures satisfying $\{\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})\} \subseteq \mathcal{S} \subseteq \{\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}}) \mid \mathfrak{T} \in \mathcal{TOP}\}$, $L_{\mathrm{RCC5}}(\mathcal{S})$ is **$\Pi^1_1$-hard** (hence not recursively enumerable, and not even arithmetical). In particular, both $L_{\mathrm{RCC5}}(\mathcal{TOP})$ and $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ (for all $n \ge 1$) are $\Pi^1_1$-hard and non-r.e., refuting the authors' belief at ll. 3300–3301. See [PROOF.md](PROOF.md) and [verify.py](verify.py).

*Scope note (non-claim):* We do not claim $\Pi^1_1$-completeness (quantification over arbitrary valuations into $\mathbb{R}^n_{\mathrm{reg}}$ is higher-order), and we make no claim contradicting Theorem 27 (r.e. of $L_{\mathrm{RCC5}}(\mathcal{RS})$).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-22T20:22Z`–`2026-12-22T20:26Z`.
- **Local repo:** `targets/` no collision (`0605064`/`rcc5`/`lutz`/`wolter`); `tools/isitsolved_watch.py query`: `0605064` -> `0`, `RCC5` -> `0`, `Wolter` -> `0`, `Lutz` -> only unrelated `IIS-C-4354`; `tools/novelty_grep.py`: `0` RCC5 hits.
- **arXiv:** `tools/arxiv_fetch.py abs cs/0605064` -> `cs/0605064v2` (2006-06-22, latest).
- **Citation & literature databases:**
  - **Semantic Scholar:** `ARXIV:cs/0605064` -> `30` citations (top 20 inspected: ML/decision trees, Li–Wang 2022 *Mereological Bimodal Logics*, Kontchakov et al. 2016, etc.; `0` hits on non-r.e./$\Pi^1_1$ of $L_{\mathrm{RCC5}}$).
  - **OpenCitations v2:** `doi:10.2168/lmcs-2(2:5)2006` -> `17` citations (top 11 journal/conference DOIs resolved via CrossRef, incl. Li–Wang 2022, Shapirovsky 2007, Kontchakov et al. 2010/2013, Nenchev 2011, Schwarzentruber 2014/2015, Bresolin et al. 2009 — `0` resolutions of full concrete $L_{\mathrm{RCC5}}$ r.e.).
  - **OpenAlex:** `W2953192726` (`c=45`, `2026: 7, 2025: 3`). `filter=cites:` `429` (cooldown until `~2026-12-23T04:40Z`).
  - **CrossRef:** `10.2168/lmcs-2(2:5)2006` & `10.25368/2022.142` (AiML 2004 prelim).
  - **DataCite / Zenodo / HAL / Figshare / HexagonMath / Palomar:** `DC: 0`, `ZN: 0`, `HAL: 0`, `FS: 0`, `HX: 0`, `Palomar: 0`.
  - **GitHub:** `GH_repos: 0`; `GH_issues: 3` (`facebookresearch/atlas-lean#48687` inspected: roadmap node solely for RCC8 undecidability + $\Pi^1_1$-hardness dependency, not RCC5 r.e.).
  - **`search_web`:** 5 queries covering `"L_RCC5"` / `"RCC5"` + `"recursively enumerable"` / `"Pi^1_1"` / `"Mereological Bimodal Logics"` (Li–Wang 2022 abstract verified: window modality mereology, unrelated) / Shapirovsky 2007 / 2024–2026 follow-ups -> `0` prior resolutions.
- **Honest residuals:** `OA filter=cites:` `429` until `~2026-12-23T04:40Z`; 2025–2026 ML/association-rule citations in `S2` (e.g. *Association rule mining*, *Beyond tabular data*) not read in full; paywalled VoRs (`10.1017/s175502032200003x` abstract read only).
