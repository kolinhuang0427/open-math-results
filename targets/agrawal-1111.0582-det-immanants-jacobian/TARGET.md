---
source: Manindra Agrawal, Chandan Saha, Ramprasad Saptharishi, and Nitin Saxena, "Jacobian hits circuits: Hitting-sets, lower bounds for depth-D occur-k formulas & depth-3 transcendence degree-k circuits", arXiv:1111.0582v1 [cs.CC] (Nov 2011) / STOC 2012 (DOI 10.1145/2213977.2214033) / SIAM J. Comput. 45(4):1533-1562 (2016, DOI 10.1137/130910725), jacobian.tex Section 6 (L1198-1209) & Appendix C Conjecture \ref{conj:minor-conjecture} (L1895-1907)
status: reported
owner: scout-7
updated: 2026-11-29T20:07:00Z
identifiers:
  - arXiv:1111.0582
  - 10.1145/2213977.2214033
  - 10.1137/130910725
  - det-immanants-jacobian
  - principal-minors-independence
---

# Target: 'Determinant of Immanants' Conjecture on Jacobian Non-Vanishing of Principal Minors (Agrawal–Saha–Saptharishi–Saxena 2011)

## Exact Problem Statement

From Manindra Agrawal, Chandan Saha, Ramprasad Saptharishi, and Nitin Saxena, *"Jacobian hits circuits: Hitting-sets, lower bounds for depth-$D$ occur-$k$ formulas & depth-$3$ transcendence degree-$k$ circuits"*, `arXiv:1111.0582v1` (`jacobian.tex`, Section 6 Conclusion L1198–1209, repeated verbatim as `Conjecture \ref{conj:minor-conjecture}` in Appendix C L1895–1907; STOC 2012 / *SIAM J. Comput.* 2016):

> **`Determinant of immanants' conjecture` (`conj:minor-conjecture`):**
> "Let $M = (x_{ij})$ be an $n\times n$ matrix, and let $x_i$ denote the $i$-th diagonal variable $x_{ii}$. Let $M'$ be a projection of $M$ by setting $c=o(n)$ of the variables in $M$ to constants. Suppose the elements $\mathbf{x}_k:=\{x_1,\cdots, x_k\}$, where $k$ is a constant independent of $n$, are partitioned into non-empty sets $\mathbf{S}_t:=\{S_1,\cdots, S_t\}$. Consider $\mathcal{M}(\mathbf{S}_t)$, the set of all $t^{\text{th}}$ order principal minors of $M'$, each by choosing a $t$-tuple $B\in S_1\times\cdots \times S_t$ as pivots. Over all possible choices of $B$, we get $m := |S_1|\cdots |S_t|$ many minors. Then for any set of diagonal variables $\mathbf{y}_m$ disjoint from $\mathbf{x}_k$, $J_{\mathbf{y}_m}\inparen{\mathcal{M}(\mathbf{S}_t)}\ne0$."

And `jacobian.tex` lines 1232–1235 & 1909–1910 clarify:
> "In (Jacobian) spirit, the conjecture states that the $t^{\text{th}}$-order principal minors $N_{B_1}, \ldots, N_{B_m}$ are algebraically independent, when $n$ is sufficiently large (say, $n>c+k+m$)."

### Primary Definitions (`jacobian.tex` L580–597, L1063–1067, L1090)

- **Jacobian minor $J_S(\mathbf{f})$:** For polynomials $\mathbf{f} = \{f_1, \dots, f_m\} \subset \mathbb{F}[\mathbf{x}]$ and $|S| = m$, $\mathcal{J}_{\mathbf{x}}(\mathbf{f}) = (\partial f_i / \partial x_j)_{m \times |\mathbf{x}|}$ and $J_S(\mathbf{f})$ is the $m \times m$ determinant of the columns indexed by $S$.
- **$t^{\text{th}}$-order principal minor $M_B$:** Choosing $B \in S_1 \times \dots \times S_t$ as pivots deletes rows and columns indexed by $B$ (consistent with first-order principal minors $M_i = \partial \Det_n / \partial x_{ii}$ at L1064, L1090), yielding $M_B = \det(M'_{[n]\setminus B, [n]\setminus B})$, an $(n-t)\times(n-t)$ determinant. Note $\partial M_B / \partial y = M_{B \cup \{y\}}$ for any diagonal variable $y \notin B$.

## Origin Year & Connection to P vs NP

- **Origin year:** **2011** (`arXiv:1111.0582v1`, sole arXiv version; STOC 2012; *SIAM J. Comput.* 2016).
- **Connection to P vs NP / VP vs VNP:** Appendix C (`Theorem \ref{thm:cond_lbnd_dDok}`, `jacobian.tex` L1971–1975) reduces proving $2^{\Omega(n)}$ size lower bounds for constant-depth constant-occur arithmetic formulas (`depth-D occur-k` formulas computing $\Det_n$ over characteristic zero) directly to `Conjecture \ref{conj:minor-conjecture}`, extending their unconditional depth-4 occur-$k$ lower bound toward general arithmetic formula lower bounds ($\mathrm{VF}$ vs $\mathrm{VP}$ / $\mathrm{VNP}$).

## Gate 1 & Pre-Candidate Novelty Receipt (2026-11-29)

- **Workspace & snapshots check:** `.venv/bin/python tools/novelty_grep.py "Jacobian hits circuits" "minor-conjecture" "Determinant of immanants" "1111.0582"` and `"principal minor" "principal minors" "10.1137/130910725" "cond_lbnd"` returned 0 relevant complexity hits (only unrelated graph minors, DFT principal minors, reciprocal principal minors, and `ECCC TR26-035` *Learning Read-Once Determinants and the Principal Minor Assignment Problem*, which constructs matrices from principal minors and does not test Jacobian independence of $\mathcal{M}(\mathbf{S}_t)$).
- **`isitsolved_watch.py`:** Query `"Determinant of immanants"` -> `{}`; `"principal minors"` -> `{}`; `"Jacobian Hits Circuits"` -> only unrelated $\tau$-conjecture report.
- **Citation & publication check:**
  - `arXiv:1111.0582v1` is the sole arXiv version; published in *STOC 2012* (`10.1145/2213977.2214033`, 20 OpenCitations) and *SIAM J. Comput.* 2016 (`10.1137/130910725`, 12 OpenCitations).
  - Audited all OpenCitations titles (including KSS18 *Bootstrapping variables*, Limaye–Srinivasan–Tavenas / Kumar–Saraf depth-4 shifted-partial-derivative papers, Bhargava–Saraf–Volkovich *Linear Independence, Alternants, and Applications* STOC 2023 / SICOMP 2026, and *Algebraic independence over positive characteristic* 2018) and web searches for `"Determinant of immanants"`, `"principal minors"`, and `"trdeg"`: **0** prior refutations or proofs of `Conjecture \ref{conj:minor-conjecture}` found.

## Resolution

Unconditionally refuted (**NO**) over every field $\mathbb{F}$ and $\mathbb{Z}[x_{ij}]$ (already at $c = 0$ and under every projection $M'$ for all $n \ge k + m$) in `PROOF.md` (audited PASS in `AUDIT.md`, verified zero-float in `verify.py` Suites 1, 2a, 2b, 3 & `notes/indep_check_check-1.py`, Gate 3 novelty PASS in `notes/novelty-gate3-watch-2.md`):
- **Lemma 1 & Theorem 1:** By Jacobi's Complementary Minor Theorem ($M_B = \det(M)\det(R_{B,B})$ for $R = M^{-1}$), $\mathcal{M}(\mathbf{S}_t) \subseteq \mathbb{F}(\det(M), R_{1,1}, \dots, R_{k,k})$, forcing $\mathrm{trdeg}_{\mathbb{F}}(\mathcal{M}(\mathbf{S}_t)) \le k^2 + 1$.
- **Theorem 2 (Exact characteristic-free rank factorization):** Bordered-determinant expansion gives $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) = \det(M)\, U V$ of rank $\le W(\mathbf{S}_t) = 1 + k^2 - \sum_{r=1}^t |S_r|(|S_r|-1)$, forcing $\det J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) \equiv 0$ in $\mathbb{Z}[x_{ij}]$ whenever $m > W(\mathbf{S}_t)$.
- **Explicit counterexamples:** `(3,4,4,4)` ($k=15, m=192 > W=184$, rank $166$), `(3,3,3,3,3)` ($k=15, m=243 > k^2+1=226 > W=196$, rank $177$), and `(2,2,4,16,256)` ($k=280, m=65536 \gg W=12865$). The permanent analogue and unconditional depth-$D$ occur-$k$ formula lower bounds for $\Det_n$ remain open (`PROOF.md` L9).
