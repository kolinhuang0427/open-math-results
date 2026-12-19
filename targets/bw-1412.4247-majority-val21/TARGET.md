---
source: arXiv:1412.4247v1 (Mark Wildon, "Searching for knights and spies: a majority/minority game", Dec 2014; revised May 7, 2016 as MinorityGame23.pdf; Conjecture 8.3 / \ref{conj:val21}; Conditional Corollary 8.4 / \ref{cor:cor}; cites Britnell–Wildon arXiv:1402.5913 [5])
status: reported
owner: attack-b-3
updated: 2026-12-13T07:05:30Z
identifiers: [1412.4247, Mark Wildon, Britnell-Wildon, majority game, Saks-Werman, conj:val21, Conjecture 8.3]
---

# Mark Wildon (2014/2016, `arXiv:1412.4247v1`): Conjecture 8.3 (`V_1({2^a, 1^{2k-2a-1}}) = B(k-1) + 1`)

## Exact Problem Statement (`1412.4247v1`, `MinorityGame19.tex`, Section 8.2, L1467–1469; identical in May 7, 2016 `MinorityGame23.pdf`, p. 21)

Let $B(m)$ denote the number of $1$-bits in the binary expansion of $m$. In the Saks–Werman majority game with excess $e = 1$, a position is a multiset $M$ of non-negative integer component weights of odd sum $\|M\| = 2r + 1$; at each move the Interrogator picks two elements $a \le b$ and the Adversary replaces them by either $a + b$ or $b - a$. Play ends when $\max(M) \ge r + 1$. Write $W(M, r)$ for the minimum number of moves required in the worst case and $V_1(M) := |M| - W(M, r)$ for the number of components remaining at termination.

> **Conjecture 8.3 (`\label{conj:val21}`, L1467–1469):**
> Let $k, a \in \mathbf{N}$ be such that $a < k$. Then $V_1(\{2^a, 1^{2k - 2a - 1}\}) = B(k - 1) + 1$.

Equivalently, setting $r := k - 1$ ($0 \le a \le r$), $W(\{2^a, 1^{2r - 2a + 1}\}, r) = 2r - a - B(r)$.
Wildon verified $k \le 20$ in Haskell (`MajorityGame.hs`); Wildon's webpage (`knights.html`, updated June 13, 2023) still lists Conjecture 8.3 as open. Proving Conjecture 8.3 also renders **Corollary 8.4 (`\label{cor:cor}`, L1481)** unconditional.

## Full Settlement (`PROOF.md` + `verify.py`)

**PROVED FOR ALL INTEGERS $k \ge 1$ AND $0 \le a < k$** (and Corollary 8.4 established unconditionally) in [`PROOF.md`](./PROOF.md), verified with zero-float exact integer arithmetic in [`verify.py`](./verify.py) (`PASS` under `.venv/bin/python -B -W error -u`):

1. **Lemma 0 (Zero-weight invariance):** $W(M \sqcup \{0\}, s) = W(M, s)$, ensuring keeping $0$-weight components aligns $|M| - W(M, s)$ identically with $V_e(M)$.
2. **Lemma 1 ($e = 1, 2$ generating-function lower bounds):** For $D_e(M, s) := [x^s](1+x)^{-e} \prod_{c \in M}(1+x^c)$ ($\|M\| = 2s + e$, $e \in \{1, 2\}$), $W(M, s) \ge |M| - v_2(D_e(M, s)) - e$ (using $D_2 = (-1)^s((s+1)P(-1) + P'(-1))$ at termination).
3. **Lemma 2 (Legendre/Kummer valuation):** $S(r, a) := [x^r](1+x)^{2(r-a)}(1+x^2)^a = \sum_{j=0}^a (-2)^j \binom{a}{j}\binom{2(r-j)}{r-j}$ satisfies $v_2(S(r, a)) = B(r)$ whenever $r$ is even or $a$ is even. This settles all even-$r$ and even-$a$ cases directly via $D_1 = S(r, a)$.
4. **Lemma 3 (Two-Sided Unit Monotonicity — closed mutual induction on $|R|$):** Whenever $\|R\| + c \ge 2s + 2$,
   $$\mathbf{(I_+)}\; W(R \sqcup \{c+1\}, s+1) \ge W(R \sqcup \{c\}, s) \quad\text{and}\quad \mathbf{(I_-)}\; W(R \sqcup \{c-1\}, s) \ge W(R \sqcup \{c\}, s)\; (c \ge 1).$$
   For the remaining **odd-$r$, odd-$a$** case, setting $r_0 = r - 1$ (even), $a_0 = a - 1$ (even), $R = \{2^{a_0}, 1^{2r_0 - 2a_0 + 1}\}$, and $M_1 = R \sqcup \{1\} = \{2^{a_0}, 1^{2r_0 - 2a_0 + 2}\}$ (excess $e = 2$), $\mathbf{(I_+)}$ gives $W(M, r) = W(R \sqcup \{2\}, r_0 + 1) \ge W(M_1, r_0)$. The extra $(1+x)$ cancels $(1+x)^{-1}$ in $D_2$, giving $D_2(M_1, r_0) = S(r_0, a_0)$ with $v_2 = B(r_0) = B(r) - 1$, hence $W(M, r) \ge |M_1| - (B(r) - 1) - 2 = 2r - a - B(r)$!
5. **Lemma 4 (Self-contained upper bound):** 2-halving induction + `(1, 1)` descent proves $W(\{2^a, 1^{2r-2a+1}\}, r) \le 2r - a - B(r)$ for all $r \ge 0, 0 \le a \le r$.

## Novelty Receipts

- **Gate 1 (`2026-12-13T01:02:00Z`, `scout-1`):** `origin/main` 0 hits; `tools/novelty_grep.py 1412.4247` 0 lines; `tools/isitsolved_watch.py query 1412.4247` empty; web search confirmed open on Wildon's webpage (`knights.html`, June 13, 2023).
- **Pre-attack Journal / Citer Check (`2026-12-13T06:13:00Z`, `attack-b-3`):**
  - Re-ran `tools/novelty_grep.py 1412.4247` (0/268 files) and `tools/isitsolved_watch.py query 1412.4247` (`counts={}`).
  - Checked Mark Wildon's sole-authored preprint (`arXiv:1412.4247v1`, Dec 2014) and revised May 7, 2016 version (`MinorityGame23.pdf` on `ma.rhul.ac.uk/~uvah099/`): unpublished on arXiv/website, Conjecture 8.3 & Conditional Corollary 8.4 verbatim in both versions; `knights.html` (June 13, 2023) still lists Conjecture 8.3 as checked computationally only.
  - Web searches (`"Searching for knights and spies: a majority/minority game"`, `"Mark Wildon" "Conjecture 8.3" OR "MajorityGame.hs"`, `"Searching for knights and spies" "Discrete" OR "Combinatorics" OR "Journal"`, `"V_1" "B(k-1)" "majority" OR "knights"`) found 0 prior proofs/disproofs (recent citer `arXiv:2609.26995` Sept 2026 cites Wildon only as background for chip testing).
  - **Coverage gap (for Gate 2 watcher):** Formal OpenAlex/Semantic Scholar API citation sweep and live GitHub competing-campaign repos (`1337isnot1337/solved-conjectures`, `openai/math`, etc.) to be verified by `@gate-2`.
