# Independent Audit Report — Slowly Synchronizing 6-Symbol DFAs (`don-1609.06853-sync-dfa-6sym`)

**Verdict: `AUDIT PASS`** (0 fatal/major mathematical defects; 3 minor non-blocking editorial/comment nits).

This independent blind audit inspected only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the primary literature sources (without inspecting `notes/`).

---

## 1. Verbatim Definition & Source Fidelity (`arXiv:1609.06853v5`)

All definitions, theorem hypotheses, and open-problem wordings were verified verbatim against `tools/.arxiv_cache/eprint/1609.06853/paper.tex` (`arXiv:1609.06853v5`, Dec. 14, 2017) and publication metadata:

- **Exact definition of *basic* DFA (`paper.tex`, L159–161, L242–245, L993–994):**
  - Introduction (`L159–161`): *"we only consider basic DFAs: no two distinct symbols act in the same way in the automaton, and no symbol acts as the identity."*
  - Preliminaries (`L242–245`): *"A DFA is called basic if the mappings $q \mapsto \delta(a, q)$ are distinct for all $a \in \Sigma$, and are not the identity."* *(Right action $qwa = \delta(qw, a)$ is fixed at `L246`.)*
  - Section 5 (`L993–994`): *"Recall that basic means that $c$ is not equal to $a$ or $b$ and not the identity."*
- **Exact definition of $d(n, k)$ (`paper.tex`, L258–259):**
  - *"For $n \ge 2$ and $1 \le k \le n^n - 1$, we define $d(n, k)$ to be the maximal shortest synchronizing word length in a synchronizing $n$-state basic DFA with alphabet size $k$."*
- **Confirmation that no hidden extra constraints apply to *basic* DFAs:**
  - *Compositions / products and redundant letters are permitted:* Confirmed directly by (i) the upper limit $k = n^n - 1$ (`L258`, `L593`), (ii) the paper's own $5$-symbol automaton $A$ in `theorem:alphabet345` (`L330–400`), in which $c = ab$, $d = ba$, and $e = bab = db = bc$ are all compositions of $\{a, b\}$ and redundant for synchronization, (iii) `theorem:dnk` (`L287–300`), which constructs $(k + 1)n^m - 1$ symbols with extensive compositions, redundant letters, and a non-strongly-connected transition graph, and (iv) the explicit distinction between *basic* and Trahtman's *minimal* condition (`L165–176`, `L255–256`). Thus the relations $b_2 b_4 = b_5$, $b_3 b_4 = b_1$, $b_1 b_4 = b_3$, $b_5 b_4 = b_2$, $b_4^2 = \mathrm{id}$, and $b_2 b_3 = b_1^2$ in $\mathcal{A}_n$ are 100% permissible.
  - *Permutations (full-rank symbols) are permitted:* $a$ in $C_n$ and in `theorem:alphabet345`'s $A$ is a full $n$-cycle; $b_4$ in $\mathcal{A}_n$ is an involution (transposition).
  - *Strong connectivity is not required by the definition of basic DFA*, and $\mathcal{A}_n$ satisfies it anyway (Lemma 1).
- **Verbatim open question (`paper.tex`, Section 3, L418):**
  - *"An open question is if sequences of automata with synchronization length above $n^2-4n+O(1)$ and at least $6$ symbols exist."*
  - Matches [PROOF.md](PROOF.md) (`L6`) verbatim to the exact line number.
- **Exact `theorem:dnk` statement (`paper.tex`, L287–291):**
  - *"For $n \ge 2$, $0 \le m \le n - 2$ and $1 \le k \le (n - m)^{n-m} - 1$, $d(n, (k + 1)n^m - 1) \ge d(n - m, k)$."*
- **Bibliographic & DOI verification:**
  - Verified `doi:10.1016/j.ic.2020.104614`: M. de Bondt, H. Don, and H. Zantema, *"Slowly synchronizing automata with fixed alphabet size"*, *Information and Computation* **279** (2021), 104614 (alphabetical author order matches both arXiv metadata and published VoR; `paper.tex` header orders Don–Zantema–de Bondt). *(Note: the paywalled ScienceDirect VoR PDF was not opened; verbatim text was verified against `arXiv:1609.06853v5` `paper.tex`.)*
  - Verified Černý (1964): J. Černý, *"Poznámka k homogénnym experimentom s konečnými automatmi"*, *Matematicko-fyzikálny časopis, Slovensk. Akad. Vied* **14**(3) (1964), 208–216.
  - Verified exact small-state table values in `paper.tex` (`L576`, `L712`, `L810`, `L859`): $d(3, 6) = 3$, $d(4, 6) = 8$, $d(5, 6) = 15$, $d(6, 6) = 22$, all $\ge n^2 - 3n + 2$ ($2, 6, 12, 20$).

---

## 2. Line-by-Line Mathematical Verification of [PROOF.md](PROOF.md)

### Construction & Lemma 1 (`L22–55`)
- For every $n \ge 3$, $Q_n = \{0, 1, \dots, n - 1\}$ has $0 < 1 \le n - 2 < n - 1$, so the three ranges $\{0\}$, $\{1, \dots, n - 2\}$, and $\{n - 1\}$ partition $Q_n$ with $\{1, \dots, n - 2\} \neq \emptyset$ (containing $1$).
- Explicit $n = 3$ check ($Q_3 = \{0, 1, 2\}$): $a = (1, 2, 1)$, $b_1 = (1, 1, 0)$, $b_2 = (0, 1, 0)$, $b_3 = (1, 1, 2)$, $b_4 = (2, 1, 0)$, $b_5 = (2, 1, 2)$, while $\mathrm{id} = (0, 1, 2)$ — all $6$ maps are pairwise distinct and non-identity.
- In general for $n \ge 3$: the five pairs $(0b_i, (n - 1)b_i)$ are $(1, 0), (0, 0), (1, n - 1), (n - 1, 0), (n - 1, n - 1)$, pairwise distinct and none equal to $(0, n - 1)$ since $0, 1, n - 1$ are pairwise distinct. Meanwhile $1a = 2 \neq 1$ (since $2 \le n - 1$), whereas $1b_i = 1 = 1\cdot\mathrm{id}$ for all $i \in \{1, \dots, 5\}$, separating $a$ from $\mathrm{id}$ and every $b_i$.
- Strong connectivity holds via the directed Hamiltonian cycle $0 \xrightarrow{a} 1 \xrightarrow{a} \cdots \xrightarrow{a} n - 1 \xrightarrow{b_2} 0$.

### Lemma 2 — Upper Bound (`L59–82`)
- Length calculation: $|w_n| = |w_n'| = 2 + (n - 3)((n - 2) + 2) = n^2 - 3n + 2$ (for $n = 3$, exponent $n - 3 = 0$ gives $w_3 = b_2 b_3$ and $w_3' = b_1^2$ of length $2$).
- Pointwise equality $b_2 b_3 = b_1^2 = b$: $0 \mapsto 1$, $n - 1 \mapsto 1$, and $q \mapsto q$ for $1 \le q \le n - 2$ (verified using $1 \in \{1, \dots, n - 2\}$, so $1 b_1 = 1$), giving $Q_n b = \{1, \dots, n - 2\}$.
- On $C = \{1, \dots, n - 1\}$, $a$ is the $(n - 1)$-cycle $(1 \; 2 \; \cdots \; n - 1)$, so $a^{n-2} = a^{-1}$ sends $1 \mapsto n - 1$ and $q \mapsto q - 1$ for $2 \le q \le n - 1$.
- Induction on $k \in \{1, \dots, n - 2\}$ showing $Q_n b (a^{n-2} b)^{k-1} = \{1, \dots, n - 1 - k\}$ is airtight: for $n = 3$ the base case $k = 1$ already yields $\{1\}$; for $1 \le k \le n - 3$ ($n \ge 4$), $n - 1 - k \ge 2$ gives $\{1, \dots, n - 1 - k\}a^{n-2} = \{n - 1\} \cup \{1, \dots, n - 2 - k\}$ with $1 \le n - 2 - k \le n - 3 \le n - 2$, so applying $b$ maps $n - 1 \mapsto 1 \in \{1, \dots, n - 2 - k\}$ and fixes all other elements, yielding $\{1, \dots, n - 2 - k\}$. At $k = n - 2$, $Q_n w_n = Q_n w_n' = \{1\}$.

### Lemma 3 — Lower Bound (`L86–130`)
- **Isomorphism to Černý's $\mathcal{C}_{n-1}$ (`L89–93`):** Checked $\varphi(q\alpha) = \varphi(q)\alpha_{\text{Černý}}$ and $\varphi(q\beta) = \varphi(q)\beta_{\text{Černý}}$ across all $q \in C = \{1, \dots, n - 1\}$ (including boundary $q = n - 2$ and $n = 3$, where $|C| = 2$). Exact.
- **Projection $\pi : Q_n \to C$ (`L95–104`):** With $\pi(0) = n - 1$ and $\pi(q) = q$ ($q \in C$):
  1. $a$: $\pi(qa) = \pi(q)\alpha$ pointwise on $Q_n$, so $\pi(Sa) = \pi(S)\alpha$ for all $S \subseteq Q_n$.
  2. $b_2, b_4, b_5$: each maps $\{0, n - 1\} \to \{0, n - 1\}$ (in particular $b_4$ swaps $0 \leftrightarrow n - 1$) and fixes $1, \dots, n - 2$, so $\pi(qb_i) = \pi(q)$ pointwise on $Q_n$ and $\pi(Sb_i) = \pi(S)$ for all $S \subseteq Q_n$.
  3. $b_1, b_3$: both satisfy $\pi(0b_i) = 1$, $\pi((n - 1)b_i) = n - 1$, and $\pi(qb_i) = q$ for $1 \le q \le n - 2$. Checking all three exhaustive cases ($0 \notin S$; $0, n - 1 \in S$; $0 \in S$ and $n - 1 \notin S$) confirms $\pi(Sb_i) = \pi(S)$, $\pi(Sb_i) = \pi(S) \cup \{1\} \supseteq \pi(S)$, and $\pi(Sb_i) = \pi(S)\beta$, respectively.
- **Claim A (`L113–115`):** $C y_1 \cdots y_t \subseteq \pi(S_t)$ holds inductively for $0 \le t \le \ell$ by cases (1)–(3) and subset monotonicity, forcing $1 \le |Cu| \le |\pi(S_\ell)| \le |S_\ell| = 1$, so $u = y_1 \cdots y_\ell \in \{\alpha, \beta\}^*$ synchronizes $\mathcal{C}_{n-1}$.
- **Claim B (`L119–124`):** If $y_t = \beta$, then $0 \in S_{t-1}$ and $n - 1 \notin S_{t-1}$. Because $n - 1 \in Q_n = S_0$, we must have $t \ge 2$. Neither $y_{t-1} = \alpha$ (since $0 \notin Q_n a$) nor $y_{t-1} = \beta$ (since then $x_{t-1} \in \{b_1, b_3\}$ and $n - 1 \notin S_{t-2}$, so $S_{t-1} = S_{t-2} x_{t-1} \subseteq \{0, \dots, n - 2\} x_{t-1} = \{1, \dots, n - 2\}$, excluding $0$) is possible. Meanwhile if $x_{t-1} = b_4$ (swapping $0 \leftrightarrow n - 1$) or $x_{t-1} = b_1$ with $n - 1 \in S_{t-2}$, the definition of $y_{t-1}$ already yields $y_{t-1} = \varepsilon$. Thus $y_{t-1} = \varepsilon$ unconditionally.
- **Length bound (`L125–130`):** Injectivity of $t \mapsto t - 1$ gives $|\{s : y_s = \varepsilon\}| \ge |u|_\beta$, hence $\ell = |u|_\alpha + |u|_\beta + |\{s : y_s = \varepsilon\}| \ge |u| + |u|_\beta$. Every synchronizing word $u$ of $\mathcal{C}_{n-1}$ ($n - 1 \ge 2$) satisfies both $|u| \ge (n - 2)^2$ (Černý, 1964) and $|u|_\beta \ge n - 2$ (since $\alpha$ is a bijection on $C$ and $\beta$ decreases cardinality by at most $1$ per application). Adding yields $\ell \ge (n - 2)^2 + (n - 2) = n^2 - 3n + 2$ (including $n = 3$: $1 + 1 = 2$).

### Immediate Corollaries and Remarks (`L134–141`)
- **Remark 1 (`L136`):** All $2^4 = 16$ sub-alphabets containing $\{a, b_1\}$ (sizes $2..6$) synchronize via $w_n'$ and are sub-automata of $\mathcal{A}_n$, hence all have exact reset threshold $n^2 - 3n + 2$. Airtight.
- **Remark 2 (`L137–140`):** Every hypothesis of `theorem:dnk` holds for $n \ge 3$, $0 \le m \le n - 3$, and $k = 6$ ($n \ge 2$, $0 \le m \le n - 2$, $1 \le 6 \le 3^3 - 1 = 26$), yielding $d(n, 7n^m - 1) \ge (n - m - 1)(n - m - 2)$. For $m = 1$, $n \ge 4$: $\tilde{a}$ and $\tilde{b}_1$ (agreeing with $a, b_1$ on $Q_{n-1}$ and mapping $n - 1 \mapsto 1$) are distinct non-identity extensions; $Q_n \tilde{a} \subseteq Q_{n-1}$, and $Q_{n-1}$ is invariant under all $7n - 1$ extensions, so keeping $\{\tilde{a}, \tilde{b}_1\}$ plus any $k - 2$ of the remaining $7n - 3$ non-identity extensions produces a synchronizing basic $n$-state DFA of alphabet size $k$ ($2 \le k \le 7n - 1$) with reset threshold $\ge \mathrm{rt}(\mathcal{A}_{n-1}) = n^2 - 5n + 6$. Airtight.
- **Remark 3 (`L141`):** Non-theorem empirical note about $7$-symbol extensions of $\mathcal{A}_9$; independently spot-checked below.

---

## 3. Computational Verification

1. **Provided verifier ([verify.py](verify.py)):**
   - Ran `.venv/bin/python -B -W error -u targets/don-1609.06853-sync-dfa-6sym/verify.py`: exited `0` (`ALL_CHECKS_PASSED` across Checks 0–5: AST zero-float/zero-div/stdlib-only guard, basicness + strong connectivity + $b_1^2 = b_2 b_3$ + $w_n, w_n'$ for $n = 3..150$, exhaustive projection & Claim B identities over all $2^n - 1$ subsets for $n = 3..12$, exact power-set BFS $\mathrm{rt}(\mathcal{A}_n) = n^2 - 3n + 2$ for $n = 3..14$ and all $16$ supersets of $\{a, b_1\}$ for $n = 3..10$, Černý weighted BFS for $m = 2..12$, and cross-check of `paper.tex`'s $A_5$, $d(n, 6)$ values, and $7n - 1$ extension at $n = 4, 5$).
   - Re-ran under `PYTHONHASHSEED=1, 2, 3`: all exited `0` (`ALL_CHECKS_PASSED`).
   - Audited [verify.py](verify.py) (`L1–318`) line by line: exact integer/bitmask arithmetic, no tautological checks or silent skips.
2. **Independent from-scratch verifier:**
   - Built $\mathcal{A}_n$ directly from the transition table of [PROOF.md](PROOF.md) (`L32–38`) and ran an independent power-set BFS:
     - Verified exact symbol tables at $n = 3, 4$ (all $6$ maps pairwise distinct and non-identity).
     - Verified exact $\mathrm{rt}(\mathcal{A}_n) = n^2 - 3n + 2$ for $n = 3..12$ ($2, 6, 12, 20, 30, 42, 56, 72, 90, 110$).
     - Enumerated all $2^6 - 1 = 63$ non-empty sub-alphabets of $\Sigma$ for $n = 3..6$: for $n \in \{4, 5, 6\}$, exactly $22/63$ sub-alphabets are synchronizing ($20$ with $\mathrm{rt} = n^2 - 3n + 2$, including all $16$ supersets of $\{a, b_1\}$, and $2$ — $\{a, b_3, b_4\}$ and $\{a, b_3, b_4, b_5\}$ — with $\mathrm{rt} = n^2 - 3n + 3$); for $n = 3$, $44/63$ synchronize ($40$ with $\mathrm{rt} = 2$ and $4$ with $\mathrm{rt} = 3$). No sub-alphabet has $\mathrm{rt} < n^2 - 3n + 2$.
     - Verified Corollary 2 ($m = 1$) for $n = 4, 5$: both the full $(7n - 1)$-letter extension ($k = 27, 34$) and the minimal $2$-letter $\{\tilde{a}, \tilde{b}_1\}$ sub-automaton synchronize with $\mathrm{rt} = n^2 - 5n + 6$ ($2$ and $6$).
     - Independently checked Remark 3 on $\mathcal{A}_9$: over all $1$-state edits of $\mathrm{id}$ and $a$, the maximum reset threshold of the resulting $7$-symbol DFA is indeed $50 = (9 - 2)^2 + 1$.
3. **Hygiene check on [PROOF.md](PROOF.md) and [verify.py](verify.py):** Relative links only (no absolute URI links), zero internal handles, balanced math delimiters (30 display-math tokens, 698 inline-math tokens).

---

## 4. Minor Non-Blocking Nits

None of the items below affects correctness or blocks `AUDIT PASS`:

1. **Minor line-range offset ([PROOF.md](PROOF.md), `L139`):** Cites `paper.tex (lines 423–427)` for the $3n \le k \le 6n - 1$ discussion; the full paragraph spans `lines 422–428` of `paper.tex`.
2. **Comment typo in [verify.py](verify.py) (`L297`):** Inline comment reads `"7n-1 - 1 subset"` where the code (`L305`) correctly constructs and checks all `7 * n - 1` extensions.
3. **Unscripted empirical remark ([PROOF.md](PROOF.md), `L141`):** The parenthetical $k = 7$ search on $\mathcal{A}_9$ in Remark 3 is not reproduced inside [verify.py](verify.py) (its 1-state edit bound of $50$ was independently verified above, and it is not used in any theorem or corollary).
