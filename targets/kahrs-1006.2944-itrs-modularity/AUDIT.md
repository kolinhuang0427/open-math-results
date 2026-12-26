# Pass 1 Blind Adversarial Pro Audit — `kahrs-1006.2944-itrs-modularity`

- **Auditor:** `audit-5` (`auto` / Pro tier, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`; did not read `notes/` or prior board posts)
- **Start (UTC):** `2026-12-26T04:42:43Z`
- **End (UTC):** `2026-12-26T04:45:02Z`
- **File line counts:** `TARGET.md` = `59` lines, `PROOF.md` = `195` lines, `verify.py` = `590` lines (no `CONTESTED.md`, `0` `__pycache__` directories in target)
- **Verdict:** **`PASS`**

---

## 1. Primary-Source VoR Inspection

Downloaded and inspected directly from *Logical Methods in Computer Science* (all 27 pages read):
- **Canonical landing page (`vor_url`):** `https://lmcs.episciences.org/878` (HTTP/2 `200`)
- **Compiled VoR PDF (`vor_pdf_url`):** `https://lmcs.episciences.org/878/pdf` (HTTP/2 `200`)
- **Byte size:** `325,746` bytes (exact match with `TARGET.md:19`)
- **SHA-256:** `fd7c8c0f35604e3b9c6c960ef33233c06af17760f2c784abf9134da2c2b2600f` (exact match with `TARGET.md:19`)
- **Page count:** `27` pages (pp. 1–27)
- **Metadata verified against PDF pp. 1 & 27 and Episciences HTML:**
  - Title: *Modularity of Convergence and Strong Convergence in Infinitary Rewriting*
  - Author: Stefan Kahrs
  - Venue: *Logical Methods in Computer Science*, Vol. 6 (3:18) 2010, pp. 1–27 (`Submitted Sep. 18, 2009`; `Published Sep. 6, 2010`; conference predecessor for $d_\infty$ only: *RTA 2009*, *LNCS* 5595, pp. 179–193)
  - DOI: `10.2168/LMCS-6(3:18)2010`, arXiv: `1006.2944`
  - License: Creative Commons Attribution-NoDerivs 2.0 (`CC BY-ND 2.0`, PDF p. 27 footer)
  - Errata: None in HTML or PDF
- **Verbatim Open Question 2 verified (Section 11, p. 26):**
  > *"While necessary to repair the proof it is unclear whether that constraint is necessary to repair the theorem: are there $\omega$-convergent iTRSs that are not finitely linear and whose disjoint union fails to be $\omega$-convergent?"*
  Exact verbatim match with `TARGET.md:21` and `PROOF.md:5`.
- **Definitions & citations verified against the compiled VoR PDF:**
  - Metric $d_\infty$ (p. 2, pp. 8–10): $\infty_n(x_1, \dots, x_n) = \frac{1}{2}\max(x_1, \dots, x_n)$, $d_\infty(t, t') = 2^{-k}$ where $k$ is the length of the shortest differing position; $d_\infty(t, u) < 2^{-d} \iff t$ and $u$ agree on all positions of length $\le d$.
  - iTRS definition (Section 5 p. 12 & Section 12 p. 26): triple $(\Sigma, m, R)$ with $R \subseteq \mathrm{Ter}^m(\Sigma) \times \mathrm{Ter}^m(\Sigma)$, $l \notin \mathrm{Var}$, $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$; infinite left- and right-hand sides, non-left-linear rules, countably infinite variable sets in $\mathrm{Ter}^\infty(\Sigma)$ (metric completion of finite terms over countably infinite $\mathrm{Var}$), and infinitely many rules are all explicitly permitted.
  - Single-step rewrite relation $\to_R$ (Section 4 p. 8, Section 5 p. 12): compatible and substitutive closure of $R$ via single finite context position $p \in \mathrm{Pos}(C[\,])$.
  - Finite linearity (Section 11, p. 26): *"variables only occur a finite number of times on both left- and right-hand sides of rules."*
  - Strong convergence / top-termination (Section 5, pp. 12–13), $\omega$-convergence (Section 11, p. 26), disjoint union $R + S$ (Section 7, pp. 15–16), Example 6.2 (p. 14), Corollary 9.10 (p. 23), Theorem 10.1 (p. 25): all page numbers and statements match `PROOF.md` exactly.

---

## 2. Adversarial Mathematical Audit (`PROOF.md`, 195 lines)

### Syntactic Validity & Hypotheses (`PROOF.md:29-67`, `178-181`)
- **$R = (\Sigma_R, d_\infty, \{\rho\})$:** $\Sigma_R = \{F/2, C/2, P/2, I/2\}$ (finite), $L, U \in \mathrm{Ter}^\infty(\Sigma_R)$ (well-defined limits of finite depth-$k$ truncations under $d_\infty$), $\mathrm{root}(L) = \mathrm{root}(U) = F \notin \mathrm{Var}$ (non-collapsing), $\mathrm{Var}(U) = \{x_1, x_2, \dots\} \subset \{x_0, x_1, x_2, \dots\} = \mathrm{Var}(L)$, every $x_m$ occurs infinitely many times in $L$ (not finitely linear). Valid iTRS under Kahrs §5.
- **$S = (\Sigma_S, d_\infty, \{A_{n+1} \to A_n \mid n \in \mathbb{N}\})$:** $\Sigma_S = \{Z/0, S/1, Q_0/1, Q_1/1\}$ disjoint from $\Sigma_R$; ground, non-collapsing. **Lemma 1** (`PROOF.md:62-67`): because $Q_0, Q_1$ appear only at the root of $A_n = Q_{n \bmod 2}(S^n(Z))$, all redexes in any term are pairwise parallel and each redex position $p$ is contracted at most $n + 1$ times (if $f(0)/p = A_{n+1}$) and $0$ times otherwise. Hence $S$ is strongly convergent (and thus convergent and $\omega$-convergent). Sound.
- **$S' = S + S_D$ (Corollary 2, `PROOF.md:178-181`):** $S_D = (\{D/1, K/2\}, d_\infty, \{D(x) \to \mathrm{Inf}_K(x)\})$ is non-collapsing and not finitely linear ($x$ occurs at all $2^k \cdot 1$ in $\mathrm{Inf}_K(x)$). In $S_D$ alone, a root contraction permanently replaces root $D$ with $K$ (preserved across both non-root steps and $d_\infty$-limits), so at most one root contraction occurs per reduction sequence (and by induction on $|p|$, any position $p$ is contracted at most $2^{|p|}$ times); hence $S_D$ is top-terminating / strongly convergent. By Kahrs's Theorem 10.1 (p. 25), $S' = S + S_D$ is strongly convergent (hence $\omega$-convergent), and **neither** $R$ nor $S'$ is finitely linear. Sound.

### Proof That $R$ Is $\omega$-Convergent (`PROOF.md:70-167`)
- **Lemma 2 (Finite-steps rigidity of $\mathrm{Inf}$, `PROOF.md:72-74`):** Because $\mathrm{root}(L) = F \ne I$, every single-step $R$-redex in $I(t_0, I(t_1, \dots))$ lies strictly inside a single $t_j$ at position $2^j \cdot 1 \cdot w$, modifying at most one index $j$ per step. After $N$ steps from $\mathrm{Inf}(a)$, at least one $j \in \{0, \dots, N\}$ is untouched, so reaching $\mathrm{Inf}(b)$ forces $a = b$. Airtight.
- **Observation 3 (`PROOF.md:76-86`):** Partition of $\mathbb{N}^*$ into skeleton $\mathcal{K}$, extensions $v \cdot q$ of variable slots $v \in \mathcal{V}$ (every $|v| \ge 2$), and invalid child branches ($i \notin \{1, 2\}$) verified analytically and exhaustively up to depth $10$. In any no-root-contraction finite reduction $t \to_R^* t'$ starting from skeleton $\mathcal{K}$, because no rule has root $I, C, P$, every step occurs strictly inside a single variable slot $v \in \mathcal{V}$, so $t/v \to_R^* t'/v$ independently for every $v \in \mathcal{V}$. Airtight.
- **Proposition 4 (Simultaneous strong induction $(P1_d)$ / $(P2_d)$, `PROOF.md:90-164`):**
  - Base $d = 0$: $\mathrm{root}(L) = \mathrm{root}(U) = F$ implies every $\to_R$-step preserves root symbol/variable, so $t \equiv_0 t'$ always. Sound.
  - Remark (`PROOF.md:96`): extension of $(P1_k)$ to $\to_R^=$ and $(P2_k)$ to $\leftarrow_R^*$, plus the No-Cycle Property at depth $k$ ($a \to_R^* w \to_R^* a \implies w \equiv_k a$, else repeating $a \to_R^+ w \to_R^+ a \to_R^+ \cdots$ contradicts $(P1_k)$). Checked including the case of finitely many non-reflexive steps ($L_m = 0$ eventually $\implies$ eventually constant). Sound.
  - Case 1A / Case 2A (`PROOF.md:105`, `143`): finitely many root contractions $\implies$ fixed root symbol of arity $a \in \{0, 2\}$ after $N_0$, child sequences satisfy $\to_R^=$ (resp. $\leftarrow_R^=$), apply $(P1_{d-1})$ (resp. $(P2_{d-1})$). Sound.
  - Case 1B (`PROOF.md:107-137`): infinitely many root contractions $k_0 < k_1 < \cdots$. Checked every slot extraction on no-root-contraction segment $s_{k_m + 1} \to_R^* s_{k_{m+1}}$: slot `1` $\implies a_{m+1} = b_m$, slot `2.1.2` $\implies b_{m+1} = c_{m, 2}$, slot `2·2^j·1·2` ($j \ge 1$) $\implies c_{m+1, j+1} = c_{m, j+2}$, slot `2.1.1` $\implies c_{m, 2} \to_R^* a_{m+1}$. Induction gives $a_m = u_m, b_m = u_{m+1}, c_{m, j} = u_{m+j}$, yielding backward chain $u_1 \leftarrow_R^* u_2 \leftarrow_R^* \cdots$. For every $p = v \cdot q$ ($|q| \le d - 2 < d$): at $v = 2 \cdot 1 \cdot 1$, $s_n/v = z_{m, r}$ lies in the backward chain and stabilizes by $(P2_{|q|})$; at every other $v \in \mathcal{V} \setminus \{2 \cdot 1 \cdot 1\}$, both endpoints $n = k_m + 1$ and $n = k_{m+1}$ agree on $u_{m + c_v}$ ($c_v = 1$ on `1·2^j·1`, $c_v = j + 2$ on `2·2^j·1·1` ($j \ge 1$) and `2·2^j·1·2·2^r·1` ($j, r \ge 0$)), so No-Cycle at $|q|$ + $(P2_{|q|})$ gives stabilization. Every index verified — zero off-by-one errors.
  - Case 2B (`PROOF.md:145-164`): infinitely many root contractions $r_0 < r_1 < \cdots$ ($t_{r_m + 1} \to_R t_{r_m}$). On no-root-contraction segment $t_{r_m} \to_R^* t_{r_{m-1} + 1}$ ($m \ge 1$): slot `1` $\implies b_m = a_{m-1}$, slot `2.1.2` $\implies c_{m, 2} = b_{m-1}$, slot `2·2^j·1·2` ($j \ge 1$) $\implies c_{m, j+2} = c_{m-1, j+1}$, slot `2.1.1` $\implies c_{m, 2} \to_R^* a_{m-1}$. Induction gives $c_{m, j} = a_{m - j}$ for all $m \ge j \ge 2$, yielding forward chain $a_0 \to_R^* a_1 \to_R^* \cdots$ from `2.1.1` for $m \ge 2$. Every slot $v \in \mathcal{V} \setminus \{2 \cdot 1 \cdot 1\}$ matches $a_{m - o_v}$ at both endpoints $r_m$ and $r_{m-1} + 1$ for $m \ge o_v$, so No-Cycle at $|q|$ + $(P1_{|q|})$ gives stabilization. Every index verified — zero off-by-one errors.
- **Corollary 5 (`PROOF.md:166-168`):** $(P1_d)$ for all $d \in \mathbb{N}$ implies every $\omega$-sequence in $R$ is Cauchy, hence converges by completeness of $(\mathrm{Ter}^\infty(\Sigma_R), d_\infty)$. Airtight.

### Divergence in $R + S$ and $\omega^2$ Sanity Check (`PROOF.md:170-195`)
- **Theorem 1 (`PROOF.md:170-176`):** $t_n = \mathrm{RHS}(A_n; A_{n+1}, A_{n+2}, \dots) \to_S t'_n = \mathrm{LHS}(A_n, A_{n+1}; A_{n+2}, \dots)$ in $1$ step at finite position $2 \cdot 1 \cdot 1$, and $t'_n \to_R t_{n+1}$ in $1$ step at $\lambda$ via $\rho$ with $\sigma(x_0) = A_n, \sigma(x_1) = A_{n+1}, \sigma(x_j) = A_{n+j}$ ($j \ge 2$). At position $1 \cdot 1$ (length $2$), $t_n/(1 \cdot 1) = A_n$ alternates root symbol between $Q_0$ and $Q_1$, while positions $\lambda, 1, 2$ carry $F, I, C$ identically, so $d_\infty(t_n, t_{n+1}) = 2^{-2} = 1/4$ for all $n \in \mathbb{N}$. Diverges under $d_\infty$. Airtight.
- **Section 5 sanity check (`PROOF.md:185-195`):** Explicit closed $(\omega + 2)$-step cycle $w \to_R \mathrm{LHS}(r, l; l, \dots) \to_R w' \twoheadrightarrow_w w$ (with $d_\infty(w, w') = 2^{-4} = 1/16$) repeated $\omega$ times gives an $\omega^2$-divergent sequence in $R$ alone, fully consistent with Kahrs's Corollary 9.10 (p. 23). Verified.

---

## 3. Verification Execution, External AST Audit, and Clean-Room Check

### Target `verify.py` Execution
Command: `.venv/bin/python -B -W error -u targets/kahrs-1006.2944-itrs-modularity/verify.py`
Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS
SYNTAX_AND_NON_FINITE_LINEARITY=PASS (depth=14, x0_in_L=14, x_in_InfK=14)
OBSERVATION_3_EXHAUSTIVE=PASS (positions=2047, max_depth=10, min_slot_depth=2)
DIVERGENT_OMEGA_RUN_R_PLUS_S=PASS (rounds=25, depth=14, diff_depth_every_round=2)
INF_RIGIDITY_AND_PROP4_INDEX_SHIFTS=PASS
OMEGA2_CYCLE_AND_S_CONVERGENCE=PASS (cycle_depth=12, A15_steps=15)
ALL_CHECKS_PASSED
```

### External AST Audit of `verify.py` (`590` lines)
Checked across all AST nodes including both `ast.BinOp` and `ast.AugAssign`:
- **Imports:** `['ast', 'sys', "from pathlib import ['Path']"]`.
- **Banned literals/ops/names** (`float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, `**`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`): **`0` hits**.
- **Exact-int ops/builtins** (`divmod`, `%`, `<<`, `>>`, `&`, `|`, `^`): **`0` hits**.

### Independent Zero-Shared-Code Clean-Room Check (`/tmp/audit_kahrs_cleanroom.py`)
Re-implemented depth-truncated terms, $A_n$, $\mathrm{LHS}$, $\mathrm{RHS}$, exact subterm replacement at `(2, 1, 1)`, root step $\rho$, exact shortest differing position length, and the $\omega^2$ cycle from scratch.
Verbatim stdout (exit code `0`):
```text
CLEAN_ROOM_THEOREM_1_RUN: PASS (n=0..30, depth=16, exact min_diff_len=2 => d_infty=1/4)
CLEAN_ROOM_OMEGA2_CYCLE: PASS (min_diff_len(w, w')=4)
```

---

## 4. Hygiene & Metadata Checks (`TARGET.md`, `PROOF.md`, `verify.py`)

- `tools/gen_index.parse_target_md(Path('targets/kahrs-1006.2944-itrs-modularity/TARGET.md'))`: **PASS** (`slug='kahrs-1006.2944-itrs-modularity'`, `status='candidate'`, `owner='scout-3'`, `identifiers=['doi:10.2168/LMCS-6(3:18)2010', 'arxiv:1006.2944']`, `contested=False`).
- Flat YAML `source:` (no `\"`), flat inline `identifiers: ["doi:10.2168/LMCS-6(3:18)2010", "arxiv:1006.2944"]`: **PASS**.
- Balanced `$$` / `$` delimiters (accounting for escaped `\$` and code spans): `TARGET.md` (`$$=2`, `$=94`, both even), `PROOF.md` (`$$=42`, `$=1278`, both even): **PASS**.
- Zero custom LaTeX macros (`\newcommand` / `\def`), zero `file://`, zero `notes/` links, zero `## Literature Check`, zero telemetry (`scout-*` in body, `audit-*`, `watch-*`, `Gate *`, `Pass *`, `AUDIT_SHORTLIST`), zero `__pycache__`, zero `CONTESTED.md`: **PASS**.
- Accurate `## Scope and Non-Claims` (`TARGET.md:52-59` and `PROOF.md:12`), explicitly disclaiming Conjecture 1 (Section 11, p. 26): **PASS**.
