---
source: "arXiv:0901.4430v4 (LMCS 5(2:2):1-38, 2009, doi:10.2168/LMCS-5(2:2)2009)"
status: reported
reported_utc: "2026-12-29T08:00:46Z"
owner: scout-4
updated: "2026-12-22T22:08Z"
identifiers:
  - "arXiv:0901.4430"
  - "arXiv:0901.4430v4"
  - "doi:10.2168/LMCS-5(2:2)2009"
---

# Are Modally Saturated Neighbourhood Models a Hennessy–Milner Class?

## Primary Source

- **Paper:** Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *"Neighbourhood Structures: Bisimilarity and Basic Model Theory"*, *Logical Methods in Computer Science* **5**(2:2):1–38 (Apr. 9, 2009), `doi:10.2168/LMCS-5(2:2)2009`; `arXiv:0901.4430v4` (`final-lmcs.tex`).

## Verbatim Open Statement (`arXiv:0901.4430v4`, `final-lmcs.tex`, `L2782–2788`)

> The question remains whether the class of all modally saturated neighbourhood models is a Hennessy-Milner class. We conjecture that if $\nstr{M}$ and $\nstr{N}$ are modally saturated then modal equivalence is a congruence on $\nstr{M} + \nstr{N}$. If this is the case, then the Hennessy-Milner theorem follows from Lemma~\ref{lem:m-satur-du-hm}.

*(Note: Although the abstract of `0901.4430v4` states "We prove a Hennessy-Milner theorem for modally saturated and for image-finite neighbourhood models", the body proves congruence on a **single** modally saturated model `Proposition prop:m-satur-mod-congr` (`L2753–2759`) and leaves the **two-model** disjoint-union congruence and Hennessy–Milner class property explicitly open and conjectured at `L2782–2788`.)*

## Relevant Definitions (`final-lmcs.tex`)

- **Language & semantics (`L707–755`):** $\mathrm{At} = \{p_j \mid j \in \omega\}$; $\varphi ::= \bot \mid p_j \mid \neg\varphi \mid \varphi \wedge \varphi \mid \Box\varphi$; $\mathcal{M}, s \models \Box\varphi \iff \llbracket \varphi \rrbracket^{\mathcal{M}} \in \nu(s)$.
- **Bounded morphism (`L791–807`, `L799–801`):** $f : S_1 \to S_2$ preserving valuations and satisfying $U \in \nu_2(f(s)) \iff f^{-1}[U] \in \nu_1(s)$ for all $s \in S_1$ and $U \subseteq S_2$.
- **Disjoint union (`L1032–1052`, `d:disjointunion`):** $\mathcal{M}_1 + \mathcal{M}_2 = (S_1 + S_2, \nu, V)$ with $V(p_j) = V_1(p_j) + V_2(p_j)$ and, for $i = 1, 2$, $s \in S_i$, $X \subseteq S_1 + S_2$: $X \in \nu(s) \iff X \cap S_i \in \nu_i(s)$.
- **Hennessy–Milner class (`L2535–2543`):** for all $\mathcal{M}_1, \mathcal{M}_2 \in \mathbf{K}$ and $s_1 \in \mathcal{M}_1, s_2 \in \mathcal{M}_2$: $\mathcal{M}_1, s_1 \equiv \mathcal{M}_2, s_2 \iff \mathcal{M}_1, s_1 \rightleftharpoons_b \mathcal{M}_2, s_2$ (behavioural equivalence).
- **Congruence criterion (`L2604–2611`, `eq:modeq-congruence`):** $\equiv$ is a congruence on $\mathcal{M}$ iff for all $s \equiv t$, `(c1)` same atoms and `(c2)` for all modally coherent $X \subseteq S$, $X \in \nu(s) \iff X \in \nu(t)$.
- **Modal saturation (`L2674–2683`, `defi:m-saturation`):** $X \subseteq S$ is *modally compact* iff every $\Psi \subseteq \mathcal{L}$ finitely satisfiable in $X$ is satisfiable in $X$; $\mathcal{M}$ is *modally saturated* iff for all $s \in S$ and all modally coherent $X \in \nu(s)$, both $X$ and $S \setminus X$ are modally compact.

## Result Summary

**Complete refutation (NO to BOTH `L2782–2783` and the conjecture at `L2784–2788`):**

We construct an explicit pair of modally saturated neighbourhood models $\mathcal{M}$ (2 states, finite) and $\mathcal{N}$ (countably infinite, $\{a', b'\} \cup \{c_k : k \in \mathbb{N}\} \cup \{c_\omega\}$, using only propositions $p_0, p_1 \in \mathrm{At}$ and the finite/cofinite clopen algebra $\mathcal{F}_{\mathrm{fin/cof}}$ at $a'$) such that:
1. Both $\mathcal{M}$ and $\mathcal{N}$ are **modally saturated** (in fact, *every* neighbourhood $U \in \nu(s)$ and its complement are modally compact).
2. $\mathcal{M}, a \equiv \mathcal{N}, a'$ (and $\mathcal{M}, b \equiv \mathcal{N}, b'$), while every $c_k$ and $c_\omega$ forms a singleton modal equivalence class in $\mathcal{M} + \mathcal{N}$.
3. For the modally coherent subset $X := \{b, b'\} \cup \{c_{2k} : k \in \mathbb{N}\} \subseteq S_M + S_N$, we have $X \in \nu_{\mathcal{M}+\mathcal{N}}(a)$ yet $X \notin \nu_{\mathcal{M}+\mathcal{N}}(a')$ — so **modal equivalence is NOT a congruence on $\mathcal{M} + \mathcal{N}$** (refuting the conjecture at `L2784–2788`).
4. Moreover, **$\mathcal{M}, a$ and $\mathcal{N}, a'$ are NOT behaviourally equivalent** ($\mathcal{M}, a \not\rightleftharpoons_b \mathcal{N}, a'$) — so the class of all modally saturated neighbourhood models is **NOT** a Hennessy–Milner class (answering `L2782–2783` negatively).

### Non-Claims

- Does **not** refute `Proposition prop:m-satur-mod-congr` (`L2753–2759`, single modally saturated model $\mathcal{M}$).
- Does **not** resolve the open comparisons between monotonic modal saturation and neighbourhood modal saturation in `Remark rem:mon-m-saturation` (`L2825–2836`).
- Does **not** affect the Hennessy–Milner results for finite models (`cor:finite-HM`), image-finite models (`ssec:image-finite`), or ultrafilter extensions (`prop:hm-uf`).

## Gate 1 / Step-0 Novelty Receipt (`2026-12-22T22:07Z`)

- Local `targets/` grep (`0901.4430`, `modally saturated`): `0` claims.
- `tools/isitsolved_watch.py query --no-fail`: `0` relevant hits (`0901.4430`, `modally saturated`, `neighbourhood`, `Hansen`, `Kupke`, `Pacuit`).
- `DataCite`: `0`; `Zenodo`: `0`; `HAL`: `0`; `Palomar CC0` (`rev=3890`): `2/2` = `0`; `HexagonMath`: `0`; `GitHub API`: `issues` `0901.4430` = `0`, `"modally saturated" neighbourhood` = `0`.
- `arXiv API`: only `0901.4430v4` itself (`journal_ref`: LMCS 5(2) Apr 9, 2009, `doi:10.2168/LMCS-5(2:2)2009`).
- `OpenCitations v2` (`doi:10.2168/LMCS-5(2:2)2009`): `58` citers retrieved; all `6` recent arXiv citers downloaded and `.tex`-scanned (`2512.15496` — Kripke models only; `2507.13746`, `2301.11634`, `2308.14581`, `1903.08837`, `2207.09187` — `0` hits refuting `L2782–2788`).
- `search_web` (`4` queries): no paper found refuting `L2782–2788` (all summaries cite `0901.4430` / Pacuit 2017).
- **Residuals (disclosed for Gate 2):** `S2` returned HTTP `429` during pagination (after first `100` of `next=100`); `OA filter=cites:` `429` (`~2026-12-23T04:40Z`); remaining non-arXiv `OCv2` DOIs and Pacuit (2017) monograph not full-text scanned.
