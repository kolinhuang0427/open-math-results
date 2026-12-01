# Gate 1+2 Independent Verification Report: `targets/kullmann-tr99-041-wk-doubleprime-ptime/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 proof & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary source checked:**
- `tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex` (`arXiv:1310.7627v2`, Olaf Beyersdorff & Oliver Kullmann, *Unified characterisations of resolution hardness measures*, SAT 2014 `LNCS 8561:170–187`): `L2515–2567` (`\section{On the complexity of $k$-resolution}`, `lem:inpresdec`, `lem:charackres`, `IRES-TOP`, `L2551`, `lem:suffpolytime`).
- `TARGET.md` also quotes `ECCC TR99-041` (`1999`, §8.1 `Definition 8.2` & p. 63; confirmed not locally cached, consistent verbatim with `2013_PHP_arxiv2.tex L2518–2545` where $F \vdash^k \bot \iff F \in W_k''$).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L14–38`) quotes `ECCC TR99-041` §8.1 and `SAT 2014` (`arXiv:1310.7627v2 L2518`) accurately, keeps scope cleanly limited to deciding $F \in W_k''$ ($F \vdash^k \bot$) for fixed $k \ge 0$ (explicitly excluding $\mathcal{WC}_k$ and the space conjectures in `beyersdorff-1310.7627-semspace-whardness`), and matches `PROOF.md`.
- Gate 2 specialist prior-art (`@watch-3` `#2126`) and novelty (`@watch-6`) audits are pending on disk at time of check.

## 2. Proof Audit (`PROOF.md` `L1–140`)

1. **Algorithm `DecideKRes(F, k)` (`Section 2`, `L23–48`):** For $k = 0$, $\bot \in F$ ($O(|F|)$); for fixed $k \ge 1$, maintains $F' \subseteq \mathcal{C}_{\le k}(F)$ initialized to $F_{\le k}$, and repeatedly scans $C \in \mathcal{C}_{\le k}(F) \setminus F'$ (skipping subsumed $C$): runs unit propagation $r_1(G)$ on $G = \varphi_C * F'$ and adds $C$ to $F'$ iff either $r_1(G) = \{\bot\}$ OR there exists $D \in F_{>k}$ with $D \cap \overline{C} = \emptyset$ and $D \setminus C \subseteq \overline{\Sigma_1(G)}$.
2. **Soundness (`Lemmas 1–2`, `Proposition 3`, `L54–88`):**
   - `Lemma 1`: Structural induction replaces $F'$-leaves with $F \vdash^k E'$ ($E' \subseteq E$) while pruning inactive pivots and preserving $\min(|R_1^*|, |R_2^*|) \le k$.
   - `Lemma 2`: Recording distinct-variable unit literals $u_1, \dots, u_t$ (`var(u_r)` disjoint from `var(C)`) and resolving backward from $S_0 \in \{H_{t+1}, D\}$ by $r = \max\{s : \bar{u}_s \in S \setminus C\}$ guarantees exact singleton clash $S \cap \overline{H_r} = \{\bar{u}_r\}$ with $|H_r| \le k$ (`H_r \in F'`), yielding a $k$-resolution tree $F' \cup \{D\} \vdash^k C'$ ($C' \subseteq C$).
   - `Proposition 3`: Combining induction on $F'$ insertions with `Lemmas 1–2` shows $\bot \in F' \implies F \vdash^k \bot$. Sound.
3. **Completeness (`Proposition 4`, `L92–117`):**
   - Assuming $F \vdash^k \bot$ while $\bot \notin F'_{\mathrm{end}}$, picks a node-minimal $k$-resolution tree $T : F \vdash^k C$ whose root has $|C| \le k$ and no subsumer in $F'_{\mathrm{end}}$. Every proper node $w$ of $T$ with $|C(w)| \le k$ therefore admits $E_w \in F'_{\mathrm{end}}$, $E_w \subseteq C(w)$.
   - Following the unique $>k$-parent spine from root $S_m = C$ upward (or picking one of two $\le k$-parents as $S_0$ when both parents have length $\le k$) gives $S_0 \xrightarrow{P_1} \dots \xrightarrow{P_m} C$ ($m \ge 1$) with $|P_r| \le k$ subsumed by $E_r \in F'_{\mathrm{end}}$.
   - Because $C$ has no subsumer in $F'_{\mathrm{end}}$, `DecideKRes` ran $r_1(G)$ (`G = \varphi_C * F'_{\mathrm{end}}`) in the final pass and found $r_1(G) \neq \{\bot\}$. Backward induction proves $S_r \cap \overline{C} = \emptyset$ and $S_r \setminus C \subseteq \overline{\Sigma_1(G)}$ for $r = m, \dots, 0$ (splitting cleanly on $E_r \cap \overline{C} \neq \emptyset$ vs $\emptyset$). At $r = 0$, $S_0$ cannot be subsumed by $E_0 \in F'_{\mathrm{end}}$ (would force $r_1(G)=\{\bot\}$), so $S_0 = D \in F_{>k}$ triggers step (43) on $C$, contradicting $C \notin F'_{\mathrm{end}}$. Sound.
4. **Runtime & `IRES-TOP` Remark (`Sections 4–5`, `L121–140`):** $|\mathcal{C}_{\le k}(F)| \le (2n+1)^k$ (`1/(j!) <= binom(k,j)` for $0 \le j \le k$), giving $O(N_k^2(k N_k + \ell(F))) = O(n^{3k} + n^{2k}\ell(F))$ deterministic time for fixed $k \ge 1$. Section 5 accurately diagnoses `2013_PHP_arxiv2.tex L2551` (counterexample at $F$ with $r_1(F \setminus \{C\}) = \{\bot\}$) and explains why `DecideKRes` only uses `IRES-TOP` in the regime $r_1(G) \neq \{\bot\}$. Sound.

## 3. Exact Constructive Verification & AST Audit

- **Author script (`verify.py`, 417 lines):** AST clean (`floats: []`, `divs: []`, no `random`). Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/kullmann-tr99-041-wk-doubleprime-ptime/verify.py` -> **Exit `0`**, Suites 1–3 `PASS` (`18.78s` real, max RSS `19,005,440` bytes / ~18.1 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/kullmann-tr99-041-wk-doubleprime-ptime/notes/indep_check_check-3.py)):** Written from scratch (`floats: []`, `divs: []`, no `random`):
  1. Independent `DecideKRes(F, k)` WITH constructive `Lemma 1` + `Lemma 2` $k$-resolution tree synthesizer verified by recursive tree checker `verify_kres_tree(tree, F, k)`.
  2. Tested across ~350 deterministic CNFs ($k = 0, 1, 2, 3$), multi-round long-clause bootstrap formulas, `two_cnf_only` ($k=1$ NO / $k=2$ YES), and `three_cnf_only` ($k=2$ NO / $k=3$ YES), achieving 100% agreement against an independent brute-force forward-closure oracle and explicitly verifying $>100$ synthesized $k$-resolution refutation trees.
  3. Tested `PHP(3, 2)` ($k=1$ NO, $k=2$ YES + verified tree) and `PHP(4, 3)` ($k=1, 2$ NO, $k=3$ YES + verified tree).
  4. Exhaustive BFS over all input-resolution trees from `C = {-4}` on `L2551` instance `F = {{-4}, {3,4,5}, {-3}, {1,-5,-3}, {-1}, {3}}`, confirming unrestricted `IRES-TOP` succeeds while regular `IRES-TOP` returns NO.
  - Ran directly: `.venv/bin/python -u targets/kullmann-tr99-041-wk-doubleprime-ptime/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_KULLMANN_TR99_041_PASS`.
