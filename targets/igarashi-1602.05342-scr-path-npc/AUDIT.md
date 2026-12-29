# Independent R1 Audit Report: `igarashi-1602.05342-scr-path-npc`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `2` minor non-blocking nits `N1`–`N2`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/igarashi-1602.05342-scr-path-npc/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/igarashi-1602.05342-scr-path-npc/TARGET.md` | 75 | 5,609 | `4cdad4b9461ef99e029b65134c0674644aaed30f39a14871a2aa14a834afe79a` |
| Proof | `targets/igarashi-1602.05342-scr-path-npc/PROOF.md` | 147 | 17,242 | `3276ab911b4996cbb12737e4b2cff19bbfc68e9a8f4fc4f2882cc635a0475e74` |
| Verifier | `targets/igarashi-1602.05342-scr-path-npc/verify.py` | 387 | 13,162 | `d08ff599c124f14796660729da693c982eddbeaddd35904a92b3fc058e005ec8` |
| Primary source (`v2`) | `tools/.arxiv_cache/eprint/1602.05342.src` (`full.tex`, 1,575 lines) | 1,575 | 24,141 | `faf72d3db3868a32cc7c0c6a8acdb2afde2efd526dfbfdbe758eb2c202040dfb` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against `full.tex` decompressed from `tools/.arxiv_cache/eprint/1602.05342.src` (`arXiv:1602.05342v2`, 1,575 lines):

- **Hedonic games & strict core (`L256–297, L347–350, L400–416`):** Complete, transitive preference relations $(\succeq_i)_{i \in N}$ (allowing ties/indifference $\sim_i$); feasible coalitions $\mathcal{F}_L$ = nonempty connected subsets in $(N, L)$; feasible partition $\pi \subseteq \mathcal{F}_L$; strictly core stable (`SCR`) iff no feasible coalition $X \in \mathcal{F}_L$ weakly blocks $\pi$ ($X \succeq_u \pi(u)$ for all $u \in X$, and $X \succ_w \pi(w)$ for some $w \in X$). **Exact match.**
- **Open entries (`Table 1`, `L221–246`; `Section 6`, `L1433–1435`):** Table 1 cell `SCR | Paths | Arbitrary` is `?` (with caption noting path results correspond to trees with $\mathrm{poly}(n)$ connected subtrees), and Section 6 (`L1433`) states verbatim: *"It remains unknown whether a strictly core stable partition for a hedonic game on a tree can be computed in time polynomial in the number of connected coalitions..."*. **Exact verbatim match.**
- **Non-existence on paths (`L822–826`):** Verified verbatim (3-party parliamentary path example has no `SCR` feasible partition), so any $\mathrm{poly}(|\mathcal{F}_L|)$-time search algorithm (even verified by $O(N^3)$ checking) decides `SCR` existence on paths in $\mathrm{poly}(N)$ time.
- **Strict L15 completeness & explicit non-claims:** Fully resolves both Table 1 (`SCR | Paths | Arbitrary`) and the first open question at `L1433` in both the explicit rank-table model ($O(N^3)$ size, ranks in $\{0, 1, 2, 3, 4\}$) and the oracle model. Accurately disclaims the second question at `L1434` (IR-in-neighbor stability), strict (tie-free) preferences, and additively separable preferences on paths.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Membership in `NP` (`L15–21`):** A feasible partition of $P_N$ has $O(N \log N)$ encoding; verifying feasibility takes $O(N)$ time, and testing all $\binom{N+1}{2} = O(N^2)$ connected subpaths $X \in \mathcal{F}_L$ for weak blocking requires at most $2 \sum_{X \in \mathcal{F}_L} |X| = O(N^3)$ preference comparisons/lookups. Holds in both explicit and oracle models. **Sound.**
- **Preprocessing (`L25`):** Discarding tautological clauses ($x_i, \neg x_i \in C_j$) and deduplicating literals is polynomial-time and satisfiability-preserving; empty remaining clause list maps to $P_1$ (unique feasible partition $\{\{1\}\}$, trivially `SCR`). Henceforth $n \ge 1, m \ge 1$, no clause contains both $x_i$ and $\neg x_i$. **Sound.**
- **Path construction & Observations 1–3 (`L27–50`):**
  - $N_V = 4n + 4m$; $D_L = \{L_1, \dots, L_{2m}\}$, $V_i = (v_{i,1}, v_{i,2}, v_{i,3}, v_{i,4})$, $D_R = \{R_1, \dots, R_{2m}\}$.
  - Every $X_{j,a} = \{L_{2j-1}, \dots, L_{2m}\} \cup V \cup \{R_1, \dots, R_{2j-1}\}$ and $X_{j,b} = \{L_{2j}, \dots, L_{2m}\} \cup V \cup \{R_1, \dots, R_{2j}\}$ ($1 \le j \le m$) is a valid connected subpath of exact size $4n + 2m + 1 \ge 7 > 4 = |F_i| > 2 = |T_i| = |T'_i| > 1$, with all $2m$ left endpoints $L_1, \dots, L_{2m}$ pairwise distinct.
  - Exact set differences: $X_{j,b} \setminus X_{j,a} = \{R_{2j}\}$ and $X_{j,a} \setminus X_{j,b} = \{L_{2j-1}\}$.
  - $\mathcal{X} = \mathcal{X}_i^+ \sqcup \mathcal{X}_i^- \sqcup \mathcal{X}_i^0$ is a disjoint partition since no clause contains both $x_i$ and $\neg x_i$.
  - Rank functions $\mathrm{rk}_u : \mathcal{F}_L(u) \to \{0, 1, 2, 3, 4\}$ have pairwise disjoint cases for every $u \in N$, defining complete and transitive preferences in $O((n+m)^3)$ total table size. **100% airtight.**
- **Key Structural Lemma (`L79–103`):**
  1. If $X_{j,a} \in \pi$, then every $u \in X_{j,a} \cap X_{j,b}$ has $\mathrm{rk}_u(X_{j,b}) = \mathrm{rk}_u(X_{j,a})$ (because $X_{j,a}, X_{j,b}$ belong to the exact same partition cell among $\mathcal{X}_i^+, \mathcal{X}_i^-, \mathcal{X}_i^0$ for every $i$), while the sole exterior vertex $R_{2j} \in X_{j,b} \setminus X_{j,a}$ cannot lie in any $X' \in \mathcal{X}$ (since every $X' \in \mathcal{X}$ contains $V \subseteq X_{j,a}$ and $\pi$ is a partition), giving $\mathrm{rk}_{R_{2j}}(\pi(R_{2j})) \le 1 < 2 = \mathrm{rk}_{R_{2j}}(X_{j,b})$; hence $X_{j,b}$ weakly blocks $\pi$. Symmetrically, $X_{j,b} \in \pi$ is weakly blocked by $X_{j,a}$ via $L_{2j-1}$.
  2. By (1), no $d \in D$ has $\pi(d) \in \mathcal{X}$; if $\pi(d) \neq \{d\}$, then $\mathrm{rk}_d(\pi(d)) = 0 < 1 = \mathrm{rk}_d(\{d\})$, so $\{d\}$ strongly blocks $\pi$. Thus $\{d\} \in \pi$ for all $d \in D$.
  3. By (1), for every $v \in V_i$, $\pi(v) \notin \mathcal{X}$; if $\pi(v) \notin \{T_i, T'_i, F_i, \{v\}\}$, then $\mathrm{rk}_v(\pi(v)) = 0 < 1 = \mathrm{rk}_v(\{v\})$, so $\{v\}$ strongly blocks $\pi$. Thus $\pi$ restricts cleanly to a partition $\pi_i$ of $V_i$ using only $\{T_i, T'_i, F_i\}$ and singletons; of the 5 such partitions, the three containing singletons are strongly blocked by $T'_i$, $T_i$, and $F_i$ respectively, leaving only $\mathbf{T}_i = \{T_i, T'_i\}$ and $\mathbf{F}_i = \{F_i\}$. **100% airtight.**
- **($\Rightarrow$) Satisfiable $\phi \implies \pi_\alpha$ is `SCR` (`L107–125`):**
  - Case 1 ($Y \notin \mathcal{X}$): Checked exhaustively across $Y \cap D \neq \emptyset$, $Y$ crossing gadget boundaries ($0 < 2$), non-gadget subpaths of $V_i$ ($\le 1 < 2$), and internal gadget blocks ($F_i$ blocked by $v_{i,1}$ under $\mathbf{T}_i$: $2 < 4$; $T_i$ blocked by $v_{i,2}$ under $\mathbf{F}_i$: $2 < 3$; $T'_i$ blocked by $v_{i,3}$ under $\mathbf{F}_i$: $2 < 4$).
  - Case 2 ($Y \in \{X_{j,a}, X_{j,b}\}$): A true literal $\ell \in C_j$ yields either $v_{i,1} \in V \subseteq Y$ with $\mathrm{rk}_{v_{i,1}}(Y) = 3 < 4 = \mathrm{rk}_{v_{i,1}}(T_i)$ (if $\ell = x_i$), or $v_{i,3} \in V \subseteq Y$ with $\mathrm{rk}_{v_{i,3}}(Y) = 3 < 4 = \mathrm{rk}_{v_{i,3}}(F_i)$ (if $\ell = \neg x_i$). **100% airtight.**
- **($\Leftarrow$) `SCR` partition $\pi \implies \phi$ satisfiable (`L129–141`):**
  - Extracting $\alpha(x_i) = \mathrm{true} \iff \pi|_{V_i} = \mathbf{T}_i$ via the Key Structural Lemma, if $\alpha$ falsifies $C_j$, every single rank comparison on $X_{j,a}$ was verified coordinate by coordinate ($\mathbf{T}_i = (4,2,2,3)$, $\mathbf{F}_i = (2,3,4,2)$ vs $\mathcal{X}_i^0 = (4,3,4,3)$, $\mathcal{X}_i^+ = (3,3,4,3)$ under $\mathbf{F}_i$, $\mathcal{X}_i^- = (4,3,3,3)$ under $\mathbf{T}_i$, and dummy vertices $L_{2m}, R_1 \in X_{j,a} \cap D$ strictly improving $2 > 1$). Hence $X_{j,a}$ weakly blocks $\pi$, contradiction. (Indeed, $\alpha \mapsto \pi_\alpha$ is a bijection between satisfying assignments and `SCR` feasible partitions.) **100% airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/igarashi-1602.05342-scr-path-npc/verify.py`: exit `0`, empty stderr, `ALL SUITES PASS` (standalone 4-vertex gadget 8/8; exhaustive $2^{N-1}$ partition checks across 9 formulas up to $N = 16$, $32,768$ partitions each; 3-var UNSAT 3-SAT & 4-var 3-SAT canonical checks; explicit $X_{j,a} / X_{j,b}$ mutual blocking check).
   - AST inspection: `3,459` AST nodes, `0` imports, `0` floats/complex, `0` `ast.Div`, `0` `ast.FloorDiv`, `0` `ast.Pow`, `0` `ast.Mod`, `17` `assert` statements, `trailing_nl=True`.

2. **Independent clean-room verification:**
   - Re-implemented `build_clean` and `is_scr` from `PROOF.md` independently and verified:
     - Exhaustive all $2^{15} = 32,768$ connected partitions on `n1_m3_unsat` (`SCR == SAT == 0`), `n1_m3_sat` (`SCR == SAT == 1`), and `n3_m1_allneg` (`SCR == SAT == 7`);
     - `10` random 5-variable 10-clause 3-SAT instances ($N = 60$): all `320` canonical partitions matched `is_scr == is_sat` exactly, and all `500` random non-canonical partitions (including partitions containing $X_{j,a}$ or $X_{j,b}$) were rejected as non-`SCR`.
   - **100% PASS.**

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`2`):**
  - **`N1` (`TARGET.md:L19, L23` metadata filename):** Lists the primary TeX source filename as `main.tex`, whereas the file inside `tools/.arxiv_cache/eprint/1602.05342.src` is named `full.tex` (`1,575` lines). Every cited line range matches `full.tex` verbatim.
  - **`N2` (`PROOF.md:L55` preference domain):** `full.tex:L256–258` formally defines $\succeq_u$ on all nonempty coalitions $\mathcal{N}(u)$ (while stability restricts deviations to $\mathcal{F}_L$); `PROOF.md` defines $\mathrm{rk}_u$ on $\mathcal{F}_L(u)$, which extends trivially to $\mathcal{N}(u)$ (e.g., rank `0` on disconnected coalitions) without changing any feasible comparison.

---

## 5. Gate 3 / Downstream Caveats (Important for Novelty Check)

- `arXiv:1602.05342v2` (`AAMAS 2016`, `OA:W7124154260`) had `34` citers in Gate 1 and `S2` was rate-limited (`429`) in Gate 1.
- Gate 3 must thoroughly sweep:
  1. **Ayumi Igarashi's Oxford DPhil thesis** (*Coalition Formation in Structured Environments*, 2018) and any journal extension of `AAMAS 2016`;
  2. **All `34+` citers** and 2016–2026 literature on **strict core (`SCR`) stability in hedonic games on paths / trees / bounded treewidth** (e.g., Peters 2016 *AAAI* / *JAIR* on graphical hedonic games of bounded treewidth, Igarashi–Peters, Bullinger, Boehmer–Elkind, Hanaka–Igarashi, Waxman, Flammini–Monaco–Moscardelli, etc.) to verify that `NP`-completeness of `SCR` on paths with arbitrary preferences (allowing ties) has not already been published.
