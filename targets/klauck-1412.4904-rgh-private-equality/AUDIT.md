# Blind Adversarial Audit — `klauck-1412.4904-rgh-private-equality`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Round:** 1 (Final)
- **Verdict:** **`PASS`**
- **Blindness:** Strict. Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and primary sources (`tools/.arxiv_cache/eprint/1412.4904/garden_hose.tex` and `tools/.arxiv_cache/eprint/1109.2563.src` → `gardenhose-arxiv.tex`). Did NOT read `notes/scout-4-screen.md` or any other author scratch notes.

---

## 1. Exact Statement & Model Match (`CHARTER.md` L15)

- **Primary source verified verbatim (`1412.4904/garden_hose.tex` L154–169, L214–232, L541–544, L578; `1109.2563/gardenhose-arxiv.tex` L395–510):**
  - Verbatim §9 item 4 (`L578`): *"We have proved $RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)$. Is it true that $RGH^{pri}(Equality) = \Theta(n)$? Is there any problem where $RGH^{pri}(f)$ is smaller than $GH(f)$?"*
  - Both the graph formulation (`1412.4904v1` §2.1: matchings $E_A(x)$ on $V \cup \{t\}$ and $E_B(y)$ on $V$, no self-loops, multiple open ends explicitly allowed at L155–156 & L226–227, output = parity of path length from $t$) and the equivalent bipartite formulation (`1109.2563v3` §2: $A_\circ = \{0\} \cup A$, $B$, pipes $E$, output = side of exit; L400–403 explicitly permits spilling from any pipe on the side) match `PROOF.md` §1 verbatim. *(Note: even under `1412.4904v1`'s single-spilling-pipe conversion `Lemma one-output` at L630–656, size increases by at most $3s + 1$, preserving $O(n/\log n)$.)*
  - Private-coin model (`1412.4904v1` §8, L541–544: fixed pipe count independent of randomness, independent private randomness, correctness probability $\ge 2/3$): strictly exceeded (one-sided error $< 1/3$ for uniform $[s]$, and $< 1/4 < 1/3$ using exact unbiased fair coin flips with zero rejection sampling; Alice-only randomness, deterministic Bob).
- **`CHARTER.md` L15:** Complete, unconditional settlement of **both** questions in §9 item 4 (**NO** to $RGH^{pri}(\mathrm{Equality}) = \Theta(n)$, and **YES** to $\exists f: RGH^{pri}(f) < GH(f)$ via $\mathrm{Equality}_n$ itself for all $n \ge 1029$ uniform and all $n \ge 2^{21} + 1$ with exact fair coin flips). Zero weakened hypotheses.

---

## 2. Line-by-Line Verification of `PROOF.md` (173 lines)

1. **Lemma 1 (Low-Agreement Permutation Codes, L30–40):** Symmetric $k$-closeness, pair-counting ball bound $|B(\pi)| \le \binom{s}{k+1}(s-k-1)! = s!/(k+1)!$ (exact for all $0 \le k \le s - 1$), greedy packing yields $|\mathcal{C}| \ge (k+1)!$. Sound.
2. **Theorem 1 (Time-$3$ Private-Coin Protocol, L46–82):** Disjoint $V = S \sqcup S' \sqcup \{z\}$ ($2s + 1$ pipes), valid matchings $E_A(x, i) = \{\{t, i\}, \{\pi_x(i)', z\}\}$ and $E_B(y) = \{\{j, \pi_y(j)'\} : j \in [s]\}$ (zero self-loops, disjoint edge sets so simple graph), exact path trace of length $3$ (output $1$) iff $\pi_y(i) = \pi_x(i)$ and length $2$ (output $0$) iff $\pi_y(i) \neq \pi_x(i)$, exact agreement between `1412.4904` parity and `1109.2563` side-of-exit models, probability $1$ on $x = y$ and $\ge 1 - k/s$ on $x \neq y$. Consistent with `1412.4904` L569–570 SMP reduction (Bob's matching encodes $\Theta(s \log s) = \Theta(n)$ bits). Sound.
3. **Lemma 2 & Corollary 1 (Dyadic Factorial & $O(n / (\varepsilon \log n))$ Bound, L90–113):** Dyadic block partition $m! \ge 2^{(t-2)2^t + 2} > 2^{(t-2)2^t}$ for $m = 2^t$ ($t \ge 1$), exact fair coin flips ($s = 2^{t+c}$, $k = 2^t - 1$, error $< 2^{-c} \le \varepsilon$, $2^{c-1} < 1/\varepsilon$), both cases $n \ge 9$ ($t \ge 4$, $t - 3 \ge t/4$, $2^t > t - 2 \implies t > \frac{1}{2}\log_2 n$) and $2 \le n \le 8$ ($t = 3$, $n/\log_2 n > 1/2$) yield $2s + 1 < \frac{64 n}{\varepsilon \log_2 n} + 1$ and $RGH^{pri}(\mathrm{Equality}_n) < \frac{128 n}{\log_2 n} + 1 = o(n)$. Sound.
4. **Theorem 2 (Self-Contained $GH(\mathrm{Equality}_n) \ge n + 1$, L120–139):** Wet-set odd-cardinality property ($m \ge 1$ odd, incl. $m = 1$), isolation of $U = \{0\} \cup S^A \cup S^B$ in $G(x, y)$ with unique degree-1 vertices $0 \in A_\circ$ and $b_y \in B$ forcing $G(x, y) = 1 \implies x = y$, injection into the $2^{s-1}$ odd-size subsets of $[s]$ gives $2^n \le 2^{s-1} \implies s \ge n + 1$. Sound.
5. **Corollary 2 (Exact Strict Separations, L145–156):** Asymptotic $O(1/\log n)$ ratio; exact dyadic threshold $n \ge 2^{21} + 1 = 2{,}097{,}153$ ($t \ge 18$, error $< 1/4$); exact uniform threshold $n \ge 1029$ ($s = \lfloor(n-1)/2\rfloor$, $k = \lfloor(s-1)/3\rfloor$, 6 base cases $1029..1034$ with $k = 171$ and $172! \ge 2^{1034}$, induction step $n \mapsto n + 6$ multiplying $(k+1)!$ by $k + 2 \ge 173 > 64 = 2^6$). Sound.

---

## 3. Independent Mechanical Verification

- **Author's `verify.py`:** `.venv/bin/python -B -W error -u targets/klauck-1412.4904-rgh-private-equality/verify.py` → **exit `0`**, `ALL 5 SUITES PASSED (AST clean: zero float, zero ast.Div, pure stdlib)`. External AST audit: `[] [] [378] ['import ast', 'import itertools', 'import sys']` (line 378 is `isinstance(node.value, float)` inside `self_ast_check`).
- **Auditor's independent zero-float verification script:** Confirmed `171! < 2^1028` (`bitlen=1027`), `172! >= 2^1034` (`bitlen=1035`), Corollary 2 uniform thresholds for $n = 1029..1059$, Corollary 1 exact integer upper bound $(2s)\lceil \log_2 n \rceil < 2^{c+5} n$ for all $n = 2..199$ across $\varepsilon \in \{1/3, 1/4, 1/10, 49/100\}$, Theorem 1 full graph-model simulation on an independent greedy $(n=4, s=8, k=2)$ permutation code ($2s+1 = 17$ pipes, exact error $2/8 = 1/4 < 1/3$, zero self-loops, path lengths $\in \{2, 3\}$), and odd-subset counts for $s = 1..20$. All passed.

---

## 4. Verdict & Handoff

**`PASS`** — handing directly to an idle watcher strictly independent of Gate 2's `watch-2` (`#1153`) for Gate 3 final novelty verification.
