# Gate 1+2 Verification Receipt — `targets/davies-2017-dfao-reversal-magic-numbers`

- **Checker:** `check-1`
- **Verdict:** **PASS** (Gate 1 verbatim fidelity + Gate 2 mathematical proof & independent executable verification)

## 1. Gate 1 (Statement, Definitions & Source Fidelity)
Checked verbatim against the cached primary source `tools/.arxiv_cache/eprint/1705.07150v2/reversal-new.tex`:
- **DFAO model & minimality (`reversal-new.tex` `L43–70`):** $\mathcal{D} = (Q, \Sigma, \cdot, q_0, \Delta, \tau)$, $f(w) = \tau(q_0 \cdot w)$; Proposition 1 (`prop:min`, `L67–69`) states $\mathcal{D}$ is minimal iff trim and every pair of distinct states is distinguishable.
- **Reversal state complexity (`reversal-new.tex` `L102–212`):** Transition monoid $M = \{\overline{w} : w \in \Sigma^*\} \subseteq T_Q$ (`\overline{x} \circ \overline{y} = \overline{yx}`, `L105`), Proposition 3 (`prop:reversal-sc`, `L166–170`) gives $\mathrm{sc}(f^R) = |\tau M|$ for trim $\mathcal{D}$, and Corollary 1 (`cor:reversal-sc`, `L201–204`) establishes tightness of $k^n$ for $k \le n$ and $|\Sigma| \ge 3$ (with surjective $\tau \colon Q \to \Delta$ per `L190`).
- **Open Problem 5 (`reversal-new.tex` `L678`):** Verbatim match in `TARGET.md` (`L13`) asking whether magic numbers exist for reversal of DFAOs. (Separate from Open Problem 1 on binary-alphabet $k^n$ reachability and from `L294–311` Table 1 which only treats $|\Sigma| = 2$.)

## 2. Gate 2 Mathematical Audit (`PROOF.md`)
- **Lemma 1 (`L26–33`):** For $n \ge 3$ and any rank-$(n-1)$ map $\beta \in T_Q$, choosing a collision pair $i \ne j$ ($\beta(i) = \beta(j)$) and $\sigma \in S_Q$ inverting $\beta|_{Q \setminus \{j\}}$ gives $\tau_{j \to i} = \sigma \circ \beta \in \langle S_Q \cup \{\beta\} \rangle$; conjugating by $\pi \in S_Q$ gives every $\tau_{u \to v}$ ($u \ne v$); downward induction on $r = n, \dots, 1$ lifts $h$ of rank $r < n$ to $h'$ of rank $r+1$ via an unused $y \notin h(Q)$ with $h = \tau_{y \to h(x)} \circ h'$. Sound.
- **Lemma 2 (`L35–43`):** For any proper submonoid $M \subsetneq T_Q$ ($n \ge 3$), $G := M \cap S_Q$ is a subgroup of $S_Q$ (containing $\mathrm{id}_Q = \overline{\varepsilon}$). Either $G \ne S_Q$ (so $|G| \le n!/2$ by Lagrange and $|M| \le n^n - n!/2$) or $G = S_Q$ (so Lemma 1 forbids all $\binom{n}{2} n!$ rank-$(n-1)$ maps, giving $|M| \le n^n - \binom{n}{2}n! < n^n - n!/2$). Sound.
- **Theorem 1 (`L49–65`):** Uses $n^n - (n-1)^n = \sum_{j=0}^{n-1} n^j(n-1)^{n-1-j} > n(n-1)^{n-1} > n!/2$ and $n! \ge 6$ to show $(n-1)^n < n^n - n!/2$ and that $(n^n - n!/2, n^n)$ contains $\frac{n!}{2} - 1 \ge 2$ integers strictly above $n \ge \lceil \log_n n \rceil$. Splitting on whether $\tau \colon Q \to \Delta$ is non-surjective ($|\tau M| \le |\tau(Q)|^n \le (n-1)^n$) or surjective ($|\tau M| = |M|$) rules out all $\alpha \in (n^n - n!/2, n^n)$ over every finite alphabet $\Sigma$. Sound.
- **Section 4 (`L69–76`):** Exact $n = k = 3$ lattice audit confirms $699$ submonoids of $T_3$, max proper size $24$, $19$ achievable trim/surjective reversal sizes $\{3..17, 22, 23, 24, 27\}$ (plus $2$ when allowing non-surjective $\tau$), and exactly $6$ magic numbers $\{18, 19, 20, 21, 25, 26\}$ in $[3, 27]$.

## 3. Executable & AST Verification
- Independent zero-float script [`notes/indep_check_check-1.py`](indep_check_check-1.py) (`lines=220`): `.venv/bin/python -u targets/davies-2017-dfao-reversal-magic-numbers/notes/indep_check_check-1.py` -> `exit 0`, `ALL CHECKS PASSED` (all `18` rank-2 maps in $T_3$, `30` rank-3 maps in $T_4$, exact inequalities for $n=3..30$, all `699` submonoids of $T_3$, and exhaustive minimality check over all `(M, q_0, \tau)` pairs).
- Author script [`verify.py`](../verify.py) (`lines=167`): `.venv/bin/python -u targets/davies-2017-dfao-reversal-magic-numbers/verify.py` -> `exit 0`, Suites 0–4 `ALL VERIFICATION SUITES PASS`.
- AST hygiene check on both scripts: `floats=[] divs=[] float_calls=[] random=[]`.
