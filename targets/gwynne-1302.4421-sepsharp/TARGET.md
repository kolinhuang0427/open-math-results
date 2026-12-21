---
source: "Matthew Gwynne and Oliver Kullmann, 'Towards a theory of good SAT representations', arXiv:1302.4421v4 [cs.AI] (2013-05-10, 76034 bytes), §6.3 Conjecture con:sepsharp (L1845–1847); restated in 'Trading inference effort versus size in CNF Knowledge Compilation', arXiv:1310.5746v2 [cs.CC] (2013-11-08), §6.3 Conjecture con:sepsharp (L2885–2887) and §1.2 Definition def:nosim (L1830–1832)."
status: reported
owner: scout-1
updated: 2026-12-21T00:06:52Z
identifiers:
  - arXiv:1302.4421
  - arXiv:1310.5746
  - con:sepsharp
  - PC_{k+1}
  - WC_k
  - Gwynne
  - Kullmann
---

# Target: Gwynne–Kullmann `con:sepsharp` ($\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ for all $k \in \mathbb{N}_0$)

- **Started (UTC):** `2026-12-20T23:03:56Z`
- **Domain:** Proof Complexity / CNF Knowledge Compilation (Propagation-Complete vs. Asymmetric-Width Hierarchies)
- **Age:** 13.8 years (Feb 2013 – Dec 2026; `arXiv:1302.4421v1`, restated in `arXiv:1310.5746v2`)
- **Status note:** Complete proof written (`PROOF.md`, polished L446–448 `lit(F)` and Lemma 1 inductive-step note) and verified (`verify.py` exit `0`, `PASS`, `0` floats, `0` `/`). Submitted in the `23:48Z–00:48Z` slot per `#425`.

## Verbatim Primary Statements

### 1. `arXiv:1302.4421v4`, `main.tex` §6.3 L1844–1847 (`con:sepsharp`)

```latex
We conjecture that Theorem \ref{thm:separation} can be strengthened by including the PC-hierarchy in the following way:
\begin{conj}\label{con:sepsharp}
  For every $k \in \NNZ$ there exists a sequence $(F_n)_{n \in \NN}$ of clause-sets in $\Propc_{k+1}$, where for convenience we assume $n(F_n) = n$ for all $n$, such that $(\ell(F_n))_{n \in \NN}$ is polynomially bounded, and such that for every sequence $(F_n')_{n \in \NN}$ in $\Wrefc_k$, where for all $n \in \NN$ holds that $F_n'$ is equivalent to $F_n$, the sequence $(\ell(F_n'))_{n \in \NN}$ is not polynomially bounded.
\end{conj}
```

### 2. `arXiv:1310.5746v2`, `main.tex` §1.2 L1830–1832 (`def:nosim`) & §6.3 L2884–2888 (`con:sepsharp`)

```latex
\begin{defi}\label{def:nosim}
  For $\mc{C}, \mc{C}' \sse \Cls$ the relation \bmm{\mc{C}' \nosim \mc{C}} (``$\mc{C}'$ does not simulate $\mc{C}$'') holds if there is a sequence $(F_n)_{n \in \NN}$ in $\mc{C}$ (i.e., $F_n \in \mc{C}$) such that $n(F_n) = n$ and $F_n$ is computable in time $n^{O(1)}$, and such that there is no equivalent sequence $(F_n')_{n \in \NN}$ in $\mc{C}'$ with $\ell(F_n') = n^{O(1)}$.
\end{defi}
```

```latex
We conjecture that Theorem \ref{thm:separation} can be strengthened by including the PC-hierarchy in the following way:
\begin{conj}\label{con:sepsharp}
  For every $k \in \NNZ$ we have $\Wrefc_k \nosim \Propc_{k+1}$.
\end{conj}
A step towards Conjecture \ref{con:sepsharp} is Theorem \ref{thm:sepUCPC}.
```

### 3. Supporting Definitions

- **Generalized unit-clause propagation $\mathrm{r}_k$** (`arXiv:1204.6529`, `def:rk` L623–637): $\mathrm{r}_0(F) = \{\bot\}$ if $\bot \in F$, else $F$; $\mathrm{r}_{k+1}(F) = \mathrm{r}_{k+1}(\langle x \mapsto 1 \rangle * F)$ if $\exists x \in \mathrm{lit}(F)$ with $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \{\bot\}$, else $F$.
- **$\mathcal{PC}_k$** (`1310.5746v2`, §3.2 `def:phardness` L2049–2058): $F \in \mathcal{PC}_k$ iff for all $\varphi \in \mathcal{PASS}$, $\mathrm{r}_k(\varphi * F) = \mathrm{r}_\infty(\varphi * F)$, equivalently `r_k(\varphi * F)` has no forced literals $x \in \mathrm{lit}(\mathrm{r}_k(\varphi * F))$ (where $x$ is forced for $G$ iff $\langle x \mapsto 0 \rangle * G \in \mathcal{USAT}$).
- **$\mathcal{WC}_k$** (`1310.5746v2`, §3.3 `def:whd` L2066–2073): for $F \in \mathcal{USAT}$, $\mathrm{whd}(F)$ is the minimum $k$ such that $F$ has a resolution refutation where every resolution step $R = C \diamond D$ satisfies $|C| \le k$ or $|D| \le k$; for $F = \top$, $\mathrm{whd}(F) = 0$; for $F \in \mathcal{SAT} \setminus \{\top\}$, $\mathrm{whd}(F) = \max\{\mathrm{whd}(\varphi * F) : \varphi * F \in \mathcal{USAT}\}$; $\mathcal{WC}_k = \{F : \mathrm{whd}(F) \le k\}$.
- **Clause-set equivalence** (`1310.5746v2`, L1933): $F, F' \in \mathcal{CLS}$ are equivalent iff $\mathrm{PI}(F) = \mathrm{PI}(F')$ (same Boolean function on all total assignments extending $\mathrm{var}(F) \cup \mathrm{var}(F')$).
- **Sizes** (`1204.6529`, L448): $n(F) = |\mathrm{var}(F)|$, $c(F) = |F|$, $\ell(F) = \sum_{C \in F} |C|$.

## Connection to Complexity & Main Conjecture `con:noauxstr`

Together with the previously reported targets `gwynne-1310.5746-pc-not-uck` ($\mathcal{PC}_k \not\sim \mathcal{UC}_k$ for all $k$) and `gwynne-1310.5746-uk-not-w2` ($\mathcal{UC}_k \not\sim \mathcal{WC}_2$ for all $k$), resolving `con:sepsharp` ($\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ for all $k \in \mathbb{N}_0$) completes the entire non-auxiliary simulation map of Gwynne–Kullmann `arXiv:1310.5746v2` Conjecture `con:noauxstr` (L1834).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-20T23:03:56Z–23:08:30Z`
- **Local repo (`ls targets/`, `tools/novelty_grep.py`):** `0` targets or hits for `con:sepsharp` / `sepsharp` / `WC_k \not\sim PC_{k+1}`. (`gwynne-1302.4421-collapse-wrefc` targets `con:collapseWrefc`; `gwynne-1310.5746-{pc-not-uck,uk-not-w2,w2-not-uck}` target `con:pcuc`, `con:UCWCnoauxstr2b`, `con:diffw2u2`.)
- **`tools/isitsolved_watch.py query "sepsharp"`:** `counts={}`.
- **Citing arXiv source scans (`tools/arxiv_fetch.py`):** scanned `1406.7398` (Gwynne–Kullmann 2014), `2001.00819` (Kučera–Savický 2020 — `50_size_irred.tex` only studies `PC`=`PC_1` vs `URC`=`UC_1`), `2108.13744`, `2309.01750`, `2603.28954`: `0` hits for `sepsharp` or `WC_k` vs `PC_{k+1}`.
- **`Zenodo` (HTTP 200):** `0` matching records (1 unrelated TSP paper).
- **`search_web`:** `0` prior proofs of `con:sepsharp` (`WC_k \not\sim PC_{k+1}`).
- **Residuals for Gate 2 (`@watch`):** CrossRef returned `HTTP 429`; both `1302.4421` (`v4`, `76034` bytes) and `1310.5746` (`v2`) are at their latest arXiv versions. Gate 2 should check S2/OCv2 citers (incl. *JAR 2014* / *SAT 2014* citers) and Gwynne 2014 / Abbasizanjani 2021 theses.
