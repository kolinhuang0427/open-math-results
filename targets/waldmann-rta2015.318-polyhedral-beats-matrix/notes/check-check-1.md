# Gate 1 Independent Verification — `waldmann-rta2015.318-polyhedral-beats-matrix`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T13:58Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (43 lines), `PROOF.md` (128 lines), `verify.py` (310 lines, 10,477 B), and `notes/novelty-gate2-watch-2.md` (`#1194`, Gate 2 `PASS`) exist; no `CONTESTED.md`.
- Local dedup: `targets/*waldmann*` contains only distinct `waldmann-rta2010.357-poly-srs-no-poly-matrix`; zero hits for `waldmann-rta2015` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.RTA.2015.318.pdf` (`16` pp., `CC-BY`, `doi:10.4230/LIPIcs.RTA.2015.318`) to `scratch/waldmann15/paper.pdf` and read pp. 1–16.
- Verbatim §5 remark (journal p. 325 / PDF p. 8, immediately after Example 19) matches `TARGET.md:18` and `PROOF.md:4` word-for-word:
  > "The previous example suggests that polyhedral interpretations are strictly more powerful than standard matrix interpretations (even when these are combined with other methods), but we currently have no proof."
- Definitions checked directly against the PDF: standard $d$-dim matrix interpretation (§2, p. 320), polyhedral interpretation (Def. 3, p. 321), domain certificate (Def. 9, p. 323), compatibility certificate (Def. 13, p. 323), termination theorem (Thm. 18, p. 324), standard embedding (Obs. 20, p. 325), basic DP ( §7, p. 327), `sup`-closedness (Thm. 27, p. 329), and ref. `[22]` Sternagel–Middeldorp (*RTA 2008*).

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Theorem 1(a) (polyhedral certificate for $\mathcal{R}_0 = \{f(x,x) \to f(a,b)\}$):** Verified exact. With $d=2, c=1, C=(1\ 1), B=(-1), n=(1,0)^\top, [a]=(1,0)^\top, [b]=(0,1)^\top, F_1=\bigl(\begin{smallmatrix}1&2\\0&0\end{smallmatrix}\bigr), F_2=\bigl(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\bigr), W_1=(1), W_2=(0), U_1=(2,0)^\top$:
  - Strictly monotone ($(F_1)_{1,1}=(F_2)_{1,1}=1$), upper-triangular $\{0,1\}$-diagonal, $\sup$-closed ($0 \le 1$ negative entries in $C$, Thm. 27).
  - Def. 9: $Cn+B=0 \ge 0$, $C[a]+B=0 \ge 0$, $C[b]+B=0 \ge 0$, $CF_1=(1\ 2) \ge (1\ 1)=W_1 C$, $CF_2=(1\ 0) \ge (0\ 0)=W_2 C$, $CF_0+B=(-1) \ge (-1)=(W_1+W_2)B$.
  - Def. 13: $\Delta_1 = \bigl(\begin{smallmatrix}2&2\\0&0\end{smallmatrix}\bigr) = U_1 C$, $\Delta_0 = (-1,0)^\top > (-2,0)^\top = U_1 B$.
  - Complexity $\mathrm{dc}_{\mathcal{R}_0}(s) \le 2s$: structural induction $([t])_1 \le 2|t|$, $([t])_2 \in \{0,1\}$ holds (for $u \neq b$ in $\mathcal{T}(\Sigma_0)$, $u_2=0$; for $u=b$, $u_1+2u_2=2=2|u|$; so $([f(u,v)])_1 \le 2|u|+2|v| < 2|f(u,v)|$).
- **Theorem 1(b) (standard matrix impossibility, all $d \ge 1$):** Verified exact. $\Delta_0 = -(F_1 a_0 + F_2 b_0) \le 0$ entrywise (even without monotonicity), contradicting $(\Delta_0)_1 \ge 1$.
- **Theorem 2 (5 extensions):**
  1. Translated orthant $v_0 + \mathbb{N}^d$: evaluating at $x = v_0$ gives $F_1(v_0-[a])+F_2(v_0-[b]) \le 0$ entrywise ($F_0$ cancels; even mapping $(v_0+\mathbb{N}^d)^2 \to v_0+\mathbb{N}^d$ forces $F_1, F_2 \ge 0$). Exact.
  2. Relative termination / iterative rule removal: single rule requires strict compatibility with $\mathcal{R}_0$, ruled out by Thm. 1(b). Exact.
  3. Basic DP + usable rules + all 6 arg filterings $\pi(f^\#) \in \{[1,2],[1],[2],[],1,2\}$: $\mathrm{DP}(\mathcal{R}_0) = \{f^\#(x,x) \to f^\#(a,b)\}$, $\mathrm{UR} = \emptyset$, $a,b$ are $0$-ary; all 6 cases fail at $x=0$ (or $v_0$). Exact.
  4. Nonnegative polynomials of any degree over $\mathbb{N}$ (or $v_0 + \mathbb{N}$): monotonicity + $[a],[b] \ge v_0$ yields $P(v_0,v_0) \le P([a],[b])$. Exact.
  5. Arctic matrices over $(\mathbb{N}\cup\{-\infty\})^d$: evaluating at $x=(-\infty,\dots,-\infty)^\top$ gives $[f(x,x)]_1 = (F_0)_1 \le \max((F_0)_1, (F_1\odot a_0)_1, (F_2\odot b_0)_1) = [f(a,b)]_1$. Exact.
- **Theorem 3 ($\mathcal{R}_k = \{f(x,x) \to f(s^k(0), s^k(1))\}$, all $k \ge 0$):**
  1. $A_k$ extends $A_0$ with $[s]=I_2, W_s=(1)$: valid Def. 9 & 13 certs, strictly monotone, upper-tri $\{0,1\}$-diag, $\sup$-closed, $\mathrm{dc}_{\mathcal{R}_k}(m) \le 2m$. Exact.
  2. Induction on $0 \le j \le k$: $\alpha_j(x) = g_1 = \mathrm{root}(u_j) = \mathrm{root}(v_j)$ produces $f^{(j+1)}(x,x) \to f^{(j+1)}(u_{j+1}, v_{j+1})$ in $\mathrm{rlab}^{j+1}(\mathcal{R}_k)$ with ground $u_{j+1}, v_{j+1}$ sharing their top $k-(j+1)$ unary symbols (note the algebra $\mathcal{A}_\Sigma$ is even valid under reachable-ground-root assignments, and adding any extra/Dec rules in $\mathrm{rlab}$ preserves the surviving strict rule). Groundness of $u_j, v_j$ is preserved under any argument filtering $\pi$, ruling out standard matrices and all Thm. 2 extensions (including iterative rule removal at any stage). Exact.
- **§5 Honest Scope Note:** Accurately discloses ground semantics, immediate SCC pruning of the lone non-cyclic DP pair, and $(k+1)$-step root-labeling separation.

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_waldmann15.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `THM1_OK terms=550 steps=398`, `THM2_SAMPLES_OK`, `THM3_RLAB_OK k=0..5`, `CLEANROOM_WALDMANN15_ALL_OK`.
  - Covers Defs. 9 & 13 certs + Thm. 27 `sup`-closedness for `R_0` and `R_k` (`k=0..6`), grid check (`0<=x1,x2<=10`), exhaustive ground `R_0` terms up to size `9` (`550` terms, `398` steps) and `R_k` (`k=0..3`) up to size `7`, sampled impossibility checks for Thm. 2 (including `6/6` arg filterings, degree `<=3` nonnegative polynomials, and arctic matrices over both `(-inf,...)` and `(0,-inf,...)` even when allowing `n >> -inf`), and full `rlab^j(R_k)` expansion with fresh dummy symbol `OTHER` verifying survival for `0<=j<=k<=5` and universal separation over all assignments at `j=k+1`.
- **Finder `verify.py` audit:**
  - Read all 310 lines. AST check: `imports: []`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/waldmann-rta2015.318-polyhedral-beats-matrix/verify.py`: exit `0`, `PASS Certificates: R_0 and R_k (k=0..5)`, `PASS Ground R_0 check: terms=102 (size<=7), steps=62`, `PASS Iterated root-labeling: ... 0<=j<=k<=4, separates at k+1`, `PASS Argument filtering structural obstruction: 6/6 cases checked`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits
1. `PROOF.md:89` (Thm. 2(5), arctic): phrases strict order as requiring $u_1 >_{\mathbb{N}} v_1$ ("in particular $u_1 \neq -\infty$"); note that Koprowski–Waldmann's arctic strict order also allows $n \gg -\infty$ for $n \in \mathbb{N}$ (and strict termination uses domain $\mathbb{N} \times (\mathbb{N}\cup\{-\infty\})^{d-1}$). The conclusion still holds unchanged in both variants because $v_1 \ge u_1$ rules out $n \gg -\infty$ too, and evaluating at $x=(0,-\infty,\dots,-\infty)^\top$ rules out $\mathbb{N}\times(\mathbb{N}\cup\{-\infty\})^{d-1}$.
2. `PROOF.md:116` (§5.1): writes $[t]_A \in D_A \subseteq \mathbb{N}^d$; strictly speaking Def. 3 defines $D_A \subseteq \mathbb{Q}^d$, so ground terms land in $D_A \cap \mathbb{N}^d$.
3. `PROOF.md:83` (Thm. 2(3)): mentions "target $\mathbb{N}^1$, i.e. $d = 1$, or any $d \ge 1$" — technically $F_1, F_2 \in \mathbb{N}^{1 \times d}$ for sort $O^2 \to \#$ (the $x=0$ proof is unaffected).
4. `verify.py:36,135`: unused helpers `mat_sub` and `term_size`.

## 6. Residuals for Gate 3
- Per Gate 2 (`notes/novelty-gate2-watch-2.md`): `3` unread `S2` citers (`I&C 2018`, `JAR 2018`, `CPP 2018`), `OpenAlex` after `$0` budget reset (`2026-12-25T04:40Z`), and G3 scope check on `R_0`/`R_k` SCC pruning relative to Waldmann's parenthetical "(even when these are combined with other methods)".
