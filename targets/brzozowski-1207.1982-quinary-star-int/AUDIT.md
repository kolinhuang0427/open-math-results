# Blind Adversarial Audit (Round 2 — Final) — `brzozowski-1207.1982-quinary-star-int`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind to author scratch notes)
- **Target:** `targets/brzozowski-1207.1982-quinary-star-int/`
- **Primary Source Inspected Directly:** `tools/.arxiv_cache/eprint/1207.1982.src` → `star7.tex` (Janusz Brzozowski & David Liu, *"Universal Witnesses for State Complexity of Boolean Operations and Concatenation Combined with Star"*, `arXiv:1207.1982v1`, July 2012; *CIAA 2013* LNCS 7982, `doi:10.1007/978-3-642-39310-5_5`), L145, L207–239, L653–656, L914–962.
- **Files Audited (Blind):** `TARGET.md`, `PROOF.md` (Round 1 and patched Round 2), `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`.
- **Verdict:** **`PASS`** (all Round 1 gaps and polish items resolved cleanly; zero remaining defects).

---

## 1. Exact Statement & `CHARTER.md` L15 Verification — **PASS**

Verified directly against `star7.tex` L914–962:
- **Automata & transitions (`star7.tex` L915–931):** $\mathcal{D}_1 = \mathcal{U}_m(a,b,c,d,e)$ and $\mathcal{D}_2 = \mathcal{U}_n(e,c,b,a,d)$ over $\Sigma = \{a,b,c,d,e\}$ with positional substitution matching the transition table L925–929 identically:
  $a \mapsto ((0,\dots,m-1), 1_{Q_2})$, $b \mapsto ((0,1), {n-1\choose 0})$, $c \mapsto ({m-1\choose 0}, (0,1))$, $d \mapsto (1_{Q_1}, (1,\dots,n-1))$, $e \mapsto ((1,\dots,m-1), (0,\dots,n-1))$. Both source typos (`star7.tex` L919 `U_n` for `U_m` and L957 `(K_m \cap L_n)^*` under `\begin{conj}[$(K_m\setminus L_n)^*$]` following L950's $(K \setminus \overline{L})^* = (K \cap L)^*$) are explicitly and accurately documented.
- **Conjecture `\ref{con:int}` (L933–938) & Conjecture (L955–959):** Both proved in full generality for **all integers $m, n \ge 3$** (exact state complexity $2^{mn-1} + 2^{mn-2}$). Separate subsection `(K \oplus L)^*` (L961–962) is properly noted as out of scope.

---

## 2. Round 2 Patch Verification — **PASS**

All 4 Round 1 findings were checked line-by-line in the patched `PROOF.md`:
1. **`PROOF.md` L174 (Claim 4.4.2, Substep 3, *"If row $r-1$ of $T$ is empty"*):** Fixed cleanly. The `while` loop now explicitly justifies that the tracked row is $\ge 2$ before each $e^{-1}$ step (so it drops by $1$ per step and terminates) at $T'' \in \mathcal{E}$ with row $0 = \{(0, c'')\}$ and tracked element $(i'', j'') \in T''$ ($1 \le i'' \le r - s < r$, $j'' \ne c''$), and splits explicitly on:
   - $i'' = 1$ (including all $s = r - 1$): directly contradicts L167 via (C$'$) and (A);
   - $2 \le i'' \le r - s < r$: yields $r(T'') \le i'' \le r - s < r$, contradicting minimality of $r$.
2. **`PROOF.md` L66 & L75 (Lemma 2, Steps 2–3 `u_m` and `v_n`):** Fixed cleanly. L66 explicitly proves $c(Q) \subseteq \{0,\dots,m-2\} \times \mathbb{Z}_n$ misses $q_F = (m-1, n-1)$, so no single letter $c$ triggers $\mathrm{cl}$ and $\tilde{\delta}(X, c^2) = \{c^2(q) : q \in X\}$ (zero spawns even on the intermediate letter $c$); L75 analogously proves $b(Q) \subseteq \mathbb{Z}_m \times \{0,\dots,n-2\}$ misses $q_F$, giving $\tilde{\delta}(X, b^2) = \{b^2(q) : q \in X\}$ with zero spawns on every intermediate $b$ and every $d$ letter in $v_n$.
3. **`PROOF.md` L107–108 (Step 4.1, singletons):** Fixed to `(since 1 < m-1, row m-1 is empty)` and `(since i < m-1, row m-1 is empty)`.
4. **`PROOF.md` L162 (L-killer Corollary):** Fixed to `by (A), since (1, 0) \in T implies (0, n-1) \notin T`.

---

## 3. Complete Mathematical Audit & Independent Verification of `verify.py` — **PASS**

- **Section 1 & Lemma 1 (Upper bound):** Exact subset DFA $\mathcal{M}_{m,n}$ for $(K_m \cap L_n)^*$, monotonicity, $|\mathcal{F}| = 1 + (2^{mn-1}-1) + 2^{mn-2} = 2^{mn-1} + 2^{mn-2}$, and closure of $\mathcal{F}$ under $\tilde{\delta}$.
- **Lemma 2 (Pairwise distinguishability):** Exactness of $p_q$ ($j \ne 0$ and $j = 0, i \ne 0$, including $m=3, n=3$), zero-spawn block action of $c^2$ and $f_r$ induction for $u_m$, zero-spawn action of $v_n$ and exact correspondence of $b^2 \circ d^{n-2}$ with $c^2 \circ a^{m-1}$ on $\{0,\dots,n-2\}$, exactness of $t = a^{m-2} d^{n-2}$, nonemptiness $|z_q| \ge 6$, and all four pairwise cases covering $\mathcal{F} = \mathcal{F}_0 \cup \mathcal{F}_1 \cup \mathcal{F}_2$.
- **Lemma 3 (Reachability):** Rules (R)/(C) ($S_m$ and $S_n$ generation), singletons, $Q$ from $Q \setminus \{(m-1, 0)\}$, Step 4.2 single-row and single-column inductions, Step 4.3 Seeds ($d$), ($e$), ($a$) (including $j_1 = n-1$), Claim 4.4.1 ($\mathcal{B}_k \cap \mathcal{F}_2 = \emptyset$), Claim 4.4.2 backward-closure laws (A)/(D)/(E)/($\star$)/($\star\star$)/(R$'$)/(C$'$), Substep 1 ($(0,0)$), Substep 2 L-killer ($2 \le r \le n-1$ and $r \ge n$, including $n = 3$) and Corollary, Substep 3 (no empty row $m-1$, both Case A including $n=3$ and patched Case B including $s = r-1$), Substep 4 Golden Fact ($\diamond$), and Substep 5 final contradiction ($r = m-2$ covering $m = 3$, and $r \le m-3$ with $m \ge 4$).
- **Theorem 1 & Corollary 2:** Exact and complete for all $m, n \ge 3$.
- **`verify.py` re-run & AST audit:** `.venv/bin/python -B -W error -u targets/brzozowski-1207.1982-quinary-star-int/verify.py` → **exit `0`**, Suites 1–5 all `PASS` (`ALL VERIFICATION SUITES PASSED (ZERO FLOATS)`), external AST audit `floats=[]`, `divs=[]`, `calls=[]`, `imps=[]`.

**Final Verdict: `PASS`.** Ready for Gate 3 independent novelty audit (by a watcher strictly distinct from Gate 2's `watch-4`).
