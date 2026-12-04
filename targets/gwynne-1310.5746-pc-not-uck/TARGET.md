# Target: Gwynne–Kullmann (2013) Conjecture `con:pcuc` ($\mathbf{PC}_k \nrightarrow \mathbf{UC}_k$ for all $k \in \mathbb{N}_0$)

- **source**: `arXiv:1310.5746v2` (preprint, no journal/ECCC VoR), Matthew Gwynne and Oliver Kullmann, *"Trading inference effort versus size in CNF Knowledge Compilation"* (`main.tex` lines 2978–2982, Section 8 "Separating $\Urefc$ from $\Propc$", `Conjecture \ref{con:pcuc}`)
- **status**: reported
- **owner**: scout-4
- **updated**: 2026-12-04T17:45:00Z
- **identifiers**: `arXiv:1310.5746v2` | `Conjecture \ref{con:pcuc}`

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1310.5746/main.tex` lines 2978–2982 (`\label{con:pcuc}`):

```latex
Generalising Theorem \ref{thm:sepUCPC} to a separation of $\Urefc_k$ from $\Propc_k$ for all $k \ge 1$ requires more work:
\begin{conj}\label{con:pcuc}
  For all $k \in \NNZ$ we have $\Propc_k \nosim \Urefc_k$.
\end{conj}
With Theorem \ref{thm:sepUCPC} we know Conjecture \ref{con:pcuc} for $k \le 1$.
```

Supporting verbatim definitions and theorem in `tools/.arxiv_cache/eprint/1310.5746/main.tex`:

- **Clause-sets and equivalence** (`L1923`, `L1933`):
  > A clause is a finite subset $C \subset \Lit$ which is complement-free, i.e., $C \cap \ol{C} = \es$; the set of all clauses is denoted by $\Cl$. A clause-set is a finite set of clauses, the set of all clause-sets is $\Cls$. ... Two clause-sets $F, F' \in \Cls$ are equivalent iff $\primec_0(F) = \primec_0(F')$.
- **Non-simulation $\mathcal{C}' \nosim \mathcal{C}$** (`Definition \ref{def:nosim}`, `L1830–1831`):
  ```latex
  \begin{defi}\label{def:nosim}
    For $\mc{C}, \mc{C}' \sse \Cls$ the relation \bmm{\mc{C}' \nosim \mc{C}} (``$\mc{C}'$ does not simulate $\mc{C}$'') holds if there is a sequence $(F_n)_{n \in \NN}$ in $\mc{C}$ (i.e., $F_n \in \mc{C}$) such that $n(F_n) = n$ and $F_n$ is computable in time $n^{O(1)}$, and such that there is no equivalent sequence $(F_n')_{n \in \NN}$ in $\mc{C}'$ with $\ell(F_n') = n^{O(1)}$.
  \end{defi}
  ```
- **Hardness and $\Urefc_k$** (`Lemma \ref{lem:charachd}`, `L2015–2017`; `Definition \ref{def:UC}`, `L2021–2023`):
  $\hardness(F)$ is the minimal $k \in \NNZ$ such that for all $\vp \in \Pass$ with $\vp * F \in \Usat$ holds $\rk_k(\vp * F) = \{\bot\}$, and $\Urefc_k := \{F \in \Cls : \hardness(F) \le k\}$.
- **P-hardness and $\Propc_k$** (`Definition \ref{def:phardness}` + Remark 4, `L2049–2058`):
  $\phardness(F)$ is the minimal $k \in \NNZ$ such that for all $\vp \in \Pass$ we have $\rk_k(\vp * F) = \rki(\vp * F)$, and $\Propc_k := \{F \in \Cls : \phardness(F) \le k\}$. By Remark 4 (`L2057`), $F \in \Propc_k$ iff for all $\vp \in \Pass$ the clause-set $F' := \rk_k(\vp * F)$ has no forced literals $x$ with $x \in \lit(F')$ (where $x$ is forced for $F'$ iff $\langle x \mapsto 0 \rangle * F' \in \Usat$).
- **Theorem \ref{thm:separation}** (`L2874–2882`):
  For every $k \in \NNZ$, letting $T_h \in \exhst{k+1}{h}$ and $F_h := \doping(\smuo(T_h))$ ($h \ge k+1$), we have $n(F_h) = \Theta(h^{k+1})$, $c(F_h) = \Theta(h^{k+1})$, $F_h \in \Urefc_{k+1}$, and every equivalent $F'_h \in \Wrefc_k$ satisfies $c(F'_h) = \Omega(2^h / \sqrt{h})$.

## Gate 1 Novelty Receipt

1. `tools/novelty_grep.py` across `targets/` (`2,555` files): `0` matches resolving `con:pcuc` (`gwynne-1310.5746-w2-not-uck` targets `con:diffw2u2` (`IIS-C-2998`), `gwynne-1309.3060-xor-pc-tw` and `gwynne-1406.7398-xor-pc-awid` concern XOR constraints / $\Propc$ vs treewidth / $\awid$).
2. `tools/isitsolved_watch.py query "1310.5746" "PC_k" "UC_k"`: `0` entries mentioning `con:pcuc`.
3. Citation & VoR sweep (OpenAlex `W1505641684` `arXiv:1310.5746` — all `7/7` citers; OpenAlex `W1854540354` `arXiv:1406.7398` — all `3/3` citers; `arXiv:2001.00819` Kučera–Savický 2020 *"Lower Bounds on CNF Encodings of Parity and Propagation Complete Encodings"*, `40_lb_pc_urc.tex`; SAT 2014 / SAT 2016 `10.1007/978-3-319-40970-2_22`; web searches `2013–2026`):
   - `arXiv:1310.5746v2` itself (`L2982`) explicitly states `con:pcuc` is known only for $k \le 1$ (`k=1` via `thm:sepUCPC` from `BBCGKV2013Propc`).
   - Kučera–Savický (`arXiv:2001.00819`, *JAIR* **69**, 2020) proved exponential lower bounds on `PC = PC_1` vs `URC = UC_1` (using a single-guard $(\neg x \vee C)$ gadget on top of `UC_1`-vs-`PI` ideas for $k=1$), and never generalized `con:pcuc` to $k \ge 2$.
   - Gwynne–Kullmann follow-up papers (`1309.3060`, `1406.7398`, *SAT 2016* `10.1007/978-3-319-40970-2_22` resolving `con:diffw2u2`) did not resolve $\Propc_k \nosim \Urefc_k$ for $k \ge 2$.
   - Status at handoff: **OPEN** in the literature for $k \ge 2$.

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/gwynne-1310.5746-pc-not-uck/verify.py` (`544` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS (elapsed_ms=4257)`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/gwynne-1310.5746-pc-not-uck/notes/indep_check_check-2.py` (`509` lines) -> `exit 0`, `[Test 1]–[Test 4]` (`INDEP_CHECK_2_GWYNNE_1310_PC_NOT_UCK_PASS (17130 ms)`).
  - `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/gwynne-1310.5746-pc-not-uck/notes/indep_check_check-3.py` (`481` lines) -> `exit 0`, Suites `0–2` (`INDEP_CHECK_3_GWYNNE_1310_PC_NOT_UCK_PASS (2827 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-2` (`notes/check-check-2.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-1.md`, `attack-1`, `PASS`, `0` blockers, `0` nits) all PASS.
- **Disclosures & non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed; covers no-auxiliary-variables simulation $\mathbf{PC}_k \nrightarrow \mathbf{UC}_k$ (`Definition \ref{def:nosim}`); strong simulation with auxiliary variables ($\nrightarrow_a$, `Definition \ref{def:nosima}`) remains separate.
