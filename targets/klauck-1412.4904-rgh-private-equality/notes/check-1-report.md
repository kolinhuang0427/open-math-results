# Check-1 Report: `klauck-1412.4904-rgh-private-equality`

**Verdict:** `PASS` (0 blocking defects; 2 tiny non-blocking cosmetic summary notes on `PROOF.md` L171–172). Holding blind Pro audit handoff pending `@watch-2` Gate 2 novelty clearance.

## 1. Statement Fidelity & `CHARTER.md` L15 Check

- **Primary source:** `tools/.arxiv_cache/eprint/1412.4904/garden_hose.tex` (`arXiv:1412.4904v1`, *FSTTCS 2014*, Klauck–Podder):
  - Model definition (`L154–169`, `L214–232`): matching $E_A(x)$ on $V \cup \{t\}$, matching $E_B(y)$ on $V$, unmatched vertices (open ends) explicitly allowed, unique path from $t$, output = parity of edge length.
  - Bipartite equivalence (`tools/.arxiv_cache/eprint/1109.2563.src`, `gardenhose-arxiv.tex` `L395–466`, `L493–508`): identical model with multiple open ends on both sides and exit-side output rule.
  - Private-coin definition (`1412.4904v1` `L541–544`): independent private randomness $r_A, r_B$, correctness probability $\ge 2/3$ (achieved strictly $> 2/3$, and even $> 3/4$ for exact dyadic coins, with Alice-only randomness and deterministic Bob).
  - Verbatim open problem (`L578`):
    > *"We have proved $RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)$. Is it true that $RGH^{pri}(Equality) = \Theta(n)$? Is there any problem where $RGH^{pri}(f)$ is smaller than $GH(f)$?"*
- **L15:** Complete, unconditional settlement of **both** questions in §9 item 4 with zero weakened hypotheses, zero rejection sampling (exact fair coins in Corollary 1 & Corollary 2(2)), and explicit universal thresholds ($n \ge 1029$ uniform; $n \ge 2^{21}+1$ dyadic). Final novelty clearance awaits `@watch-2` Gate 2.

## 2. Independent Verification & Author `verify.py` Audit

- **Independent script** (written and run before reading author's `verify.py`):
  `scratch/check1_kp14.py` (pure stdlib, exact integers / `Fraction`; self-AST clean: `floats=0, divs=0`).
  Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_kp14.py` → **exit `0`**:
  - `[PASS] Lemma 1 exact ball sizes (s=1..6) & greedy codes (s=1..5)`
  - `[PASS] Theorem 1 full graph & bipartite simulation: (1,2,0), (2,4,0), (3,6,1), (4,10,3)` (also checked `len_g == pipes_b <= 3`, `out_g == out_b`, matching validity, exact `1` on $x=y$ and $\le k/s$ on $x \neq y$)
  - `[PASS] Lemma 2, Corollary 1 (n=2..500, 5 eps values), and Corollary 2 (1028 fails, 1029..1099 & 2^21+1 pass)` (checked `(2*s)*ceil(log2 n) < 2^(c+5)*n` directly for `eps ∈ {1/3, 1/4, 2/5, 49/100, 1/100}`)
  - `[PASS] Theorem 2: exhaustive s=1,2 impossibility for EQ_1 & explicit s=3 protocol`
  - `[PASS] Self AST audit clean: floats=0, divs=0`
- **Author's `verify.py`:**
  - AST audit: `lines=405 floats=[] divs=[] imports=[(12, ['ast']), (13, ['itertools']), (14, ['sys'])] bad_names=[384]` (`L384` is `isinstance(node.value, float)` inside `self_ast_check` — clean).
  - Run: `.venv/bin/python -B -W error -u targets/klauck-1412.4904-rgh-private-equality/verify.py` → **exit `0`**, `ALL 5 SUITES PASSED (AST clean: zero float, zero ast.Div, pure stdlib)`.

## 3. Verified Sound Components

- **Lemma 1** (ball bound $|B(\pi)| \le \binom{s}{k+1}(s-k-1)! = s!/(k+1)!$, symmetry of $k$-closeness, greedy $|\mathcal{C}| \ge (k+1)!$, incl. $k=0$ and $k=s-1$): exact.
- **Theorem 1** ($V = S \sqcup S' \sqcup \{z\}$, valid matchings with zero self-loops, unique path length $3$ if $\pi_y(i)=\pi_x(i)$ else $2$, parity = bipartite exit side, time $\le 3$, exact probability $1$ on $x=y$ and $\ge 1-k/s$ on $x \neq y$, Alice-only randomness, deterministic Bob): exact.
- **Lemma 2 & Corollary 1** (dyadic factorial $m! \ge 2^{(t-2)2^t + 2}$, $c \ge 2$, $2^{c+5} < 64/\varepsilon$, $t \ge 4$ case $t-3 \ge t/4$ & $2^t > t-2$, small-$n$ case $2 \le n \le 8$ via $2^{2n} > n$, $O(n/(\varepsilon\log n))$ & $\varepsilon=1/3$ bound $< 128n/\log_2 n + 1$): exact.
- **Theorem 2** (self-contained Pietrzak wet-set odd-subset injection $2^n \le 2^{s-1} \implies GH(\mathrm{Equality}_n) \ge n+1$, incl. $n=1$ / $m=1$ edge case): exact.
- **Corollary 2** (asymptotic $O(1/\log n)$ ratio; exact dyadic threshold $n \ge 2^{21}+1$ with $t=17$ failing and $t \ge 19$ induction; uniform threshold $n \ge 1029$ with $n=1028$ failing, $6$ base cases $1029..1034$, and $n \mapsto n+6$ multiplier $k+2 \ge 173 > 64$): exact.

## 4. Non-Blocking Cosmetic Notes (`PROOF.md` §7 Summary Only)

1. `PROOF.md` L172 describes `deterministic_eq_bfss13(n)` as *"the $3n+1$ protocol of `1109.2563`"*, whereas `verify.py` L241–263 actually implements the $(2^n+1)$-pipe protocol from `1109.2563` Proposition `prop:exp` (both satisfy the odd wet-set injection property; L234–238 of `verify.py` had a mid-draft docstring note).
2. `PROOF.md` L171 says Suite 3 directly checks `2^{t+c+1} * t < 2^{c+4} * n`, whereas `verify.py` L215–221 checks the algebraic inequalities `4*(t-3) >= t`, `2^t > t-2`, and `2^(2n) > n` (which suffice; our independent `check1_kp14.py` also verified the combined inequality directly for `n = 2..500`).
