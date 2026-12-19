# `rao-cs0701128-2oia` — Exact Characterization, Complexity, and `2QCFA` Comparison for Two-Way Optical Interference Automata

- **Primary source:** M. V. Panduranga Rao, *Interference Automata*, `arXiv:cs/0701128v1` (22 Jan 2007; preliminary version *AWOCA 2005*, pp. 249–261), `tools/.arxiv_cache/eprint/cs_0701128/inter.tex`.
- **Category:** `cs.CC` / `cs.FL` (classic 2005–2007 automata & complexity).
- **Status:** reported

## Open Problems Addressed (`inter.tex` §5 L1095–1118 & §6 L1119–1140)

1. **Open Problem 1 (characterization, L1127):** *"Does there exist an elegant characterization of this model?"*
2. **Open Problem 2 (more initial phases, L1128–1129):** *"If the number of initial phases is more than just two ($0$ and $\pi$), then what is the increase in power?"*
3. **Open Problem 3 (comparison with `2QCFA`, L1130–1137):** *"How does this model compare with 2QCFA in terms of language recognition? Does the set of languages recognized by one model include that recognized by the other?"*
4. **Open Problem 4 (expanded detector alphabet, L1138–1139):** *"If the output alphabet of the detector is expanded, that is, if the detector can report different levels of intensity, then what is the increase in power?"*
5. **Section 5 lower bound (L1095–1118):** Rao counts `|Q| n 2^{4n^2}` configurations to rule out $\Omega(n^3)$-space-constructible $f$ in $\{x \# f(x)\}$.

## Main Results (`PROOF.md`)

1. **Theorem 1 (Exact Combinatorial Characterization — OP 1 & OP 2):** For any algebraic wavelength $\lambda = r\pi$ ($r \in \overline{\mathbb{Q}}_{>0}$), algebraic source spacing $d \in \overline{\mathbb{Q}}_{>0}$, and any finite phase set $\Phi \subseteq [0, 2\pi)$ with $e^{i\phi} \in \overline{\mathbb{Q}}$ for all $\phi \in \Phi$ (including Rao's $\{0, \pi\}$ and all sets of rational multiples of $\pi$), the Lindemann–Weierstrass theorem implies that the detector at $(j, k)$ ($k \ge 1/2$) outputs $\underline{0}$ iff the active visible sources in $[j - k, j + k] \cap \{0, \dots, n+1\}$ pair up into exact mirror-symmetric antipodal-phase pairs ($S[2j - m] \equiv S[m] + \pi \pmod{2\pi}$). In particular, odd cyclic phase sets $\{2\pi\ell/p\}$ ($p$ odd) allow **zero** destructive interference (collapsing to a binary window-emptiness oracle), while even cyclic sets $\{2\pi\ell/(2q)\}$ yield exactly $q$ non-interacting antipodal-phase mirror channels.
2. **Theorem 2 (Sharp Time/Space Upper Bound — §5 & OP 4):** For **any** deterministic detector output map $D(S, j, k)$ computable in time $T_D(n)$ and space $S_D(n)$ (so for binary zero-intensity detection under Theorem 1, $T_D(n) = O(n)$ and $S_D(n) = O(\log n)$, and for any fixed cap on visible-source counts, the same bound holds!), every halting 2OIA with constant non-transient toggle bound $k_0$ makes at most $O(n^4)$ steps and runs in $\mathrm{DTIME}(O(n^4 T_D(n))) \cap \mathrm{DSPACE}(O(n + S_D(n)))$. For standard algebraic-wavelength 2OIA (and any finite algebraic phase set $\Phi$), this yields $\mathrm{2OIA}_\Phi \subseteq \mathrm{DTIME}(O(n^5)) \cap \mathrm{DSPACE}(O(n)) \subseteq \mathrm{P}$, sharpening Rao's §5 space bound from $\Omega(n^3)$ to $\Omega(n)$ (and adding an $\Omega(n^5)$ time lower bound).
3. **Theorem 3 (`P`-Completeness of `2OIA` — valid for ALL $\lambda > 0$):** Using only $\Phi = \{0, \pi\}$, binary detector output $\{\underline{0}, \underline{1}\}$, and Rao's exact toggle bound $k_0 = 2$, we construct an explicit 2OIA deciding a logspace-encoded `NAND-CVP` in $O(N^2)$ steps for **every** wavelength $\lambda > 0$ (no algebraicity needed, since all previously copied pairs cancel identically by exact geometric symmetry). Combined with Theorem 2, $\mathrm{2OIA}_{\{0,\pi\}}$ (for algebraic $\lambda = r\pi$) and $\mathrm{2OIA}_{\Phi}$ (for any finite algebraic $\Phi$ containing an antipodal pair) are **`P`-complete** under deterministic logspace ($\le_L$) reductions!
4. **Theorem 4 (Comparison with `2QCFA` — OP 3):**
   - **Real-amplitude `2QCFA`:** $\mathrm{2QCFA}_{\mathbb{R}} \not\subseteq \mathrm{2OIA}_\Phi$ **unconditionally**, because $\mathrm{2OIA}_\Phi$ is countable whereas $\mathrm{2QCFA}_{\mathbb{R}}$ recognizes $2^{\aleph_0}$ distinct bounded-error languages $L_S = \{0^{16^1} 1 0^{16^2} 1 \cdots 1 0^{16^k} : k \in S\}$ ($S \subseteq \mathbb{N}_{>0}$).
   - **Algebraic-amplitude `2QCFA` (any expected running time, bounded or unbounded error):** We give a self-contained proof that $\mathrm{2QCFA}_{\mathrm{alg}} \subseteq \mathrm{NC}^2 \subseteq \mathrm{DSPACE}(O(\log^2 n))$ via the $O(n)$-dimensional density-matrix superoperator, Abel's theorem, and $\mathrm{DET} \in \mathrm{NC}^2$. Combined with Theorem 3, $\mathrm{2OIA}_{\{0,\pi\}} \not\subseteq \mathrm{2QCFA}_{\mathrm{alg}}$ unless $\mathrm{P} = \mathrm{NC}^2$!

## Left Open
- Unconditional separation of $\mathrm{2OIA}$ from $\mathrm{2QCFA}_{\mathrm{alg}}$ (equivalent to refuting $\mathrm{P} = \mathrm{NC}^2$ on `2OIA`-recognizable languages), and whether $\mathrm{2QCFA}_{\mathrm{alg}} \subseteq \mathrm{2OIA}$ (e.g., for all finite-state-plus-constant-qubit languages outside known 2OIA algorithms).
- Exact separation between $\mathrm{2OIA}_{\{0,\pi\}}$ and $\mathrm{2OIA}_{\{0\}}$ (no antipodal pair) or $\mathrm{2OIA}_{\{0,\pi,\pi/2,3\pi/2\}}$ (two antipodal pairs) without extra time/state bounds.
- Exact complexity of algebraic threshold detectors for $|\psi(j, k)|^2 \ge \tau_\ell$ with arbitrary $\tau_\ell > 0$ (OP 4 beyond count/zero predicates).

## Gate 1 Novelty Receipt

See [notes/novelty-gate1.md](notes/novelty-gate1.md).
