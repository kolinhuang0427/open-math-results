# Gate 1 Independent Verification — `bollig-1007.4764-mixed-pdl-cfm`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero mathematical defects; 4 tiny wording/line/comment nits)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/TARGET.md) (32 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/PROOF.md) (161 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/verify.py) (363 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1007\.4764|bollig-1007|mixed-pdl' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1007.4764* targets/*bollig*` -> only `targets/bollig-1007.4764-mixed-pdl-cfm` (other `bollig-*` slugs are unrelated papers).

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/1007.4764` (`HTTP 200`) to `scratch/src_1007.4764/` and read `main.tex:310–585` and `main.tex:2349–2581` (`wc -c -l`: `2,581` lines, `124,077` bytes):
  - `main.tex:2568–2572` matches the quoted open question verbatim (expanding `\DLTL` to `\mathrm{PDL}`).
  - **Nit 1 (line vs byte offset):** `TARGET.md:10` and `PROOF.md:5` cite `main.tex:122290` (looks like a byte offset); actual line numbers are `main.tex:2568–2572`.
  - `main.tex:316–375` confirms MSC definition ($\le = (\proc \cup \msg)^*$, finite pasts, linearly ordered $V_p$, matched FIFO counts $|\lambda^{-1}(p!q)| = |\lambda^{-1}(q?p)|$).
  - `main.tex:380–465` confirms PDL syntax ($\proc, \msg, \{\alpha\}, ;, +, ^*$), test semantics, and global quantifier $\mathbb{A}\alpha$.
  - `main.tex:532–571` confirms classical CFMs ($n = 0$ auxiliary label bits), finite control message set $C$, finite local state sets $S_p$, global final state set $F \subseteq \prod_{p\in\cP} S_p$, and cofinal acceptance $\cofinal_\rho(p)$.

## 3. Mathematical Audit

- **Formula $\mathbb{A}\alpha_{\mathrm{conn}}$:** Valid local/global mixed-PDL formula over $\mathcal{P}=\{0,1,2,3\}$ (no intersection, no auxiliary bits).
  - **Nit 2 (minor wording, `PROOF.md:19`):** `PROOF.md:19` writes `$\Sigma = \Sigma_{\mathrm{act}} \sqcup \Sigma_{\mathrm{inact}}$`, though for $|\mathcal{P}|=4$ there are $|\Sigma| = 24$ letters and the two listed sets have $8 + 6 = 14$ letters (omitting the 10 unused letters $\{3!p, p?3, 2!0, 0?2, 2!1, 1?2\}$). Define $\Sigma_{\mathrm{inact}} := \Sigma \setminus \Sigma_{\mathrm{act}}$; all letters appearing in $M(G_A,G_B)$ and $U_\infty$ are unchanged.
- **Lemma 1 (Valid MSC & exact $N$-message cut):** Verified exact FIFO send/receive counts on every channel in both $W(G_A)$ and $U(G_B)$, unique `root = 2?0`, nonemptiness of all 4 processes in both halves, downward closure of $W(G_A)$, exact $N$ crossing messages $(a_k^{(T)}, r_k^{(T)})$ all on channel $(0,1)$, and strict timestamp monotonicity $\mathrm{ts}(u) < \mathrm{ts}(v)$ for every $\proc$ and $\msg$ edge (with $B = 10N+10$, $N \ge 2$).
  - **Nit 3 (timestamp range wording, `PROOF.md:83–91`):** Note that $W_3$'s events fit strictly inside $(10BT, 10B(2T+2))$ (since $(T+1)N + TN + 2T < 10B(T+2)$), ensuring $W_3$ precedes $U_3$; and $U_\infty$ places cycle $r$ at timestamps strictly above $\max(U_3) + 10r$ (with $p!3$ before $3?p$ inside each cycle). Acyclicity and finite pasts hold unconditionally.
- **Lemma 2 (Connectivity equivalence):** Maximal $\proc$-contiguous active blocks and $\msg$ edges form $N$ rails $R_1, \dots, R_N$ (with $\mathrm{root} \in R_1$), bridged by $\{b_i^{(t)}, b_j^{(t)}\}$ iff $\{i,j\} \in E_A$ (for $t<T$) or $E_B$ (for $t\ge T$). Thus $M(G_A,G_B) \models \mathbb{A}\alpha_{\mathrm{conn}} \iff G_A \cup G_B$ is connected (unchanged by inactive tail $U_\infty$).
- **Communication-complexity contradiction:** For $N = 2n$ ($n \ge 2$) and two bipartite perfect matchings $M_A, M_B$ between $X$ and $Y$ ($|X|=|Y|=n$), the simple union $([2n], M_A \cup M_B)$ is connected iff the $2$-regular multigraph $M_A \cup M_B$ is a single Hamiltonian cycle (any shared edge $\{x,y\} \in M_A \cap M_B$ forms an isolated size-2 component, disconnecting the simple graph since $2n \ge 4$). Runs of $\mathcal{A}$ on $M(M_A, M_B)$ (resp. $M(M_A, M_B)\cdot U_\infty$) decompose bijectively across the exact $2n$-message cut $(s_0,s_1,s_2,s_3, c_1,\dots,c_{2n}) \in S_0S_1S_2S_3 \times C^{2n}$ (with $\cofinal_\rho(p) = \{\rho(\max V_p^B)\}$ for finite MSCs and $\cofinal_\rho(p) = \cofinal_{\rho_B}(p)$ for infinite MSCs), yielding a one-message nondeterministic protocol covering all $1$-inputs with $|S_0S_1S_2S_3|\cdot |C|^{2n}$ monochromatic $1$-rectangles, i.e., $N^1 = O(n)$ (and extra processes $p\notin\{0,1,2,3\}$ add only a constant factor). Independently checked via `search_web` that Raz–Spieker (1995, *Combinatorica* 15(4):567–588; prelim *FOCS 1993*) establishes an $\Omega(n \log\log n)$ lower bound on the nondeterministic communication complexity of deciding whether two bipartite perfect matchings form a single Hamiltonian cycle (while the $0$-side has a trivial $2n$-bit cut protocol). Contradiction for large $n$.
- **Nit 4 (`verify.py:293–304` comment):** Comment says `All 3x3=9 pairs of bipartite perfect matchings on N=4`, whereas `all_matchings_4` actually lists all 3 general perfect matchings on $K_4$ (the 2 bipartite ones are `matchings_4`). Harmless.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_bollig10.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_bollig10.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `CLEAN-ROOM PASSED: total_msc_checks=99` (all 4 pairs $N=2$, all 64 pairs $N=3$, all $2\times 2$ bipartite + $3\times 3$ general perfect matchings $N=4$, and $3\times 6$ bipartite matchings $N=6$ checked against exact multigraph single-cycle, FIFO matching, `W_3 < U_3` timestamp bound, exact $N$-message $(0,1)$ cut, and active-subgraph BFS).
- **Finder `verify.py` AST audit:** `lines=363`, `imports=['ast', 'builtins', 'os']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/bollig-1007.4764-mixed-pdl-cfm/verify.py` (exit `0`):
  - `AST_CLEAN`
  - `PASS: total=91 connected=72 disconnected=19 (exhaustive N=2,3 + all matchings N=4 + N=4,5)`

## 5. Gate 2 Residuals (for `watch-4`)

- Confirm *LMCS* `6(3:16):1–31` (2010, `doi:10.2168/lmcs-6(3:16)2010`) VoR Open questions matches `arXiv:1007.4764` `main.tex:2568–2572`.
- Check citers (esp. Bollig, Kuske, Meinecke, Gastin, Genest, Muscholl, Lohrey, Madhusudan, Mukund, Narayan Kumar, Adsul, Aiswarya, Cyriac, Bouyer, Markey, Akshay, Majumdar, Zufferey, Abdulla) for any published transformation or impossibility result for mixed/zig-zag PDL to CFMs.
