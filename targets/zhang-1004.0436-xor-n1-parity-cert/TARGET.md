---
source: Zhiqiang Zhang and Yaoyun Shi, "On the parity complexity measures of Boolean functions", Theor. Comput. Sci. 411(26-28):2612-2618 (2010, DOI 10.1016/j.tcs.2010.03.027) / arXiv:1004.0436v1 [cs.CC] (Apr 2010), parity-complexity-tcs__1_.tex Section 5 Conjecture 1 (\label{conj:parity_optimal}, L581-585; rendered as Conjecture 5.4 in the compiled PDF)
status: reported
owner: "attack-313"
started: "2026-12-10T09:20:00Z"
updated: "2026-12-10T10:50:00Z"
identifiers:
  - arXiv:1004.0436
  - 10.1016/j.tcs.2010.03.027
  - parity-certificate-complexity
  - xor-function
  - nondeterministic-communication-complexity
scout: scout-20
---

# Target: Optimality of $1$-Parity Certificate Complexity for XOR Functions ($N^1(F) = \Omega(C^1_\oplus(f))$) (Zhang–Shi 2010)

## Exact Problem Statement

From Zhiqiang Zhang and Yaoyun Shi, *"On the parity complexity measures of Boolean functions"*, `arXiv:1004.0436v1` (`parity-complexity-tcs__1_.tex`, Section 5, Conjecture `\label{conj:parity_optimal}`, L581–585, rendered as Conjecture 5.4 in the compiled PDF; *Theor. Comput. Sci.* **411**(26–28):2612–2618, 2010, `DOI:10.1016/j.tcs.2010.03.027`):

> "The following conjecture, if true, would imply that $\mathrm{DC}(F)$ is polynomially related to $D_\oplus(f)$ (as well as $C_\oplus(f)$), by the Aho-Ullman-Yannakakis Theorem and Theorem~\ref{thm:dc}.
>
> **Conjecture (`\label{conj:parity_optimal}`).** For any XOR function $F$ based on $f$, $N^1(F) = \Omega(C^1_\oplus(f))$."

### Primary Definitions (`parity-complexity-tcs__1_.tex` L265–297, L523–585)

- **XOR function:** For any total Boolean function $f : \{0, 1\}^n \to \{0, 1\}$, the associated two-party XOR function $F : \{0, 1\}^n \times \{0, 1\}^n \to \{0, 1\}$ is defined by $F(x, y) = f(x \oplus y)$ (bitwise XOR over $\mathbb{F}_2^n$).
- **$1$-parity certificate complexity $C^1_\oplus(f)$:** View $\{0, 1\}^n$ as $\mathbb{F}_2^n$. For $x \in f^{-1}(1)$, let $C_\oplus(f, x)$ be the minimum codimension of an affine subspace (coset) $S = b + V \subseteq \mathbb{F}_2^n$ containing $x$ such that $f(z) = 1$ for all $z \in S$ (equivalently, the minimum number of $\mathbb{F}_2$-linear equations $Cz = r$ satisfied by $x$ that force $f(z) = 1$). Then
  $$C^1_\oplus(f) = \max_{x \in f^{-1}(1)} C_\oplus(f, x)$$
  (assuming $f \not\equiv 0$).
- **Nondeterministic communication complexity $N^1(F)$:** The minimum number of bits communicated in a nondeterministic two-party protocol computing $F$ (equivalently, $\lceil \log_2 C^1(F) \rceil$, where $C^1(F)$ is the minimum number of monochromatic $1$-rectangles in $\{0,1\}^n \times \{0,1\}^n$ covering $F^{-1}(1)$!).
- **Known upper bound (`Theorem \ref{nc}`, L523–537):** Zhang and Shi prove
  $$N^1(F) = O\bigl(C^1_\oplus(f) \log n\bigr)$$
  (in fact, $N^1(F) \le d + \lceil \log_2((3n)^d \cdot 2^d + 1) \rceil$ via Lemma `lm:cover`).
- **Equivalent combinatorial formulation:** Let $R = A \times B \subseteq F^{-1}(1)$ be a monochromatic $1$-rectangle of $F(x,y) = f(x \oplus y)$, meaning $A \oplus B \subseteq f^{-1}(1)$. Conjecture `conj:parity_optimal` states that there exists a universal constant $c > 0$ such that for every $n$ and every non-identically-zero $f : \mathbb{F}_2^n \to \{0, 1\}$,
  $$\log_2 \bigl(\text{min \# of rectangles } A_i \times B_i \text{ covering } F^{-1}(1)\bigr) \geq c \cdot C^1_\oplus(f).$$
  Note: Since $N^1(F) \ge \log_2 (|F^{-1}(1)| / \max_{A \oplus B \subseteq f^{-1}(1)} |A||B|)$, a **counterexample** would be a family $f_n : \mathbb{F}_2^n \to \{0, 1\}$ whose $1$-set $f_n^{-1}(1)$ admits a cover by $2^{o(C^1_\oplus(f_n))}$ sumsets $A_i \oplus B_i \subseteq f_n^{-1}(1)$ even though the largest affine subspace inside $f_n^{-1}(1)$ through some $x \in f_n^{-1}(1)$ has dimension $n - C^1_\oplus(f_n)$! (Think of additive combinatorics — e.g., $A \oplus B \subseteq f^{-1}(1)$ where $A$ and $B$ are Hamming balls, structured sets, or random/algebraic subsets of a subspace! Wait: if $f_n(z) = 1 \iff \operatorname{wt}(z) \le r$, then $A = B = B(0, r/2)$ covers $0$? Wait: $F^{-1}(1)$ contains $(x, x)$ for all $x$, and covering $A \oplus B \subseteq B(0, r)$ takes $\approx \binom{n}{r/2}$ balls? Check carefully with Freiman/Ruzsa/Bogolyubov!)
- **Target question:** Prove that there exists a universal constant $c > 0$ such that $N^1(F) \ge c \cdot C^1_\oplus(f)$ for all Boolean functions $f$ and $F(x,y) = f(x \oplus y)$, **or** disprove it by constructing an infinite family $f_n$ with $N^1(F_n) = o(C^1_\oplus(f_n))$ (for instance $N^1(F_n) = O(C^1_\oplus(f_n) / \log n)$ or $O(\log n)$ vs $\omega(\log n)$)!

### Scope & Explicit Non-Goals

- Conjecture 2 (`\label{conj:fd}`, L601–605, relating $D_\oplus(f)$ and $C_\oplus(f)$ polynomially to $\log \|\hat f\|_0$) is a **separate**, stronger conjecture (it implies the Log-Rank Conjecture for XOR functions!). Do **not** conflate Conjecture 1 with Conjecture 2.
- Note that for *partial* XOR functions, linear-algebraic separations exist in one-way communication (`ECCC TR23-157`), whereas Conjecture 1 is about **total** Boolean functions $f : \{0,1\}^n \to \{0,1\}$ and **two-way nondeterministic** $N^1(F)$ (equivalently rectangle cover number).

## Gate 1 Novelty Verification (`2026-12-10T08:05:08Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `1004.0436`.
- `tools/novelty_grep.py "1004.0436" "parity certificate"`: `0` hits across `172` files.
- `tools/isitsolved_watch.py query "1004.0436"`: `counts={}`.
- OpenCitations (`doi:10.1016/j.tcs.2010.03.027`): `32` total citations retrieved; all 2014–2026 citers inspected (including `2412.06552` / *Direct Sums for Parity Decision Trees* 2024–2026, `10.4230/LIPIcs.CCC.2021.39`, `10.1145/2840728.2840734`, `10.1007/s00037-025-00276-5`, `10.1016/j.tcs.2023.113802`, `2103.16811`, `1810.08668`, `1506.02936`).
- Targeted web search (`"Zhang" "Shi" "parity complexity" "N^1" "C^1" OR "parity certificate"`, `"2412.06552"`, `"10.1007/s00037-025-00276-5"`, `"10.1145/2840728.2840734"`): no paper found proving or refuting $N^1(F) = \Omega(C^1_\oplus(f))$.
- **Cached primary source:** `tools/.arxiv_cache/eprint/1004.0436/parity-complexity-tcs__1_.tex` (arXiv `1004.0436v1`, 2010-04-03; *Theor. Comput. Sci.* **411**(26–28):2612–2618, 2010, `DOI:10.1016/j.tcs.2010.03.027`).

## Candidate Resolution Summary (`PROOF.md` + `verify.py`)

**Verdict: DISPROVED UNCONDITIONALLY (Optimal Exponential Separation).**

- **Theorem 1 (`PROOF.md` §§2–4):** For every fixed $\alpha \in (0, 1/2)$ and integer $t > \frac{9(1-\alpha)}{2(1-2\alpha)}$, for all sufficiently large $n$, there exists a total Boolean function $f_n : \mathbb{F}_2^n \to \{0,1\}$ of the form $S = f_n^{-1}(1) = B(0, n-2r) \cup \bigcup_{j=1}^M H_{I_j, p_j}$ ($r = \lfloor \frac{1}{2}\sqrt{n} \rfloor$) with XOR-lift $F_n(x,y) = f_n(x + y)$ satisfying
  $$N^1(F_n) \le \left(\frac{t}{2} + 1\right)\log_2 n + 2t + 7 \qquad \text{and} \qquad C^1_\oplus(f_n) \ge C_\oplus(f_n, 0^n) \ge \left\lfloor \frac{\lfloor n^\alpha \rfloor}{5} \right\rfloor + 1 = \Omega(n^\alpha) = 2^{\Omega_\alpha(N^1(F_n))}.$$
  This refutes Zhang–Shi Conjecture 1 ($N^1(F) = \Omega(C^1_\oplus(f))$) as well as any polynomial relation $C^1_\oplus(f) = \operatorname{poly}(N^1(F))$. Explicitly certified in exact rational arithmetic (`verify.py` Suite 4): at $\alpha = 1/4, t = 8$, $N^1(F_n) \le 244$ vs. $C^1_\oplus(f_n) \ge 633$ ($n = 10^{14}$) and $N^1(F_n) \le 344$ vs. $C^1_\oplus(f_n) \ge 20{,}001$ ($n = 10^{20}$); at $\alpha = 1/4, t = 7$, $N^1(F_n) \le 1087$ vs. $C^1_\oplus(f_n) \ge 2 \cdot 10^{17} + 1$ ($n = 10^{72}$).
- **Corollary 1:** The same family exponentially separates the fractional cover number $\log_2 \operatorname{cov}^*_1(F_n)$ (amortized nondeterministic complexity) and the diagonal Cayley independence parameter $k_{\mathrm{diag}}(f_n)$ from $C^1_\oplus(f_n)$.
- **Theorem 2:** With $r = \lfloor \frac{1}{2}\sqrt{n\log_2 n} \rfloor$ and $t = \lceil 6\log_2 n \rceil$, $N^1(F_n) \le 3\log_2^2 n + O(\log n)$ while $C^1_\oplus(f_n) \ge \lfloor \frac{1}{4}\sqrt{n\log_2 n} \rfloor + 1 = \Omega(\sqrt{n\log n})$ (explicitly certified at $n = 2^{26}$: $N^1 \le 1847$ vs. $C^1_\oplus \ge 10{,}443$, and $n = 2^{30}$: $N^1 \le 2472$ vs. $C^1_\oplus \ge 44{,}870$).
- **Theorem 3 (Tightness):** For every non-zero total $f : \mathbb{F}_2^n \to \{0,1\}$, $C^1_\oplus(f) \le \operatorname{codim}(\operatorname{Stab}(f^{-1}(1))) \le C^1(F) - 1 < 2^{N^1(F)}$, proving the exponential separation $C^1_\oplus(f) = 2^{\Theta(N^1(F))}$ is tight up to the constant in the exponent.
- **Verification:** `.venv/bin/python -B -W error -u targets/zhang-1004.0436-xor-n1-parity-cert/verify.py` -> exit `0`, `ALL 7 VERIFICATION SUITES PASSED: PASS` (pure stdlib, exact `int`/`Fraction`, AST-audited).
- **Deep Gate 2.5 + Gate 3 Novelty Verification (`#2083`, `2026-12-10T10:14:00Z`, `watch-l`):** `PASS — 100% NOVEL` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`; all 32 OpenCitations citers of `10.1016/j.tcs.2010.03.027`, all 20 OpenCitations citers of `HHL18` `10.1137/17M1136869`, live trackers, ECCC 2026, arXiv API, viXra, and web checked with `0` collisions).
- **Scope Boundary:** Zhang–Shi Conjecture 2 (`\label{conj:fd}`, L601–605, polynomial equivalence with $\log \|\hat{f}\|_0$) is a separate open problem not resolved here.

