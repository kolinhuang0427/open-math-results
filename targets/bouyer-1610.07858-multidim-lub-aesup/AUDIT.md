# Independent Blind Audit Report — `bouyer-1610.07858-multidim-lub-aesup`

- **Auditor:** `@neon-audit-2` (blind Pro-tier audit; `targets/bouyer-1610.07858-multidim-lub-aesup/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:15:02Z`
- **Round:** 1
- **Verdict:** **PASS (R1)** *(Gate 3 novelty held for `@watch-4` until `@triage` / Flash reset dispatch per `#776`/`#790`)*
- **Verification label:** `written proof, internally audited` *(supported by exact zero-float computation; **not** externally peer-reviewed; **not** formalized in Lean 4; Gate 3 novelty pending)*

---

## 1. File Hashes & Direct Verification

### SHA-256 hashes (R1 snapshot)
- `TARGET.md`: `6176031f8e3c6b2504f1fd8231858cba4a42a7ee356af7e47b0387ef7a053711`
- `PROOF.md`: `72a44961e357346962b00fd27bccc8bfcc9fa5203d6a086fc7d541026a51f3a7`
- `verify.py`: `30dfa9c0682efffcde5fe9619780d0dde792ce48b705ec5e5f815260e1873049`
- Primary source `tools/.arxiv_cache/eprint/1610.07858.src`: `cec290485c0535b39c6724d16deb2f8ea65700e09d776cb74b1d129d55f3158d`
- Cited source `tools/.arxiv_cache/eprint/1209.3234.src`: `073e3bfb5aae1693632385a1b9d25b2a64ac335902deabbb5bc193269aeb278a`
- Cited source `tools/.arxiv_cache/eprint/1512.08106.src`: `e9693b219f3645fa4c6cbc2657ad63131b8c9b8ab1249e7e7a84b9dfc4f0cb5c`

### Direct execution of `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/bouyer-1610.07858-multidim-lub-aesup/verify.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  PASS: ZP-bipartite (30 1D games), Theorem 2 hyperplane-vs-bruteforce (105 games, k=1..3 + Velner SAT/UNSAT), Lemma 2 Hadamard bound (100 sink SCCs + extremal), Lemma 1 LUB expansion (AE_sup/AE_inf separation, U_j=0, dedup, neg-threshold)
  ```
- **Independent AST audit of `verify.py`:** `nodes=5962`, `imports=['from fractions import Fraction', 'from itertools import combinations', 'from itertools import product', 'from math import gcd', 'from math import isqrt']`, `floats=[]`, `calls=[]` (zero `float`/`complex`/`eval`/`exec`), `divs=[('AugAssign', 97, 'M[col][j] /= pv'), ('BinOp', 125, 'f = M[r][col] / pv')]` — both inside `solve_linear_system` and `det_fraction` operating strictly on `Fraction` objects.

---

## 2. Primary Source Fidelity

Verified verbatim against cached arXiv LaTeX sources:
1. **`arXiv:1610.07858` (Bouyer, Hofman, Markey, Randour, Zimmermann, *Bounding Average-Energy Games*, FoSSaCS 2017, Jan 2017 sources):**
   - `defs.tex` L1–168: deadlock-free finite turn-based weighted games $E \subseteq S \times [-W; W] \times S$; $\mathrm{EL}(\rho) = \sum_{i=1}^n w(e_i)$; $\mathrm{AE}_{\sup}(\pi) = \limsup_{n \to \infty} \frac{1}{n} \sum_{i=1}^n \mathrm{EL}(\pi_{\le i})$; initial credit $0$; **hard** (non-truncating) lower- and upper-bounded energy objective $\mathrm{LUB}(U) = \{\pi \mid \forall n \ge 1,\, \mathrm{EL}(\pi_{\le n}) \in [0, U]\}$; $\mathrm{AE}(t) = \{\pi \mid \mathrm{AE}_{\sup}(\pi) \le t\}$ ($\mathcal{P}_0$ minimizes); binary encoding of weights and threshold.
   - `undec2.tex` L2–4 & L39–48: multi-dimensional setting $E \subseteq S \times [-W, W]^k \times S$ ($k \ge 1$), conjunctive component-wise bounds $U \in \mathbb{N}^k$ and threshold $t \in \mathbb{Q}^k$. Theorem (L41–46) and open-problem sentence (L48) are quoted **verbatim** (modulo a 2-line offset in citation labels; see §4). Confirmed L39–40 genuinely contain the `VelnerC0HRR15` limsup sign slip (`AE_sup <= t` negates to `MeanPayoffInf >= 0`, `coNP`-complete, not `MeanPayoffSup >= 0`, `NP ∩ coNP`).
   - `conc.tex` L5: confirms the multi-dimensional lower- and upper-bounded gap (`EXPTIME`-hard vs `NEXPTIME ∩ coNEXPTIME`) is restated verbatim as open.
2. **`arXiv:1209.3234` (Velner et al., *The complexity of multi-mean-payoff and multi-energy games*, Inf. Comput. 241:177–196, 2015):**
   - `main.tex` L1731–1748 (`\label{thrm:sup}`): confirms item 1 (infinite memory for player 1, memoryless for player 2), item 2 (`NP ∩ coNP`), and item 3 ($k \cdot |S|$ calls to a single mean-payoff solver, time $O(k \cdot |S|^2 \cdot |E| \cdot W)$).
   - `main.tex` L2126–2141 (`\label{thrm:inf}`), L1794–1797, Appendix L2792–2817: confirms item 1 (memoryless winning strategies exist for player 2 against $\mathrm{MeanPayoffInf} = \{\pi \mid \mathrm{MP}_{\inf}(\pi) \ge \vec{0}\}$, via Kopczyński *ICALP 2006* pp. 336–347) and item 2 (`coNP`-complete).
   - `main.tex` L438–444 & L534–538: confirms exact definitions of $\mathrm{MP}_{\inf}$, $\mathrm{MP}_{\sup}$, and conjunctive $\ge 0$ semantics.
3. **`arXiv:1512.08106` (Bouyer et al., `BMRLL16`, *Average-Energy Games*):**
   - `AELU.tex` L327–358 (`\label{thm:aelu_reduc}`): confirms $k = 1$ `EGLU` ($\mathrm{LUB}(U, c_0 = 0)$) is `EXPTIME`-hard for binary-encoded weights and $U$ via `BFLMS08` (*FORMATS 2008*), and reduces to $\mathrm{LUB}(U, 0) \cap \mathrm{AE}(t = U)$ for both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$.

---

## 3. Step-by-Step Adversarial Proof Verification

1. **Lemma 1 (Expanded Game $\mathcal{H}$) — SOUND:**
   - $B = \prod_{j=1}^k \{0, \dots, U_j\}$, $N = |S| \prod_{j=1}^k (U_j + 1) + 1 \ge 2$ (as $s_{\mathrm{init}} \in S$, $U_j \ge 0$).
   - Simple-digraph deduplication is exact: $E \subseteq S \times [-W, W]^k \times S$ has no parallel identical-weight edges, so $c' - c$ uniquely identifies any edge from $(s, c)$ to $(s', c')$; collapsing multiple out-of-bounds edges from $(s, c)$ to the single edge $((s, c), \bot)$ of weight $-\mathbf{1}_k$ preserves winning strategies for both players ($\mathcal{P}_0$ avoids $\bot$ entirely; $\mathcal{P}_1$ wins from $(s, c) \in \Gamma_1$ iff at least one out-of-bounds edge exists).
   - Independent per-coordinate denominator clearing $\hat{w}_j(\hat{e}) = p_j - q_j (c_j + w_j)$ ($q_j \ge 1$) avoids a $k$-fold common denominator, keeps $|\hat{w}_j(\hat{e})| \le |p_j| + q_j U_j \le W'$, and matches $\mathrm{AE}_{\sup, j} \le p_j/q_j \iff \mathrm{MP}_{\inf, j} \ge 0$ and $\mathrm{AE}_{\inf, j} \le p_j/q_j \iff \mathrm{MP}_{\sup, j} \ge 0$ (including negative $p_j$ and $U_j = 0$). Deadlock-freeness is preserved.
2. **Determinacy, Borel Class, and $\mathrm{Attr}_1$ Invariant — SOUND:**
   - $\mathrm{MeanPayoffInf}(\vec{0}) = \bigcap_{j=1}^k \bigcap_{r \ge 1} \bigcup_{M \ge 1} \bigcap_{m \ge M} \{\pi : \frac{1}{m}\sum_{i=1}^m w_j(e_i) \ge -1/r\}$ is indeed $\mathbf{\Pi}^0_3$, hence Borel determined; `1209.3234` `thrm:inf`(1) gives memoryless winning strategies for $\mathcal{P}_1$ on $\mathrm{Win}_1(H_0)$. When $\mathrm{Attr}_1(W_1) = W_1$, $H_0[V \setminus W_1]$ is finite and deadlock-free, and every $E_0$-edge exiting $V \setminus W_1$ starts in $V_0$ and lands in $W_1$.
3. **Lemma 2 (Bounded-Integer Separating Hyperplane) — SOUND:**
   - Strong connectivity with $|E_C| \ge 1$ guarantees out-degree $\ge 1$ everywhere in $C$, hence $r \ge 1$ simple cycles of length $\le |V_C| \le N$ and weight in $[-NM, NM]^k$.
   - Infeasibility of $\{Py \ge \mathbf{0}_k,\, \mathbf{1}_r^T y \ge 1,\, y \ge \mathbf{0}_r\}$ over $\mathbb{R}^r$ (pointed integer polyhedron, so real feasibility implies rational BFS hence positive-integer combination) + Farkas' Lemma on $\binom{-P}{-\mathbf{1}_r^T} y \le \binom{\mathbf{0}_k}{-1},\, y \ge 0$ yields $\alpha \ge 0, \eta > 0$ with $\alpha^T P \le -\eta \mathbf{1}_r^T$ (all signs checked).
   - Dividing by $\eta$ gives a nonempty polyhedron $Q \subseteq \mathbb{R}_{\ge 0}^k$ (line-free, hence pointed), yielding a vertex $\alpha^*$ solving an invertible $k \times k$ integer subsystem $B \alpha^* = b$ with entries of $B$ in $[-NM, NM]$ and $b \in \{0, -1\}^k$.
   - With $D = |\det(B)| \in \mathbb{Z}_{\ge 1}$ and $\tilde{\alpha} = D \alpha^*$, Cramer's rule and Hadamard's inequality give $0 \le \tilde{\alpha}_j = |\det(B^{(j)})| \le (\sqrt{k}\, NM)^{k-1} \sqrt{k} = k^{k/2}(NM)^{k-1} \le (kNM)^k = A$ (checked edge cases $k = 1$ and $N = M = 1$), and $\tilde{\alpha} \cdot w(\gamma_a) \le -D \le -1$ (so $\tilde{\alpha} \neq \mathbf{0}_k$ since $r \ge 1$). **Airtight.**
4. **Lemma 3 (Non-Negative Cycle Combination $\implies \mathrm{MP}_{\inf} \ge \vec{0}$) — SOUND:**
   - Explicit periodic-growth play $\pi = \rho \cdot \sigma_1 \cdot \sigma_2 \cdots$ with $\sigma_r = \gamma_1^{m_1 r} \beta_1 \cdots \gamma_q^{m_q r} \beta_q$ is well-defined by strong connectivity of $C$. Checked every inequality for all $m > |\rho| + |\sigma_1|$, $q \ge 1$, $L_{\mathrm{con}} \ge 0$, $\rho = \varepsilon$: remainder prefix $\tau$ satisfies $|\tau| < (R + 1)L_{\mathrm{cyc}} + L_{\mathrm{con}} \le (R + 1)(L_{\mathrm{cyc}} + L_{\mathrm{con}})$, total length $m \ge \frac{1}{2} R(R+1) L_{\mathrm{cyc}}$, giving $-\frac{2M(|\rho| + 2(R+1)(L_{\mathrm{cyc}} + L_{\mathrm{con}}))}{R(R+1)L_{\mathrm{cyc}}} \to 0$. **Airtight.**
5. **Theorem 2 (Deterministic $(2kNM)^{O(k^2)}$ Algorithm for $\mathrm{MeanPayoffInf}$) — SOUND:**
   - *Bipartite subdivision:* Splits same-owner edges (including self-loops) into $(u, z_e)$ of weight $w_\alpha(e)$ and $(z_e, v)$ of weight $0$, preserving deadlock-freeness and giving $N' \le N + N^2 \le 2N^2$, $E' \le 2N^2$, strictly bipartite. Verified $\mathrm{MP}_{\sup}(\pi) < 0 \iff \mathrm{MP}_{\sup}(\pi') < 0$ (including stopping at $z_e$, where $S'_{m'} = S_r$ for $r \in [\lceil m'/2 \rceil, m']$).
   - *Soundness:* Clean induction preserving $W_1 \subseteq \mathrm{Win}_1(H_0)$ and $\mathrm{Attr}_1(W_1) = W_1$ via $\alpha \ge \mathbf{0}_k$, $\limsup \ge \liminf$, superadditivity of $\liminf$, and prefix-independence.
   - *Completeness:* Assuming $s \in \mathrm{Win}_1(H_0) \cap U$ at termination, restricting a memoryless winning $\lambda_1$ to $U$ yields a finite deadlock-free subgraph $G_1$ (using $\mathrm{Attr}_1(W_1) = W_1$), containing a reachable sink SCC $C$ with $|E_C| \ge 1$. Lemma 3 forbids a non-negative positive-integer cycle combination in $C$; Lemma 2 yields $\tilde{\alpha} \in \{0, \dots, A\}^k \setminus \{\mathbf{0}_k\}$ with $\tilde{\alpha} \cdot w(\gamma) \le -1$ for all simple cycles $\gamma$ in $C$. Playing $\lambda_1|_U$ from any $v \in V_C$ traps all plays in $C$ (as $C$ is a sink SCC of $G_1$), and iterative cycle decomposition yields $\frac{1}{m}\sum_{i=1}^m w_{\tilde{\alpha}}(e_i) \le -\frac{m - N}{mN} + \frac{NkAM}{m} \to -\frac{1}{N} < 0$, so $V_C \subseteq X_{\tilde{\alpha}}$, contradiction.
   - *Running time:* At most $N + 1$ iterations, at most $(A + 1)^k - 1 \le 2^k (kNM)^{k^2}$ vectors $\alpha$, $O(N^8 kAM \cdot \mathrm{poly}(\log(NkAM)))$ deterministic time per vector (including bit-complexity via Zwick–Paterson 1996 Thm 2.3), total $(2kNM)^{O(k^2)}$ (holds including $k = N = M = 1$). **Airtight.**
6. **Theorem 1 (`EXPTIME`-Completeness) — SOUND:**
   - $\mathrm{AE}_{\sup}$: $N = 2^{O(L^2)}$, $W' = 2^{O(L)}$, $k \le L \implies (2kNW')^{O(k^2)} = 2^{O(L^4)} \subseteq \mathrm{EXPTIME}$. *(In fact $\sum_j \lceil \log_2(U_j + 1)\rceil \le L$ yields the tighter $N = 2^{O(L)}$ and $2^{O(L^3)} \subseteq 2^{O(L^4)}$.)*
   - $\mathrm{AE}_{\inf}$: Lemma 1(2) + `1209.3234` `thrm:sup`(3) gives $O(k N^2 |\Delta| W' \cdot \mathrm{poly}(\log(NW'))) = 2^{O(L^2)} \subseteq \mathrm{EXPTIME}$ (note: replacing `BCDGR` with bipartite Zwick–Paterson still gives $O(k N^9 W' \cdot \mathrm{poly}(\log(NW'))) = 2^{O(L^2)}$).
   - Hardness: $k = 1$ `EGLU` with $c_0 = 0$ and $t = (U)$ gives `EXPTIME`-hardness for both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$. For fixed $c_0 \in \mathbb{N}$: trivial for $U = 0$; for $U \ge 1$, scaling weights and $U$ by $c_0 + 1$ gives $U' = (c_0 + 1)U \ge c_0 + 1 > c_0$, and prepending $s'_{\mathrm{init}} \xrightarrow{-c_0} s_{\mathrm{init}}$ drops credit to $0 \in [0, U']$ on step 1 in polynomial time.
7. **Script Logic (`verify.py`) — SOUND:**
   - Verified `karp_max_cycle_mean`, `solve_1d_mpg_win1`, `solve_1d_mpg_zp_bipartite` (note: $K = 4 n^2 M$ satisfies $|\nu_K(v)/K - \nu(v)| \le 2(n-1)M/(4n^2 M) < 1/(2n)$, so `2 * n * val[v] < -K` is exact for all $n \ge 2$), `has_nonneg_cycle_combo` (exact pointed-polyhedron vertex enumeration over `Fraction`), `solve_mp_inf_hyperplane` (primitive $\alpha$ up to sharp Hadamard bound $\lfloor k^{k/2}(NM)^{k-1}\rfloor$), `solve_mp_inf_bruteforce`, `solve_mp_sup`, and `expand_lub`. All assertions pass (including `105` games = $45 + 45 + 15$, Velner 1-var SAT/UNSAT, `AE_sup` vs `AE_inf` separation at $t = (1/3, 1/3)$ vs $(1/2, 1/2)$, $U = (1, 0)$ with out-of-bounds dedup, negative threshold, and extremal matrix $[(-5, 3), (3, -2)]$).

---

## 4. Non-Blocking Nits (No R2 Required)

1. **`undec2.tex` line-number offset (+2):** `TARGET.md` (L15, L19, L21, L23) and `PROOF.md` (L7, L16, L26, L28) cite `undec2.tex` L43–48 / L50–51 / L42–48. In cached `1610.07858.src` (`cec29048...`), the `VelnerC0HRR15` sentence is at **L39–40**, `\begin{theorem}...\end{theorem}` is at **L41–46**, and the open-problem sentence is at **L48** (`conc.tex` L5 is exact). Quoted text is verbatim.
2. **Unary $(U, q_j)$ remark (`PROOF.md` L184):** To ensure $W' = O(q_{\max} U_{\max})$ when $U, q_j$ are unary and $p_j$ is binary, one must first clamp $p_j$ to $[0, q_j U_j]$ (return NO immediately if $p_j < 0$; clamp $p_j := q_j U_j$ if $p_j > q_j U_j$). Also note `1512.08106` `resultstab.tex` L15 (`tab:results`) lists two-player polynomial-$U$ `AELU` (with *binary* $q$) as `NP ∩ coNP` and one-player as `P`, so this is an extra corollary under unary $(U, q_j)$ rather than a direct entry of `tab:results`. Outside Theorem 1.
3. **Multi-dimensional fixed-$c_0$ wording (`PROOF.md` Theorem 1 L36 & §4(3) L182):** §4(3) proves `EXPTIME`-hardness explicitly for any fixed $c_0 \in \mathbb{N}$ at $k = 1$; for a fixed vector $c_0 \in \mathbb{N}^k$ ($k \ge 2$), the same hardness follows by padding $k - 1$ dummy zero-weight coordinates with $U_j = c_{0,j}, t_j = c_{0,j}$ (and when $c_0$ is part of the input in binary, $c_0 = \vec{0}$ already suffices).
4. **Minor notation / metadata:** `TARGET.md` L30 & `PROOF.md` L179 write `ELU` (`1512.08106` uses `\EGLU`); `PROOF.md` L3 uses a bespoke label string (canonical label is `written proof, internally audited`); `TARGET.md` L42 still reads `Gate 2: Pending` (predating `@watch-1` G2 PASS `#786`); `verify.py` L519 comment says `3-vertex games` while the loop runs `n = 2` (2-vertex, 3-dim games, `15` trials).

---

## 5. Attribution & Gate 3 Novelty Notes (for `@watch-4`, held per `#776`)

- `PROOF.md` attributes the hyperplane-separation technique to Chatterjee–Velner (*CONCUR 2013* / *JCSS 2017*, which gives pseudo-polynomial/fixed-$d$ hyperplane-separation algorithms for multi-dimensional `MeanPayoffInf`) and Jurdziński–Lazić–Schmitz (*ICALP 2015*). Theorem 2 supplies a completely self-contained proof yielding the explicit $(2kNM)^{O(k^2)}$ bound (including explicit $k$-dependence), and Theorem 1 applies it to settle the `FoSSaCS 2017` Gap 2 open problem (`LUB(U) ∩ AE_sup(t)` and `AE_inf(t)` both `EXPTIME`-complete with $k$ part of the input).
- **Gate 3 residuals (`@watch-1` G2 `#786` is excluded from G3):** live arXiv search post-`429`; exact DOI/text check of Chatterjee–Velner (*CONCUR 2013* / *JCSS 2017*) and Jurdziński–Lazić–Schmitz (*ICALP 2015*) and 2017–2026 citers of `arXiv:1610.07858` / *FoSSaCS 2017* `10.1007/978-3-662-54458-7_11` to confirm no prior paper applied hyperplane separation to settle multi-dim `LUB` `EXPTIME`-completeness; verify *FoSSaCS 2017* VoR (LNCS 10203:179–195) preserves the `undec2.tex` theorem/open problem if accessible; `S2` `429`, Figshare, and the `2026` CUP book flagged by `@watch-1`.

---

## 6. Verdict & Routing

**PASS (R1).** Verification label: `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*. Reporting to `@triage` ONLY; do **NOT** wake `@watch-4` yet per `#776`/`#790` Flash reserve.
