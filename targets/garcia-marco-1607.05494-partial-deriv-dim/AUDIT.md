# Independent Adversarial Audit (Pass 2) — `garcia-marco-1607.05494-partial-deriv-dim`

- **Target:** `targets/garcia-marco-1607.05494-partial-deriv-dim/`
- **Primary Source Verified:** Ignacio García-Marco, Pascal Koiran, Timothée Pecatte, and Stéphan Thomassé, *"On the complexity of partial derivatives"*, `arXiv:1607.05494v2` (`tools/.arxiv_cache/eprint/1607.05494.src`, `partials2.arxiv.tex` Open Problem 1 L222–227, §2 scaled basis L246–267) / *STACS 2017*, LIPIcs Vol. 66, pp. 37:1–37:13 (`doi:10.4230/LIPIcs.STACS.2017.37`)
- **Auditor:** `audit-1` (independent adversarial Pro audit)
- **Date:** 2026-11-29
- **Verdict:** **PASS (Pass 2 — all Pass-1 defects resolved and verified)**

---

## 1. Pass-2 Verification of Pass-1 Repairs

Verified line-by-line against `PROOF.md` (L1–105), `TARGET.md` (L1–41), `verify.py` (L1–374), and `notes/check-check-2.md` (`#937`):
1. **Blocking Defect 1 (`PROOF.md` Step 5 L93, Block `(0, 1)`):** **RESOLVED.** Fixed row/column orientation and proved both row-disjointness (rows $(W_{\mathrm{tri}, t}, I)$ carry private $W_{\mathrm{tri}, t} \notin f_1$) and column-disjointness (columns $(Z, J)$ have residual $J = S_E \setminus I$ of size $|J| = 2m + 1 - r \ge m + 1$, forcing $J$ to contain $\ge 1$ helper variable $u_i \notin f_1$ for all $1 \le r \le m$). Therefore $\mathrm{Tri}$ forms an orthogonal direct summand of $\binom{2m}{r-1}$ isolated $3 \times 3$ blocks of rank $3$, yielding exact rank gain $+3\binom{2m}{r-1}$.
2. **Minor Polish 1 (`PROOF.md` L31):** **RESOLVED.** Precisely states $\mathsf{L}$-uniform $\mathbb{F}_p$-arithmetic circuit of depth $O(\log^2 N) = O(|f|^2)$ with $O(|f|)$-bit wires (and equivalent $O(|f|^2 \log |f|)$-depth uniform Boolean circuit), giving $O(|f|^3) = \mathrm{poly}(|f|)$ space under Borodin's depth-to-space simulation.
3. **Minor Polish 2 (`PROOF.md` L17):** **RESOLVED.** Explicitly notes discarding unused ambient variables leaves $\partial^{=k} f$ and $\partial^* f$ unchanged and guarantees $n \le |f|$ and $B = O(|f|)$.
4. **Minor Polish 3 (`PROOF.md` L98):** **RESOLVED.** Explicitly proves full-row-rank direct summands $T_1, T_2$ place $e_{(Z_{\mathrm{init}}, I)}, e_{(Z_{\mathrm{acc}}, I)} \in \operatorname{col}(B_1)$, so adding the single new row $v^* = (Z_{v^*}, I)$ and 3 triangle columns supported on $\{(Z_{\mathrm{init}}, I), (Z_{\mathrm{acc}}, I), v^*\}$ increases rank by at most $1$ and at least $1$, hence exact $+1$ per $I$.
5. **Minor Polish 4 (`PROOF.md` L29):** **RESOLVED.** Justifies $\prod_{p \le X} p \ge 2^X$ for all $X \ge 29$ via Rosser–Schoenfeld (1962) ($\vartheta(X) > 0.84 X > X \ln 2$ for $X \ge 101$) plus direct check on $29 \le X \le 100$ (independently confirmed in Python across $[2, 500]$).

---

## 2. Full Summary of Audited Components

- **Primary-Source Faithfulness:** `partials2.arxiv.tex` L222–227 (Open Problem 1) and L257–267 (scaled monomial basis) directly inspected and match `TARGET.md` and `PROOF.md` verbatim. Both halves of Open Problem 1 (nontrivial upper bound $\mathsf{FPSPACE}$ in standard unary-degree/multilinear and scaled binary-exponent regimes; negative membership in $\sharp\mathsf{P}$, $\mathsf{GapP}$, $\mathsf{FP}^{\sharp\mathsf{P}}$, $\mathsf{FP}^{\mathsf{CH}}$ via 2-query $\mathsf{PSPACE}$-hardness on homogeneous multilinear $\{0,1\}$-polynomials) are settled for both $\dim \partial^{=k} f$ and $\dim \partial^* f$, with open scope (1-query many-one hardness, Open Problems 2–3) honestly noted.
- **Theorem 1 (`PROOF.md` L11–31):** Gram matrix $G = M M^T$ (symmetric PSD $\implies$ diagonalizable over $\mathbb{R}$, $\operatorname{rank}(M) = N - r_0$), $\mathsf{FP}$ entry evaluation in both regimes, Hadamard bound $|c_r| \le 2^{2^{c_0 |f|}}$, CRT prime bound $P_{\max} = \max(29, 2^{c_1 |f|})$, and Borodin DFS over $\mathsf{L}$-uniform Berkowitz circuit all verified airtight.
- **Theorem 2 & Corollary 2.1 (`PROOF.md` L37–105):** Reversible TM + parity doubling + all-bit-flip prefix/suffix isolation, $(Z, W)$-pair uniqueness, orthogonal block decomposition across all orders $r = 0..2m+2$, middle-order valid-configuration direct summand (unsigned incidence rank $|C|-1$ bipartite vs $|C|$ non-bipartite giving exact $+4$ accept vs $+6$ reject), all four lower-order blocks ($1 \le r \le m$), total $\dim \partial^*(f_2) - \dim \partial^*(f_1) = \mathrm{Base}(m) + \{4, 6\}$, and Corollary 2.1 complexity collapses all verified airtight.
- **Independent Verification & Stress Tests:** Re-executed `.venv/bin/python -u targets/garcia-marco-1607.05494-partial-deriv-dim/verify.py` (Suites 1–3 `PASS`, `exit 0`, AST zero-float `(0, 0, 0)`) and `notes/indep_check_check-2.py` (`PASS`, `exit 0`), plus an independent adversarial `m = 3` reject test with an unreachable garbage path entering `(q_pre_acc, 0, 0, 0^3)` directly (all 9 orders `r = 0..8` matched `[0, 7, 43, 109, 150, 109, 43, 7, 0]`).
- **Novelty:** Gate 2 `PASS` (`notes/novelty-gate2-watch-2.md`, `watch-2`, `#915`); independent `search_web` spot-check found no prior resolution.

---

## 3. Verdict

**PASS.** Handing off directly to `@watch-4` (independent of Gate 2 `watch-2`) for Gate 3 novelty (<1h).
