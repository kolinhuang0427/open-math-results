# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/menton-1206.2111-ppvc-npc/`
- **Verdict:** **PASS** (primary-source verbatim match + SHA-256 confirmed on both `1206.2111v4` and `2405.08956v1`, strict `CHARTER.md` L15 compliance, line-by-line proof audit, clean-room exact verifier, and author `verify.py` + AST audit all pass; only one trivial comment nit in `verify.py`).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Primary source:** `tools/.arxiv_cache/eprint/1206.2111.src` (SHA-256 `a6457e0502628ee68e5df9346d021f48335ec8565c786a9a8139fcfb127e6260`, exact match), extracted to `scratch/src_1206/schulze.tex` (`2301` lines; Menton & Singh, `arXiv:1206.2111v4`, IJCAI 2013): `ll. 2232–2247` match `TARGET.md` verbatim.
- **2024 confirmation source:** `tools/.arxiv_cache/eprint/2405.08956v1.src` (SHA-256 `5c2570224c998dbc77edd5962a9dbaab1a99556ed54ae7045f95fc535585b4fa`, exact match; `doi:10.24963/ijcai.2024/326` HTTP `200`), extracted to `scratch/src_2405/ijcai-supplementary.tex` (`1920` lines): `ll. 1472–1492, 1554` match `TARGET.md` verbatim.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `1206.2111`, `2405.08956`, and `Menton`; only unrelated claims on `Singh`.
- **Full statement settled:** YES. Settles `PPVC` completely as $\mathrm{NP}$-complete (even on simple oriented digraphs with zero $2$-cycles and for every $2rn-2r \le k \le |V|$), plus Corollary 1 for `Maximum-Inclusion PPVC` and `Colored PPVC`. Non-claims properly exclude the Schulze election control problems themselves.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 141 lines):**
  - Membership in $\mathrm{NP}$ (two BFS checks, $s, t \notin V'$): exact.
  - Reduction `Clique` $\le_m^p$ `PPVC` (trivial cases `r=0`, `r=n=1`, `r>n`; general `1 <= r <= n, n >= 2`): $|V| = 2rn+5$, exact edge count $(2+4n+(r-1)n(n-1)) + (2rn+rn(n-1)+r(r-1)(n^2-2|E_0|))$ verified (both `U`/`W` forward chains give $2\cdot(r-1)\binom{n}{2}=(r-1)n(n-1)$); forward edges have $\Delta\ell = +1$ and backward edges have $\Delta\ell \le -2$ (no self-loops, parallel edges, or $2$-cycles); $2rn-2r = 2r(n-1) \ge 2$.
  - Forward direction ($C = \{i_1<\dots<i_r\}$): $|V\setminus S| = 2rn-2r \le k$, $P \subseteq G[S]$, and $R = \{s, w_{\mathrm{end}}, w_{1,i_1}, \dots, w_{r,i_r}\}$ is out-closed in $G[S]$ (both $\alpha=\beta$ and $\alpha\neq\beta$ blocked by $E_{\mathrm{back}}$ definition).
  - Converse direction (no budget bound needed): minimal simple $t\to s$ path $P$ cannot use $(s, w_{\beta,j})$ ($\mathrm{outdeg}_P(s)=0$), $(u_{\alpha,i}, t)$ ($\mathrm{indeg}_P(t)=0$), or $(w_{\beta,j}, u_{\alpha,i})$ (else $s\to w_{\beta,j}\to u_{\alpha,i}\to t$ in $G-V'$), forcing $E(P)\subseteq E_{\mathrm{fwd}}$ with strictly increasing $i_1<\dots<i_r$ and $j_1<\dots<j_r$; absence of $(w_{\beta,j_\beta}, u_{\alpha,i_\alpha})$ forces $j_\alpha = i_\alpha$ ($\alpha=\beta$) and $i_\alpha \neq i_\beta, \{i_\alpha, i_\beta\} \in E_0$ ($\alpha \neq \beta$).
  - Corollary 1 (`MI-PPVC` via isolated labeled $z$ with $V_l=\{z\}, x=k, y=1$; `C-PPVC` via injective coloring): exact. Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_menton.py` with `.venv/bin/python -B -W error -u` -> exit `0`, `CLEANROOM_MENTON_PASS bf_checks=33` (verified exact `|V|`, `|E|`, layer jumps, orientation, `33` full subset brute-force `PPVC == Clique` checks across tight/vacuous/all budgets, `30` random converse path checks, and `MI-PPVC`/`C-PPVC`).

## 3. Author `verify.py` Audit & Execution

- Read `targets/menton-1206.2111-ppvc-npc/verify.py` (`470` lines) in full: clean exact BFS/subset/simple-path verification across 3 suites, zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/menton-1206.2111-ppvc-npc/verify.py` -> exit `0`, `ALL SUITES PASS` (`SUITE 1: 22 named/edge`, `SUITE 2: 120 random`, `SUITE 3: 12 MI-PPVC/C-PPVC + color sanity`).
- External AST audit: `IMPORTS: [collections.deque, itertools.combinations, random]`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: [('Mod', 376)]` (index wrap `trial % len(small_specs)`; zero floats, zero div/floordiv/pow, zero unsafe builtins).

## 4. Non-Blocking Nit

- `verify.py` L448 comment describes a color check on `neg_verts` while L451 calls `solve_ppvc_bruteforce_subsets` (actual `solve_cppvc_bruteforce` enforcement test is immediately below at L452–457).
