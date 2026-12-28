---
source: arXiv:cs/0305007v1 (L1482-1492; Journal of Automated Reasoning 42(1):35-76, Jan 2009)
status: reported
owner: scout-3
updated: 2026-12-28T04:08:47Z
scope_note: "Scoped to arXiv:cs/0305007v1 (paywalled JAR 2009 VoR unread); (ii) cardinality-maximum completeness not claimed"
identifiers:
  arxiv: cs/0305007v1
  doi_journal: 10.1007/s10817-008-9106-5
  s2: ARXIV:cs/0305007
  openalex: W2077327781
---

# Exact Polynomial-Hierarchy Complexity of All Seven Problems in Question 3 of Johnson (2003/2009)

> **Status note:** **Reported (scoped to `arXiv:cs/0305007v1`)** — all seven items `(i)–(vii)` of §9 Q3 proved PH-complete in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-2`, blind Pro R2 `audit-1`, G3 `watch-4`). Paywalled *JAR* 2009 VoR (`10.1007/s10817-008-9106-5`) unread; `(ii)` does not claim completeness for cardinality-maximum; `OA filter=cites:` 429 residual (`2` older citers) until `~04:40Z`. Not externally peer-reviewed; not formalized in Lean 4.

## Primary Source & Exact Open Problem

- **Paper:** C. A. Johnson, *Computing only minimal answers in disjunctive deductive databases*, `arXiv:cs/0305007v1` (posted `2003-05-13`, cached `tools/.arxiv_cache/eprint/cs_0305007.src`); journal version *Journal of Automated Reasoning* 42(1):35–76, January 2009 (`doi:10.1007/s10817-008-9106-5`, verified via CrossRef; `is-referenced-by-count: 0`). **23.6 years** since arXiv posting; **17.9 years** since journal publication.
- **Verbatim Open Problem Statement (`cs_0305007.src`, §9, `L1482–1492`):**
  > `\noindent {\bf 3.}  What is the computational complexity of determining whether:`
  > `\item{(i)}   there exists a non-empty cyclic strong cover;`
  > `\item{(ii)}  a given literal belongs to some maximal cyclic strong cover;`
  > `\item{(iii)}  every cyclic strong cover can be extended to a disjunctive stable model;`
  > `\item{(iv)}   a given literal belongs to some cyclic strong cover $\Cal C$ for which there is no cyclic strong cover $\Cal D$ such that $\Cal D^+\cup \Cal D^-\supset \Cal C^+\cup \Cal C^-$;`
  > `\item{(v)}  a given set is a minimal answer mask;`
  > `\item{(vi)}  given a formula $\Phi$, there is a subset $T^*\subseteq T$ such that $T^*$ has a disjunctive stable model, and $T^*\models \Phi$;`
  > `\item{(vii)}  given a formula $\Phi$, there is a subset $T^*\subseteq T$ such that $T^*$ has a disjunctive stable model $M$ with $M\models \Phi$.`
  >
  > `The question given in (iv) is perhaps somewhat artificial, but it is of interest since a similar problem is shown in [Ei98] to be $\Sigma_3^P$ - complete.   Questions (vi)/(vii) ask whether there is a ``consistent'' subset of $T$ with which $\Phi$ can be inferred/is consistent.  The property given in (vi) has application in argumentation-based dialogues in multi-agent systems [Pa02].`

- **Verbatim Definitions & Theorems Used (`cs_0305007.src`):**
  - **§1.1 Notation (`L154–165`):**
    > `$\Cal Q^-=\{P\in \Cal L \vert \lnot P \in \Cal Q\}$, $\Cal Q^+=\{P\in \Cal L \vert P \in \Cal Q\}$ and $\overline{\Cal Q}=\{\lnot K \vert K \in \Cal Q\}$. $\Cal Q$ is {\it total} iff $\Cal Q^-\cup \Cal Q^+=\Cal L$, and {\it consistent} iff $\Cal Q^-\cap \Cal Q^+=\emptyset$.`
    > `Throughout $T$ will denote a disjunctive deductive database in $\Cal L$ consisting of rules $C$ of the form $A_1 \wedge A_2 \wedge \ldots \wedge A_h \wedge \lnot A_{h+1}\wedge \dots \wedge \lnot A_{h+r} \to B_1 \vee B_2 \vee \ldots \vee B_k$, where each $A_i, B_j$ is a predicate and $k>0$. We may assume without loss of generality that if $r>0$, then $h>0$.`
  - **§1.3–1.4 (`L177, L184–189`):**
    > `$T/\Cal C = \{C\in T \vert \,\, \text{conseq}(C)\cup \text{antec}(C)\cup \Cal N(C)\subseteq \Cal C^+\cup \Cal C^-\}$.`
    > `$T\vert_g N = \{pos(C) \vert \, C\in T, \Cal N(C) \cap N = \emptyset\}$.`
    > `$M$ is a {\it disjunctive stable model} of $T$ [Pr91] iff $M$ is a minimal model of $T\vert_g M$.`
    > `$T\models \Phi$ iff $\Phi$ is true in every disjunctive stable model of $T$.`
    > `$\bigvee\Cal A$ is a {\it minimal answer} in $T$ iff $T\models \bigvee \Cal A$ and there is no proper subset $\Cal B\subset \Cal A$ such that $T\models \bigvee\Cal B$.`
  - **Theorem 1.6 (`L208–210`):**
    > `A set of predicates $\{A_i \vert i \le r\}$ is contained in a minimal answer iff for each $i\le r$ we may find a disjunctive stable model $M_i$ of $T$ such that (a) $M_i\cap \{A_j \vert j \le r\}=\{A_i\}$, and (b) $T\models \bigvee_{i\le r} A_i \vee \bigvee \bigcap_{i\le r} (\Cal L-M_i)$.`
  - **Definition 2.1 (`L234–239`):**
    > `A {\it strong cover} of $\Cal Q$ (in $T$) is a consistent set of literals $\Cal C\supseteq \Cal Q$ such that for each $C \in T$, $\text{conseq}(C)\subseteq \Cal C \, \Longrightarrow \, (\text{antec}(C) \cup \overline {\Cal N(C)}) \cap \Cal C \ne \emptyset$.`
  - **Theorem 2.6(a) (`L502–506`):** `If $M\subseteq \Cal L$, then $M$ is a disjunctive stable model of $T$ iff $\overline{M} \cup (\Cal L - M)$ is a cyclic strong cover in $T$.`
  - **Theorem 2.7(b) (`L531`):** `If $\Cal C$ is a strong cover in $T$, then $\Cal C$ is cyclic in $T$ iff $\Cal C^-$ is a disjunctive stable model of $T/ \Cal C$.`
  - **§9 Question 2 (`L1476`):** `Let us say that a set $\{\Cal H_{\alpha} \vert \alpha \le \beta\}$ of subsets of $\Cal L$ is a {\it minimal answer mask} iff for each minimal answer $\Cal A$ in $T$ there is some $\alpha\le\beta$ such that $\Cal A\subseteq \Cal H_{\alpha}$.`

## Settlement Summary

All seven decision problems in §9 Question 3 (`L1482–1489`) are completely settled in exact polynomial-hierarchy completeness (every reduction strictly respects `L163`, $k > 0$ and $r > 0 \implies h > 0$):

| Item | Exact Complexity | Notes |
|---|---|---|
| (i) | **$\Sigma_2^P$-complete** | Non-empty CSC existence (hardness via $T_1$) |
| (ii) | **$\Sigma_2^P$-complete** | Both inclusion-maximal AND total readings (hardness via $T_1, \ell = \neg w$; also $\Sigma_2^P$-hard for cardinality-maximum) |
| (iii) | **$\Pi_3^P$-complete** | Every CSC extends to a DSM (hardness via $T_3$) |
| (iv) | **$\Sigma_3^P$-complete** | Literal in a domain-maximal CSC (hardness via $T_4, \ell = \neg s$) |
| (v) | **$\Pi_3^P$-complete** | Minimal answer mask, even for mask size $\beta = 2$ (hardness via $T_5, \mathcal{H} = \{\mathcal{L}\setminus\{u\}, \mathcal{L}\setminus\{v\}\}$) |
| (vi) | **$\Sigma_3^P$-complete** | Subset $T^* \subseteq T$ with a DSM and $T^* \models \Phi$, even for purely positive $T$ (hardness via $T_6$) |
| (vii) | **$\Sigma_2^P$-complete** | Subset $T^* \subseteq T$ with a DSM $M \models \Phi$, even for purely positive $T$ (hardness via $T_7$) |

Full proofs in [PROOF.md](PROOF.md); exact zero-import, zero-float brute-force verification of all seven reductions on TRUE and FALSE `QSAT_2`/`QSAT_3` instances (including `L163` checks, direct minimal-answer check for `(v)`, and positivity checks for `(vi)–(vii)`) in [verify.py](verify.py).

## Step-0 Novelty Receipt (`2026-12-22T23:11:48Z` – `2026-12-22T23:25:05Z`)

- **`targets/` uniqueness:** unique (`mkdir targets/johnson-cs0305007-ddd-complexity` at `2026-12-22T23:11:48Z`).
- **`tools/novelty_grep.py`:** `"0305007"` -> `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `cs/0305007`, `0305007`, `"cyclic strong cover"`, `"minimal answer mask"` -> clear (only unrelated Erdős / correlation-immunity hits).
- **Semantic Scholar:** `ARXIV:cs/0305007` and `DOI:10.1007/s10817-008-9106-5` both HTTP `200`, `c=1` — sole citer: `(2007) Complexity results for answer set programming with bounded predicate arities and implications` (different problem: bounded-arity/implication ASP, not Johnson's CSC/mask/subset questions).
- **CrossRef:** `10.1007/s10817-008-9106-5` (*J. Autom. Reasoning* 42(1):35–76, Jan 2009), `is-referenced-by-count: 0`.
- **OpenCitations v2:** `doi:10.1007/s10817-008-9106-5` HTTP `200`, `0` citations.
- **OpenAlex (single-work):** `W2077327781`, `cited_by_count: 3`, `counts_by_year: []` (`filter=cites:` endpoint globally HTTP `429` — noted as residual).
- **DataCite / zbMATH / HAL / arXiv:** `DC`: `4` hits (original paper + 3 unrelated `Occurrence Download`). `ZN`: `0`. `HAL`: `0`. `arXiv` (`all:"cyclic strong cover" OR all:"minimal answer mask"`): `0`.
- **`search_web`:** queries for `"minimal answer mask"`, `"cyclic strong cover"`, `"s10817-008-9106-5"`, and `"subset" "stable model" "Sigma_3" OR "Sigma_2" argumentation` found only Johnson's own paper and general ASP/argumentation background — no settlement of §9 Question 3 (i)–(vii).
- **Caveat on journal version:** `cs/0305007v1` is the primary source verified verbatim; Springer VoR (`10.1007/s10817-008-9106-5`, paywalled) was not downloaded.
- **Disclosure of related classical results:** Eiter–Gottlob `[Ei93]` proved $\Sigma_2^P/\Pi_2^P$-completeness of disjunctive stable model existence/entailment, and Eiter–Leone–Saccà `[Ei98]` proved $\Sigma_3^P$-completeness of a related partial-model maximality problem (both cited by Johnson himself at `L1492`, `L1560–1564`). None of the seven specific questions `(i)–(vii)` are settled in `[Ei93]` or `[Ei98]`.
