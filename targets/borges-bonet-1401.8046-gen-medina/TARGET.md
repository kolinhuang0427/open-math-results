---
source: "arXiv:1401.8046v2 (Borges & Bonet, LMCS 10(1:15), 2014)"
status: reported
owner: scout-2
updated: 2026-12-20T19:29:00Z
identifiers:
  - "arXiv:1401.8046v2"
  - "doi:10.2168/LMCS-10(1:15)2014"
  - "LMCS-10(1:15)-Conjecture-6.1"
  - "gen-medina-conjecture"
---

# Disproof of the Generalized Medina Conjecture (Borges–Bonet 2014)

## Primary Statement (Verbatim)

Source: Nerio Borges and Blai Bonet, *"Universal First-Order Logic is Superfluous for NL, P, NP and coNP"*, `arXiv:1401.8046v2` (v1: 31 Jan 2014; v2: 28 Feb 2014) and published journal version *Logical Methods in Computer Science* **10**(1:15), Mar. 3, 2014 (`doi:10.2168/LMCS-10(1:15)2014`; printed header `pp. 1–16`, actual PDF 18 pages, **Conjecture 6.1** verbatim on p. 16).

From Section 6 (`\section{Discussion}`, `LMCS-2012-764-revised-submission-ver2.tex`, lines 1389–1397):
> \begin{conj}\label{conj:generalizedconjecture}
> Let $\L$ and $\L'$ be two logics capturing classes $\C$ and $\C'$ respectively and such that $\L'\subseteq \L$, and let $\Phi\in\L$ and $\Phi'\in\L'$ be two sentences. Then,
> \[
>   \text{$\mod(\Phi\land\Phi')$ is $\C$-complete} \ \implies \
>   \text{either $\mod(\Phi)$ or $\mod(\Phi')$ is $\C$-complete} \,.
> \]
> \end{conj}

Relevant definitions from `1401.8046v2`:
- Structures (`L354–365`): finite ordered structures with universe $|\A| = [n] = \{0, 1, \dots, n-1\}$ ($n > 1$) and fixed numeric vocabulary $\{=, \le, \bit, \suc, 0, \max\}$ where $(i, j) \in \bit^\A$ iff the $j$-th bit of $i$ is $1$ ($j = 0$ is LSB).
- Logic capturing a class (`L450–458`): e.g. $\SOE = \NP$ (cited at `L459`), $\mathrm{FO}(\mathrm{LFP}) = \PTIME$, $\mathrm{FO}(\mathrm{TC}) = \NLSPACE$, $\SO\forall = \coNP$.
- Completeness (`L505–542`): `$\C$-complete` means complete for $\C$ via first-order projections (fops) $\rho : \struc(\tau) \to \struc(\sigma)$ of arity $k \ge 1$ with $|\rho(\A)| = |\A|^k$ (without universe-restricting formula $\varphi_0$, `L519–524`).

## Verdict

**DISPROVED (NO, unconditionally)** — See [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/borges-bonet-1401.8046-gen-medina/COUNTEREXAMPLE.md) and zero-float verification [verify.py](file:///Users/kolin/Documents/open-math/targets/borges-bonet-1401.8046-gen-medina/verify.py).

Taking $\L = \L' = \SOE$ and $\C = \C' = \NP$ (and identically for $\NLSPACE$, $\PTIME$, $\coNP$, including strict syntactic inclusions such as $\SOE \subsetneq \SOE(\mathrm{LFP})$ both capturing $\NP$ or $\mathrm{FO}(\mathrm{LFP}) \subsetneq \mathrm{FO}(\mathrm{IFP})$ both capturing $\PTIME$), we partition universe sizes $n \ge 2$ into doubly-super-exponentially separated alternating blocks $N_0 \sqcup N_1$ via the parity of $u(n) := \lfloor \log_2 \lfloor \log_2 \lfloor \log_2(n - 1) \rfloor \rfloor \rfloor$, defined by a fixed $\FO(\{=, \le, \bit, \max\})$ sentence $\theta_0$. (Note: $\theta_0$ itself is **not** definable in $\FO(\{=, \le\})$ without $\bit$ by EF games; rather, the **$\SOE$ counterexample** $(\Phi, \Phi')$ can also be formulated over pure $\{=, \le\}$ without $\bit$ by existentially quantifying $\mathrm{PLUS}, \mathrm{TIMES}, \mathrm{POW2}, \bit$ via explicit inductive $\FO$ axioms, with $\suc, 0, \max$ $\FO$-definable from $\le$ — see [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/borges-bonet-1401.8046-gen-medina/COUNTEREXAMPLE.md) §4.3.) Setting $\Phi := \exists L^2\,(\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E))$ and $\Phi' := \exists L^2\,(\neg\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E))$ yields $\mod(\Phi \land \Phi') = \mod(\Phi_{\mathrm{0m-HP}})$ ($\NP$-complete via fops, proved in `1401.8046v2` L1285–1294), while neither $\mod(\Phi)$ nor $\mod(\Phi')$ is $\NP$-complete via fops (nor via arbitrary fixed-blowup $\FO$-reductions, nor via fops with a **numeric** universe-restricting formula $\varphi_0$).

*Non-claim:* This refutes Conjecture `\ref{conj:generalizedconjecture}` unconditionally as literally stated; it does **not** settle Medina's original conjecture (`\L' = \FO`, `\L = \SOE`, `\C = \NP`), nor does it claim an unconditional refutation under arbitrary size-shrinking polynomial-time many-one reductions $\le_m^p$.

## Gate 1 Novelty Check Receipt

Checked `2026-12-20T19:08Z–19:11Z`:
- `targets/`: no duplicate.
- `tools/novelty_grep.py`: 0 hits.
- `tools/isitsolved_watch.py query 1401.8046`: `{}`.
- `tools/arxiv_fetch.py query 'all:"Medina" AND all:"superfluous"'`: only `1401.8046v2`.
- OpenCitations v2 `doi:10.2168/lmcs-10(1:15)2014`: 4 citing works, all checked:
  - `arXiv:1604.01519v1`: unrelated wireless sensor networks.
  - `10.1109/jsen.2016.2614748`: unrelated sensor paper (DOI year 2016).
  - `10.3990/1.9789036550864`: unrelated thesis (*Frequency offset tolerant demodulators*).
  - `arXiv:1707.09327v1` (Borges & Pin 2017/2019, *A syntactic tool for proving hardness in the Second Level of the Polynomial-Time Hierarchy*): `.src` scanned — discusses only Medina's original conjecture (`\L' = \FO`), never mentions or refutes Conjecture `\ref{conj:generalizedconjecture}`.
- `search_web`: no disproof of Conjecture `\ref{conj:generalizedconjecture}` found.
