---
id: bekker-0810.5516-counting-rkm
source: arXiv:0810.5516v1 (2008-10-30, §7.2 Counting modalities, ll. 839-875); ILC 2007 / LNCS, pp. 2-20 (2009), doi:10.1007/978-3-642-03092-5_2
status: reported
reported_utc: 2026-12-29T06:31:24Z
owner: scout-1
updated: 2026-12-22T20:56:00Z
identifiers:
  arxiv: 0810.5516v1
  doi: 10.1007/978-3-642-03092-5_2
  openalex: W1755755119
---

# Regularity Preservation and Global Model Checking for Counting Modalities on Rational Kripke Models

## Primary Statement (verbatim)

From Wilmari Bekker and Valentin Goranko, *Symbolic model checking of tense logics on rational Kripke models*, `arXiv:0810.5516v1` (`2008-10-30`, gzipped single LaTeX file, 1161 lines; published in *Infinity in Logic and Computation*, *LNCS*, pp. 2–20, 2009, `doi:10.1007/978-3-642-03092-5_2`), Section `\subsection{Counting modalities}` (inside Section 7, `Model checking extensions of K_t on rational models`), ll. 839–859 and l. 875:

```latex
\subsection{Counting modalities}

We now consider extensions of {\bf K$_t$} with counting (or, graded) modalities:

\begin{itemize}

\item $\Diamond^{\geq k}\varphi$ with semantics: `there exist at least $k$ successors where $\varphi$ holds';

\item $\Diamond^{\leq k}\varphi$ with semantics: `there exist at most $k$ successors where $\varphi$ holds';

\item $\Diamond^{k}\varphi$ with semantics: `there exist exactly $k$ successors where $\varphi$ holds';

\item $\Diamond^{\infty}\varphi$ with semantics: `there exist infinitely many successors where $\varphi$ holds'.

\end{itemize}

Clearly, some of these are inter-definable: $\Diamond^{k}\varphi := \Diamond^{\geq k}\varphi \land \Diamond^{\leq k}\varphi$, while $\Diamond^{\geq k}\varphi := \neg \Diamond^{\leq k-1}\varphi$ and $\Diamond^{\leq k}\varphi := \neg \Diamond^{\geq k+1}\varphi$.


We denote by {\bf C}$_t$ the extension of {\bf K}$_t$ with $\Diamond^{\infty}\varphi$ and all counting modalities for all integers $k \geq 0$. Further, we denote by {\bf C}$^0_t$ the fragment of {\bf C}$_t$ where no occurrence of a counting modality is in the scope of any modal operator.
```

Open question (l. 875):

```latex
At present, we do not know whether any of the counting modalities preserves regularity in rational models, and respectively whether global model checking in rational models of either of these languages is decidable.
```

Related definitions used verbatim (`0810.5516v1`):
- Rational transducer $\mathcal{T} = \langle Q, \Sigma, \Gamma, q_i, F, \rho \rangle$ with finite $\rho \subseteq Q \times (\Sigma \cup \{\varepsilon\}) \times (\Gamma \cup \{\varepsilon\}) \times Q$ (or $Q \times \Sigma^* \times \Gamma^* \times Q$), ll. 100–104; input and output alphabets coincide, l. 142.
- Rational graph $\mathcal{G} = (S, E)$ ($S \subseteq \Sigma^*$ regular, $E$ rational relation on $\Sigma$), ll. 153–155.
- Rational Kripke model (RKM) $\mathcal{M} = (S, R, V)$ ($V(p) \in \mathsf{REG}(\Sigma^*)$), ll. 289–292.
- Global model checking (ll. 638–639): given $\mathcal{M}$ and $\varphi$, determine (effectively) $[\![\varphi]\!]_\mathcal{M}$; checking satisfiability in a model (l. 640): determine whether $[\![\varphi]\!]_\mathcal{M} \neq \emptyset$. (Requirement 2, ll. 71–72: assertional representations must admit decidable equivalence/emptiness.)

## Gate 1 Novelty Check (2026-12-22T20:51Z)

- `targets/`: unique (`bekker-0810.5516-counting-rkm`).
- `tools/isitsolved_watch.py query "0810.5516"`: 0 hits.
- `tools/isitsolved_watch.py query "Goranko"`: 0 hits.
- `tools/novelty_grep.py`: 2 snapshot lines (`W1755755119` metadata only; 0 settlements).
- `OpenAlex`: `W1755755119` (`doi:10.1007/978-3-642-03092-5_2`), `cited_by_count: 8` (`2014:2, 2015:1, 2016:3, 2023:1`).
- `OCv2` (`10.1007/978-3-642-03092-5_2`): 3 records — Lin–Barceló 2016 (×2, string solving/mXSS) and Zetzsche–Kuske 2016 (`10.1007/s00224-016-9694-0`, Boolean closed full trios).
- `CrossRef`: 200 (`LNCS`, *Infinity in Logic and Computation*, pp. 2–20, 2009).
- `S2`: HTTP 429 during check.
- `HexagonMath`: 0 hits. `Palomar CC0`: 0 hits. `DataCite`: `"0810.5516"` 0; `"rational Kripke model"` 1 (arXiv record itself); `"counting modalities" AND "rational"` 2 (unrelated MTL paper). `Zenodo`: 0. `HAL`: 0. `Figshare`: 0. `GitHub`: `"0810.5516"` 0 (issues & repos); `"rational Kripke"` 2 (unrelated `atlas-lean#48694` and `nnexus#8`).
- `arXiv`: `ti:"On Boolean Closed Full Trios..."` 0; `all:"rational Kripke" AND (all:"counting" OR all:"graded" OR all:"box rank")` 0.
- `search_web`: confirms l. 875 remains quoted open; Zetzsche–Kuske 2016 addresses Boolean closed full trios with non-regular valuations, not counting modalities.
- Residuals: `OA filter=cites:` 429 (until `~2026-12-23T04:40Z`), `S2` 429, paywalled Springer VoR, `DBLP` PoW.

## Summary of Complete Settlement

**Complete classification for all four counting modality families (and their backward counterparts) over all $k \ge 0$, plus global model checking for $\mathbf{C}_t^0$, $\mathbf{C}_t$, and $\mathbf{K}_t(\Diamond^\infty)$:**

1. **Regularity preservation (Theorem 1):**
   - **YES (effectively computable NFA):** $\Diamond^{\ge 0}$ ($\equiv \top$), $\Diamond^{\ge 1}$ ($\equiv \Diamond$), $\Diamond^{\le 0}$ ($\equiv \neg\Diamond$), $\Diamond^0$ ($\equiv \neg\Diamond$), and **$\Diamond^{\infty}$** (explicit polynomial-time product + $(\varepsilon, *)$-SCC + $\{0,1\}$-flag NFA construction, proved via exact pigeonhole argument).
   - **NO:** **$\Diamond^{\ge k}$** for every $k \ge 2$, **$\Diamond^{\le k}$** for every $k \ge 1$, and **$\Diamond^k$** for every $k \ge 1$ — witnessed by explicit 4-letter RKMs $\mathcal{M}_k$ on $S_k = a^* b^* \cup c^* \cup \{d, \dots, d^{k-1}\}$ whose formula extensions intersect $a^* b^*$ in $\{a^n b^n : n \ge 0\}$ or $\{a^n b^m : n \neq m\}$.
   - Identical classification holds for the backward counting modalities (by closure of rational relations under inverse).

2. **Global model checking (Theorem 2):**
   - **DECIDABLE** for $\mathbf{K}_t(\Diamond^\infty)$ (equivalently $\mathbf{K}_t(\Diamond^{\ge 0}, \Diamond^{\ge 1}, \Diamond^{\le 0}, \Diamond^0, \Diamond^\infty)$ and backward counterparts), since every formula has an effectively computable regular extension.
   - **UNDECIDABLE** for both **$\mathbf{C}_t^0$** and **$\mathbf{C}_t$** (indeed, already for the depth-0 fragment with any single modality $\Diamond^{\ge r}$ ($r \ge 2$), $\Diamond^{\le k}$ ($k \ge 1$), or $\Diamond^k$ ($k \ge 1$), over a fixed 4-letter alphabet $\{0, 1, a, b\}$ and proposition-free formulas): by reduction from binary PCP, deciding $[\![\varphi]\!]_\mathcal{M} = S$ is **$\Pi^0_1$-complete** for $\mathbf{C}_t^0$ ($\Pi^0_1$-hard for $\mathbf{C}_t$), deciding $[\![\varphi]\!]_\mathcal{M} \neq \emptyset$ is **$\Sigma^0_1$-complete** for $\mathbf{C}_t^0$ ($\Sigma^0_1$-hard for $\mathbf{C}_t$), and no algorithm can compute an effective representation of $[\![\varphi]\!]_\mathcal{M}$ supporting emptiness (or universality) testing.

## Non-Claims

- Does **not** address `Conjecture \ref{conj}` (ll. 748–751, non-elementary formula complexity of $\mathbf{K}_t$ in alternating box rank).
- Undecidability is for **input** RKMs $\mathcal{M}$ (matching §5 ll. 637–640 and §7.1 l. 819); we do not claim a single fixed RKM with undecidable $\mathbf{C}_t^0$ global model checking.
- Does **not** claim $\Diamond^\infty$ preservation holds under alternative non-standard definitions counting *runs* rather than *distinct successor words*.
