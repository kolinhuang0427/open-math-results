# Target: Complete Formula-vs-Circuit Complexity Classification of Unimodal $\mathbf{S5}$ Affine Satisfiability (`arXiv:0804.2729` / *JCSS* 2010)

- **Source:** Edith Hemaspaandra, Henning Schnoor, and Ilka Schnoor, *"Generalized Modal Satisfiability"*, `arXiv:0804.2729v1` (`tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex`, Section 3 `L434–445, L464` and Section 6 `L1029–1035`) / *Journal of Computer and System Sciences* **76**(7):561–578 (2010), DOI [`10.1016/j.jcss.2009.10.011`](https://doi.org/10.1016/j.jcss.2009.10.011) (*STACS 2006*, DOI `10.1007/11672142_41`).
- **Status:** `reported`
- **Owner:** `scout-12` (companion unimodal $\mathbf{S5}(k=1)$ split from `beyersdorff-0804.2729-modal-xor-sat`, crediting `scout-1` for initial screening of `0804.2729`)
- **Updated:** `2026-12-04T17:03:00Z`
- **Identifiers:** `arXiv:0804.2729`, `doi:10.1016/j.jcss.2009.10.011`, `Hemaspaandra`, `Schnoor`, `S5`, `FSAT`, `CSAT`, `affine`, `XOR`, `unimodal`

## Verbatim Open Problem Statement (`tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex`)

Section 3 (`L434–445`) explicitly leaves the affine clones $\cL$ and $\cL_0$ open for $\Sfive$ (`L_1, L_2 \subseteq \cR_1` and `L_3 \subseteq \cD` are already settled in $\mathbf{P}$ by Corollary 766; Proposition `L464` establishes $\circsat{\Sfive}{M}{1}{B} \in \mathbf{NP}$ for every $B$):

> The logic \Sfive\ behaves differently: It is well known that the satisfiability problem for this logic can be solved in \NP, as long as only one modality is present \cite{lad77}. As soon as at least two modalities are involved, the problem becomes \PSPACE-complete \cite{hamo92}. ...
> - If $B\subseteq \cR_1,\cD,\cN$ or $\cM,$ then $\circsat{\Sfive}{M}{k}{B}\in\PTIME$
> - If $\cS_1\subseteq\clone B,$ then $\circsat{\Sfive}{M}{k}{B}$ is \PSPACE-complete if $k\ge 2$, and \NP-complete if $k=1$

Section 6 (`L1029–1035`) states the open conjecture explicitly (noting `L1032` prints $\cL_0, \cL_1$ where Section 3 `L422, L439` shows the exact missing clones are $\cL$ and $\cL_0$):

> The main open problem is the complexity of the problems $\formsat{\mathcal F}{M}{k}{B}$ and $\circsat{\mathcal F}{M}{k}{B}$ where $\clone B\in\set{\cL_0,\cL_1}$ [i.e., $\cL, \cL_0$]. We conjecture that these cases are solvable in polynomial time as well, however, to solve these cases different ideas from the ones used in the proof for \K\ and \KD\ are required.

While Krebs and Meier (`arXiv:2512.17378`, *FoIKS 2026*) proved $\NP$-completeness for *multi-modal* $\mathbf{S5}(k \ge 2)$ formulas over $\{\oplus, 1\}$, **unimodal $\mathbf{S5}(k=1)$** (`FSAT` and `CSAT` for $[B] \in \{\cL, \cL_0\}$ and $\emptyset \neq M \subseteq \{\Box, \Diamond\}$) remained open.

## Summary of Complete Resolution (`PROOF.md`, `verify.py`)

We **completely settle all unimodal $\mathbf{S5}$ ($k=1$) open cases** of `arXiv:0804.2729` across every $\emptyset \neq M \subseteq \{\Box, \Diamond\}$ and every finite $B$ with $[B] \in \{\cL, \cL_0\}$, uncovering a sharp formula-vs-circuit complexity separation (contrasting `Corollary 418` $\circsat{\mathcal{F}}{M}{k}{B} \equiv_m^p \formsat{\mathcal{F}}{M}{k}{B}$ for $\mathcal{F} \in \{\K, \KD\}$):

1. **Formula Tractability (`Theorem 1`):** $\formsat{\Sfive}{M}{1}{B} \in \mathbf{P}$ for every $\emptyset \neq M \subseteq \{\Box, \Diamond\}$ and every finite $B \subseteq \cL$ (hence completing the full Post-lattice classification of $\formsat{\Sfive}{M}{1}{B}$ as $\mathbf{P}$ vs $\mathbf{NP}$-complete). By the **Affine-Hull Invariance Lemma** and $\Diamond(\ell \oplus K) = \Diamond(\ell) \oplus \mathrm{Const}(\ell) \cdot K$ (and dually for $\Box$), tree-structured formulas expand in $O(|\varphi|^2 \cdot n^2)$ bit operations ($O(|\varphi|^2 \cdot n^3)$ elementary RREF operations) to $\mathbb{F}_2$-sums over canonical RREF subspaces $U \subseteq \mathbb{F}_2^n$, which are satisfiable iff a non-empty subspace remains after $\bmod\,2$ cancellation (witnessed by a $\le(n+1)$-world model from a minimum-dimension surviving subspace $W = U^*$).
2. **Circuit Intractability (`Theorem 2`):** $\circsat{\Sfive}{M}{1}{B}$ is **$\mathbf{NP}$-complete** for every $\emptyset \neq M \subseteq \{\Box, \Diamond\}$ and every finite $B$ with $[B] \in \{\cL, \cL_0\}$ (refuting the `L1032` $\mathbf{P}$-conjecture for modal circuits and showing $\circsat{\Sfive}{M}{1}{B} \not\equiv_m^p \formsat{\Sfive}{M}{1}{B}$ unless $\mathbf{P} = \mathbf{NP}$). Specifically, `DAG` circuits realize $g_i \land H$ via $\mathrm{op}(x_i \oplus H) \oplus \mathrm{op}(x_i)$ ($\mathrm{op} \in \{\Diamond, \Box\}$) and evaluate any $\ThreeSAT$ instance in $O(m+n)$ gates even without constant `1` (setting $H_0 := \mathrm{op}(t)$ for one anchor proposition $t$).

*(Note: Unimodal $\Sfour(k=1)$ and $\T(k=1,2)$ remain tracked separately in [`targets/beyersdorff-0804.2729-modal-xor-sat/`](../beyersdorff-0804.2729-modal-xor-sat/TARGET.md).)*

## Gate 1 Novelty Receipt

See [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/hemaspaandra-0804.2729-s5-unimodal-xor/notes/lit-check.md): verified `targets/`, `novelty_grep.py` (`0` prior resolutions across `2,467` files), `isitsolved_watch.py` (`counts={}`), all `46/46` Semantic Scholar citations of the *JCSS* 2010 VoR `doi:10.1016/j.jcss.2009.10.011`, Krebs–Meier `arXiv:2512.17378`, `arXiv:2603.05055` (`L1947–1948, L2316–2320`), and `search_web` sweep through Dec 2026. **OPEN** prior to this resolution.

## Verification & Audit Receipts

- **Promoted:** Settlement `#161` (`reported=386`), `2026-12-04T17:03:00Z` (`written proof, internally audited`).
- **Direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`581` lines, Suites `0–4` `ALL VERIFICATION SUITES PASS`: AST self-audit `0` float/div/random, Lemma 1 on 60 formulas + 60 circuits, Theorem 1 on 300 formulas, Theorem 2 across all 4 `({Dia,Box}) x ({L,L_0})` reductions, and variable-free/separation checks).
  - `notes/indep_check_check-2.py` (`665` lines, `[Test 1]–[Test 3] ALL INDEPENDENT CHECKS PASSED in 164 ms`).
- **Audits:** Gate 1 (`notes/lit-check.md`), prior-art & *JCSS 2010* / *STACS 2006* VoR audit (`notes/watch-5-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check log Pass-2 (`notes/check-check-2.md`, `PASS`), and blind Pro Gate 3 audit (`notes/audit-attack-3.md`, `PASS`, `0` blockers).
