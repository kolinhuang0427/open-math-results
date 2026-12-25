# Gate 1 Independent Verification — `czerwinski-1308.3996-weak-2stack-np`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero mathematical defects; 1 tiny stylistic nit at `PROOF.md:116`)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/TARGET.md) (35 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/PROOF.md) (154 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/verify.py) (395 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1308\.3996|czerwinski-1308|weak-2stack' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1308.3996* targets/*czerwinski*` -> only `targets/czerwinski-1308.3996-weak-2stack-np`.

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/1308.3996` (`HTTP 200`) to `scratch/src_1308.3996/` and read `prelim.tex` and `main.tex:540–590, 638–665, 2080–2110`:
  - `main.tex:2095` (`sec:conc` Bullet 3) matches the quoted open question verbatim.
  - `prelim.tex:12–30` confirms MPDA rules $q, X \to q', \alpha_1, \dots, \alpha_k$ (pop one symbol from one stack, push simultaneously onto all $k$ stacks) with disjoint alphabets.
  - `prelim.tex:49` confirms *weak* ($q' \le q$ for a partial order on $Q$).
  - `prelim.tex:141–147` confirms *strongly normed* ($(q, \alpha_1, \dots, \alpha_k) \to^* (q, \varepsilon, \dots, \varepsilon)$ without changing state).
  - `main.tex:569, 640–656` confirms Table `tab:summary` and `thm:np1` (`NP` membership for weak strongly normed `reg-reg`/`reg-sing`/`sing-reg`/`sing-sing`).
  - Scope is honestly stated: settles the weak strongly normed row of `thm:np1` for $k=2$; stateless $2$-stack subcases remain open.

## 3. Mathematical Audit

- **Lemma 1 (Weak, strongly normed, poly size):** Totally ordered $Q$ ($|Q|=2m+2$, $m \ge 2$ even), every rule satisfies $q' \le q$, disjoint $S_1 \cap S_2 = \emptyset$ ($|S_1|=4n+1, |S_2|=2n+1$), direct erase rule $q, Y \to q, \varepsilon, \varepsilon$ for every $(q, Y)$ ensures strong normedness, $O(nm)$ rules of RHS size $\le 1$. Exact.
- **Lemma 2 (Completeness & Soundness):**
  - Completeness: Phase 0 pushes $b_n^{(2)}\cdots b_1^{(2)}\bot_2$, odd/even phases alternate stacks reversing order cleanly and switch $q_{r,0}\to q_{r,1}$ at a satisfying literal of $C_r$, final phase (since $m$ is even) pushes $Z_1\cdots Z_n\bot_1$ and erases $\bot_2$. Exact.
  - Soundness: Live count $\Lambda$ is preserved by groups (1)–(4) and strictly decreased by live group-(5) erases; $\Lambda(c_{\mathrm{src}}) = n = \Lambda(c_{\mathrm{tgt}})$ rules out all live erases. Sentinel counts $B_1, B_2$ never increase; $B_1(c_{\mathrm{src}}) = 1 = B_1(c_{\mathrm{tgt}})$ rules out all $\bot_1$ erases, and exiting $q_{m-1,1}$ requires $\bot_2$, ruling out all $\bot_2$ erases before $q_{m,0}$ (and erasing $\bot_2$ during phase $m$ leaves stack 1 and live symbols on stack 2 intact). Thus every state is visited in exact order, the assignment $b = (b_1,\dots,b_n)$ fixed in Phase 0 is preserved across all $m$ sweeps, and every clause $C_r$ must witness $q_{r,0}\to q_{r,1}$. Exact.
- **Nit 1 (minor stylistic wording, `PROOF.md:116`):** Contains informal parenthetical *"— wait: check!"*; harmless to the proof.
- **Main Theorem:** `sing-sing` is `NP`-hard (and hence `reg-sing`, `sing-reg`, `reg-reg`), and in `NP` by `thm:np1`. Exact.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_czerwinski13.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_czerwinski13.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `CLEAN-ROOM PASSED: 6 instances, total_visited=4956` (full configuration graph BFS incl. all erase rules; note test label `unsat_n3_4cl` was actually SAT and BFS correctly returned `True`).
- **Finder `verify.py` AST audit:** `lines=395`, `imports=['ast', 'builtins', 'collections', 'os']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/czerwinski-1308.3996-weak-2stack-np/verify.py` (exit `0`, `AST_CLEAN`, `PASS: bfs_instances=10 large_sat=2 total_configs_explored=11516`).

## 5. Gate 2 Residuals (for `watch-3`)

- Check citers of *LMCS* `9(3:13)` (2013, `doi:10.2168/LMCS-9(3:13)2013`) and *CONCUR 2012* (esp. Czerwiński, Hofman, Lasota, Leroux, Schmitz, Esparza, Hague, Majumdar, Zetzsche, Atig, Bouajjani, Qadeer, La Torre, Madhusudan, Parlato, Haase) for any published `NP`-completeness proof for $k=2$ weak strongly normed MPDAs (and stateless $k=2$ MPDAs).
