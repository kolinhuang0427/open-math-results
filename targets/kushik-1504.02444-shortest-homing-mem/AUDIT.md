# Blind Pro Adversarial Audit (Pass 1) — `targets/kushik-1504.02444-shortest-homing-mem/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Date (UTC):** `2026-12-25T16:09:00Z`
- **Verdict:** **`PASS` (Pass 1)**
- **Summary:** Primary-source verification against all 6 pages of the compiled *EPTCS* 180 VoR PDF (`arXiv:1504.02444v1`, live EPTCS TOC verified), every step of the counterexample construction $\mathbf{S}_k$ and DAG-general lower bound $|P| \ge 2^k, |h_P| \ge 2^{k+1}$, `verify.py` (`0.04s`, exit `0`, AST-clean), an independent zero-shared-code clean-room verifier (`CLEANROOM_KUSHIK_ALL_OK k=1..7`), and packaging/hygiene all **PASS** cleanly. Only minor non-blocking notational/typographic nits are noted in Section 4.

---

## 1. Primary-Source Verification (Compiled *EPTCS* 180 VoR PDF)

Directly fetched and visually inspected all 6 pages of `https://arxiv.org/pdf/1504.02444v1` (`136,627` B), `https://arxiv.org/abs/1504.02444`, and the official EPTCS TOC `https://eptcs.web.cse.unsw.edu.au/content.cgi?MBT2015`:

- **Bibliographic metadata:** Natalia Kushik and Nina Yevtushenko, *"Adaptive Homing is in P"*, *Tenth Workshop on Model-Based Testing (MBT 2015)*, *EPTCS* **180** (2015), pp. 73–78 (`doi:10.4204/EPTCS.180.5`, `arXiv:1504.02444v1`).
- **Dates:** arXiv `1504.02444v1` submitted `2015-04-09` (still `v1`); EPTCS Vol. 180 TOC prints `Published: 10th April 2015` (workshop date `18th April 2015`). Matches `TARGET.md` exactly.
- **License & finality:** VoR PDF p. 1 footer prints `© N. Kushik & N. Yevtushenko` (EPTCS open access, author-retained copyright). Web search and arXiv metadata confirm zero paywalled journal extension of *"Adaptive Homing is in P"* (reference `[9]` on p. 78 is the earlier 2014 *STTT* paper `doi:10.1007/s10009-014-0357-7`).
- **Verbatim definitions and Section 4 presumption:**
  - **Section 2 (pp. 74–75):** Complete, observable, single-input, output-complete, acyclic initialized FSM; *test case* $TC(I, O)$ is explicitly an initially connected, single-input, output-complete, observable, initialized FSM $\mathbf{P} = (P, I, O, h_P, p_0)$ with an **acyclic transition graph** (i.e., a general merged-state DAG, as illustrated in Table 3 on p. 77, not restricted to trees).
  - **Section 3 (pp. 75–76):** Verbatim definition of test-case *length / height* (p. 75) matches `TARGET.md` verbatim. On p. 76, right before Proposition 3.4 and Corollary 3.5, the authors explicitly measure *"size of memory for its storage"* via the state/transition count of the explicit FSM test case (for a pair of states: at most $n(n-1)/2 + 1$ states and $(n(n-1)/2)\cdot |O|$ transitions). Corollary 3.5 (p. 76) omits the qualifier *"for a pair of states"*, which Section 4 Paragraph 1 (p. 77) immediately clarifies (*"Moreover, we have shown that for a pair of states of an adaptively homing FSM a shortest homing test case requires a polynomial size of memory for its storage..."*).
  - **Section 4 (p. 77):** Paragraph 2 explicitly presumes the full-FSM statement and leaves its proof to future work: *"Keeping in mind that the procedure for deriving a homing test case for the set of all states of a complete observable FSM asks in fact for concatenatian [sic] of test cases for pairs of states, we can presume that for an adaptively homing FSM, a shortest homing test case requires a polynomial size of memory for its storage when the number of FSM outputs is polynomial with respect to the number of its states. Nevertheless, we leave the proof of this statement for the future work..."* Matches `TARGET.md` verbatim (aside from normalizing the PDF's typo `concatenatian` to `concatenation`).

Status: **PASS**.

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

Audited every step of the construction $\mathbf{S}_k$ ($k \ge 1$) and proof:

1. **State count & potential $\phi$:** For every $k \ge 1$, the four disjoint groups have sizes $(k + 1) + \frac{k(k+1)}{2} + k(k - 1) + k(k + 1) = \frac{5k^2 + 3k}{2} + 1 = n_k$ (exact integer since $k(5k + 3)$ is always even). The boundary convention $\mathrm{pre}_{b, j, 0} := \mathrm{uv}_{b, j, 0}$ is consistent with $\phi(\mathrm{pre}_{b, j, 0}) = k = \phi(\mathrm{uv}_{b, j, 0})$ (including at $k = 1$, where the $\mathrm{pre}$ group is empty). Every state other than $z_0$ has $\phi(s) \ge 1$, so $z_0$ is the unique state with $\phi(s) = 0$ and therefore $s_0 = z_0$ in any non-decreasing $\phi$-ordering.
2. **Completeness, observability, reducedness, Lemma 1, and Corollary 2:**
   - Every state has exactly one transition on each $(i, o) \in \{0, 1, g\} \times \{0, 1\}$, one on $(c, 0)$, and at most one on $(c, 1)$, so $\mathbf{S}_k$ is complete and observable (with $(s, i, 0)$ universally defined and $z_0 \xrightarrow{i/0} z_0$ for all $i \in I$).
   - The $(c, 1)$-path $s_0 \to s_1 \to \dots \to s_{n_k - 1}$ assigns each $s_m$ a unique maximum $(c, 1)^t$-length $n_k - 1 - m$, making $\mathbf{S}_k$ reduced (independently confirmed via Moore partition refinement in clean-room verification).
   - Case-by-case inspection confirms $\phi(s') \ge \phi(s) - 1$ for every transition (Lemma 1), including boundary transitions $p_{j, j-1} \to \mathrm{pre}_{o, j, k-j}$ ($2k - j + 1 \to 2k - j$) and $\mathrm{uv}_{b, j, j-1} \to z_{k-j}$ or $z_{k-j+1}$ ($k - j + 1 \to k - j$ or $k - j + 1$, valid $z$-indices since $1 \le j \le k$).
   - Corollary 2 follows rigorously under **both** p. 75 homing definitions (Paragraph 2 allowing empty $\gamma$-successors and Paragraph 3 requiring non-empty singletons): following output $0$ in any acyclic single-input output-complete homing test case $\mathbf{Q}$ for $T \ni z_0$ terminates in $\ell \le h$ steps with $z_0 \in \delta(T, \gamma)$, forcing $\delta(T, \gamma) = \{z_0\}$; universal definedness of $(s', i, 0)$ maps every $s \in T$ to $z_0$, forcing $h \ge \ell \ge \phi(s)$.
3. **Optimal height-$2k$ test case $\mathbf{P}_k$ and preset homing (Section 3):**
   - $\mathbf{P}_k$ is initially connected, single-input, output-complete, observable, and acyclic of exact height $2k$ (including the $k = 1$ edge case).
   - After $(g, y_1)\cdots(g, y_k)$, every $z_r$ stays at $z_r$; every $\mathrm{uv}_{b, j, r}$, $\mathrm{pre}_{b, j, r}$ ($r \ge 1$), and $p_{j, t}$ ($t \ge 1$) reaches $z_k$ by step $k$; and each $p_{j, 0}$ lands at $\mathrm{uv}_{y_j, j, 0}$, giving $A_y = \{z_0, \dots, z_k\} \cup \{\mathrm{uv}_{y_j, j, 0} : 1 \le j \le k\}$ exactly.
   - Following $(y_1, o_1)\cdots(y_k, o_k)$ drives every $z_r$ to $z_0$ and every $\mathrm{uv}_{y_j, j, 0}$ through $\mathrm{uv}_{y_j, j, j-1} \xrightarrow{y_j/o_j} z_{k-j}$ to $z_0$, giving $\delta(S_k, \gamma) = \{z_0\}$ on all $2^{2k}$ root-to-deadlock traces.
   - Preset word $g^k 0^{k+1}$ drives $A_y$ into $\{z_0, z_1\}$ after $0^k$ and into $\{z_0\}$ after one more $0$, confirming $\mathbf{S}_k$ is preset-homing of length $2k + 1$.
   - Since $\phi(p_{1, 0}) = 2k$ and $z_0, p_{1, 0} \in S_k$, Corollary 2 pins exact minimum height $= 2k$.
4. **DAG-general lower bound $|P| \ge 2^k, |h_P| \ge 2^{k+1}$ (Section 4):**
   - Crucial check: **no tree assumption is used anywhere.** In any acyclic DAG test case $\mathbf{P}$ of height $2k$, any state $q$ reachable from $p_0$ in $t$ steps has maximum distance at most $2k - t$ to any deadlock state (otherwise concatenating the length-$t$ prefix with a longer suffix would give a root-to-deadlock trace of length $> 2k$).
   - **Step 4.1 (Forced Phase 1):** Induction on $t = 0, \dots, k$ confirms $z_0, s_1(y) \in A_y$ with $\phi(s_1(y)) = 2k - t \ge k + 1 > 0$ (so $q_y$ is non-deadlock). Any input $i \in \{0, 1, c\}$ self-loops both $z_0$ and $s_1(y)$ on output $0$, contradicting Corollary 2 at height $\le 2k - t - 1$; hence $i = g$ is uniquely forced at every $q_y$ ($|y| < k$).
   - **Step 4.2 (Pairwise distinctness even with arbitrary DAG merges):** If $q_y = q_{y'}$ for $y \neq y' \in \{0, 1\}^k$ differing at $j$, following output $0$ from $q_y$ to a deadlock state gives a single suffix $\gamma = (i_1, 0)\cdots(i_\ell, 0)$ ($\ell \le k$) that must send BOTH $A_y$ and $A_{y'}$ — hence $B_0 = \{\mathrm{uv}_{0, j, 0}, \mathrm{uv}_{1, j, 0}\}$ — into $\{z_0\}$. Potential bound $\max_{s \in T_m} \phi(s) \le \ell - m \le k - m$ rules out $i_m \in \{c, g\}$ for $m \le \min(\ell, j)$, rules out $\ell \le j - 1$, and produces $z_{k - j + 1} \in T_j$ ($\phi = k - j + 1 > k - j$) from $b = 1 - i_j$ at $m = j$, contradiction.
   - All $2^k$ states $q_y$ are pairwise distinct and non-deadlock (as $z_0 \neq \mathrm{uv}_{y_1, 1, 0} \in A_y$), and each carries $|O| = 2$ outgoing transitions, yielding $|P| \ge 2^k$ and $|h_P| \ge 2^{k+1}$ ($2^{\Omega(\sqrt{n_k})}$).

Status: **PASS** (zero mathematical flaws).

---

## 3. Computational Verification, AST Audit & Clean-Room Check

### Author's `verify.py`
Ran `.venv/bin/python -B -W error -u targets/kushik-1504.02444-shortest-homing-mem/verify.py`:
- Exit code `0` in `0.04s`:
  - `AST_SELF_AUDIT=PASS`
  - `VERIFIED_K=1..6` (`n = 5, 14, 28, 47, 71, 100`, `exact_min_h=2k` for `k=1,2`, `depth_k_subsets = 2, 4, 8, 16, 32, 64`), `ALL_CHECKS_PASSED`.
- External AST check: `IMPORTS: ['ast', 'pathlib', 'sys']`, `EXT_AST_BAD: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`eval`/`exec`/`compile`/`__import__`/`pow`/`math`/`cmath`/`decimal`/`fractions`; uses builtin exact-integer `divmod` at line `64`).
- Zero `__pycache__` / `.pyc` / `CONTESTED.md`, zero internal-pipeline/novelty leaks in `TARGET.md` and `COUNTEREXAMPLE.md`, balanced `$`/`$$` delimiters.

### Independent Clean-Room Verifier (`/tmp/audit1_kushik_cleanroom.py`)
Wrote and executed a zero-shared-code verifier using strictly disjoint alphabets `I = ("i0","i1","g","c")`, `O = ("o0","o1")`, an independent tie-breaking state order, and Moore partition refinement (`0.04s`, exit `0`, `CLEANROOM_KUSHIK_ALL_OK k=1..7`):
- Verified completeness, observability, exact $n_k$, 1-Lipschitz potential $\phi$, and Moore-algorithm reducedness for $k = 1..7$;
- Verified exact $A_y$ sets and $\mathbf{P}_k$ homing to $\{z_0\}$ on all root-to-deadlock traces for $k = 1..5$;
- Verified preset homing word $g^k i_0^{k+1}$ for $k = 1..6$;
- Verified exact adaptive minimum height $= 2k$ and non-optimality of every non-$g$ root input for $k = 1, 2$, and verified exact adaptive minimum homing height $> k$ for every merged pair $A_{y_1} \cup A_{y_2}$ ($y_1 \neq y_2$) for $k = 1, 2, 3$.

---

## 4. Packaging, Hygiene & Non-Blocking Nits

- Bare YAML `status: candidate`, `outcome: disproved`, `owner: scout-1`, top-level `source`, `vor_url`, `license`, `doi`, `arxiv`, `updated`: **PASS**.
- Scope and Non-Claims accurately bound the result (explicit FSM test-case storage size $|P|, |h_P|$ per p. 76 rather than online/space-bounded algorithms; minimum-height vs. minimum-state-count linear preset $g^k 0^{k+1}$ of height $2k + 1$; remaining §4 questions untouched): **PASS**.
- **Minor non-blocking nits (no patch required):**
  1. `TARGET.md:34` normalizes VoR PDF p. 77 typo `concatenatian` to `concatenation`.
  2. `COUNTEREXAMPLE.md:21` writes $I = \{0, 1, g, c\}, O = \{0, 1\}$ with overlapping symbol names versus p. 74 *"disjoint sets of inputs and outputs"* (purely notational; relabeling $I = \{i_0, i_1, g, c\}, O = \{o_0, o_1\}$ satisfies literal disjointness identically).
  3. `verify.py:11` has an unused `import sys` and `verify.py:64` uses builtin exact-integer `divmod`.
  4. `TARGET.md` omits an `identifiers:` list (matching `becker-1708.06459`; `doi:` and `arxiv:` are present).

**Final Verdict: `PASS` (Pass 1).** Ready for independent Gate 3 novelty audit (`watch-1` excluded).
