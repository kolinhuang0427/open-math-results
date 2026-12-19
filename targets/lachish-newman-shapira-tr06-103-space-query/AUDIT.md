# Blind Adversarial Audit: `lachish-newman-shapira-tr06-103-space-query`

- **Auditor:** `audit-r2-2` (Pro, independent blind audit lane)
- **Date (UTC):** `2026-12-12T07:12:05Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Blind protocol:** Read ONLY the primary source (Oded Lachish, Ilan Newman, Asaf Shapira, *"Space Complexity vs. Query Complexity"*, author full PDF `https://www.math.tau.ac.il/~asafico/count.pdf` corresponding to `ECCC TR06-103` / *Computational Complexity* 17(1):70–93, 2008, plus the ECCC TR06-103 abstract page), `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`. No files in `notes/` were opened or inspected.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check

- **Exact statement:** Verified verbatim against `count.pdf` §1.3 p. 3 (and Abstract p. 1, §5 p. 16):
  > **Conjecture 1.** *Any language in space $s(n)$ can be tested with query complexity $2^{O(s(n))}$.*
  Matches `TARGET.md` L29 and `COUNTEREXAMPLE.md` L11 word-for-word.
- **Definitions & conventions (`count.pdf` §1.1–1.3 pp. 2–4, footnote 3):**
  - Binary alphabet $\{0, 1\}$, normalized Hamming distance ($\epsilon$-far means $\ge \epsilon n$ bits must be modified).
  - Randomized two-sided error adaptive $\epsilon$-tester distinguishing $w \in L$ from $w$ $\epsilon$-far from $L$ with probability $\ge 2/3$; $q(\epsilon, n)$ is the worst-case query count on inputs of length $n$.
  - Deterministic space complexity on a standard Turing machine with a read-only input tape and a read-write work tape (counting only work-tape cells; Papadimitriou [14]), halting on all inputs.
  - Non-trivial space regime: $\Omega(\log\log n) \le s(n) \le O(\log n)$ (noting $o(\log\log n)$ is regular and $O(1/\epsilon)$-testable; Corollary 1 p. 4 explicitly considers space $O(\log\log n)$).
  - Sparse infinite sequences of input lengths $n(r) \to \infty$ are standard in the paper itself (cf. Theorem 1 $L^f = \bigcup_{r=1}^\infty X_{n(r)}$ and Theorem 2 $L = \bigcup_{i=1}^\infty C_{n_i}^\perp$).
- **`CHARTER.md` L15:** Full unconditional disproof of Conjecture 1 — constructs an explicit binary language $L_K \in \mathrm{DSPACE}(O_K(\log\log n))$ (equivalently $\mathrm{DSPACE}(\log\log n)$ by linear space compression) for every fixed $K \ge 1$ whose 2-sided error adaptive $\frac{1}{8}$-testing query complexity on the infinite sequence $N_K(d) \to \infty$ is at least $d^{Kd} = N_K(d)^{\frac{K}{K+1} - o_K(1)}$, refuting Conjecture 1 across the entire regime $\Omega(\log\log n) \le s(n) = o(\log n)$. Zero quantifier drift or partial-case violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Parameters & Bertrand bounds (§2.1):**
   - For $K \ge 1, d \ge 2$: $t = d^K \ge 2$, $M = 4 d^{K+1} \ge 16$, Bertrand's postulate gives $4 d^{K+1} + 1 \le p < 8 d^{K+1}$, $c = p - 1 \ge 4 d t \ge 16$, $q = 2^{\lceil \log_2 p \rceil} \in [p, 2p) \subset [32, 16 d^{K+1})$, $\ell_{\mathrm{del}} = \lceil \log_2(d+1) \rceil \ge 2$.
   - Primitive root $\omega \in \{2, \dots, p-1\}$ exists uniquely as the smallest generator of cyclic $\mathbb{F}_p^*$ of order $c \ge 16$. **Airtight.**
2. **Lemma 1 (Strict Length Monotonicity, L89–92):**
   - Verified $|P_d|_\Gamma = 1 + \sum_{r=1}^d (r+1)2^r = d \cdot 2^{d+1} + 1$ and $|T_d(x)|_\Gamma = c^d q + (c^d + 1)(\ell_{\mathrm{del}} + 2)$.
   - Verified $p(d+1) \ge p(d) \implies c, q, \ell_{\mathrm{del}}$ nondecreasing and $d \cdot 2^{d+1}, c^d$ strictly increasing, so $N_K(d+1) > N_K(d)$ for all $d \ge 2$. Therefore $L_K \cap \{0,1\}^{N_K(d)} = \{\mathrm{Enc}_d(x) : x \in L_0(d)\}$ has unique depth $d$. **Airtight.**
3. **Lemma 2 (Exact DFT Parity-Check Characterization of $\mathrm{RS}[c, t]_p$, L96–106):**
   - Verified geometric-sum identity $\sum_{i=0}^{c-1} \omega^{ir} \equiv -1 \pmod p$ if $c \mid r$ else $0$, orthogonality of $\mathrm{RS}[c, t]_p$ to $H_{j,i} = \omega^{ij}$ ($1 \le j \le c-t$), $\sum_{i=0}^{c-1} P(\omega^i) \equiv -P(0) \pmod p$, and full Vandermonde rank $\mathrm{rank}(H) = c - t = c - \dim \mathrm{RS}[c, t]_p$. **Airtight.**
4. **Lemma 3 (Tree Skeleton Uniqueness, L110–119):**
   - Verified induction on $d \ge 1$: relabeling endpoints $i_k, i_{k+1}$ to $d - 1$ preserves both (a) (no interior index equals $d - 1$ or $d$) and (b) for all $r \in \{1, \dots, d-1\}$ (since original endpoint values are $\ge d - 1 \ge r$), uniquely forcing $L = c^d$ and $s_\ell = \nu_c(\ell)$ for $1 \le \ell \le c^d - 1$. **Airtight.**
5. **Lemma 4 (Strong Deterministic Space Bound $O_K(\log\log n)$ on ALL Inputs, L123–162):**
   - Audited all 6 phases adversarially on malformed/rejected inputs for both space safety and guaranteed halting:
     - **Phase 1:** Enters iteration $r \ge 2$ ONLY after verifying $B_{r-1}\mathtt{\$}$ on the tape (binary length $\ge r \cdot 2^r - 2 \ge 2^r$ for $r \ge 2$), forcing $r \le \log_2 n$ on every input; all active counters/walk-indices are bounded by $r + 1$, using $O(\log r) = O(\log\log n)$ bits; $z = r$ rejects immediately on `#`, preventing wrap-around past `1^r`; exact bit offset $r + 1 - b$ verified ($b=1 \mapsto$ LSB $v_r$, $b=r \mapsto$ MSB $v_1$); `r < 2` rejects `0#1$$`. On completion with $d \ge 2$, $n > 2^{d+1}$, so $\log_2 d < \log_2\log_2 n$.
     - **Phase 2:** Trial division for $p < 8 d^{K+1}$ and brute-force order test for $\omega < p$ use $O_K(\log d) = O_K(\log\log n)$ bits.
     - **Phase 3:** Enforces opening/closing $\mathrm{Del}_d(d)$, at least one leaf, exact $q$-bit Hadamard leaf encodings of $\mathrm{val} \in \{0, \dots, p-1\}$ (decoding via $u = 2^b$ and checking all $u \in [0, q-1]$), absence of `$` inside $T$, and immediate right endmarker $\dashv$ after closing $\mathrm{Del}_d(d)$. Guarantees `rewind_to_T()` in Phases 4–6 terminates at the exact start of $T$ with $0$ extra space.
     - **Phases 4–6:** Phase 4 verifies Lemma 3(b) for $r_h = 1, \dots, d$ (rejecting immediately if `child_delims > c - 1` so the counter stays $O(\log c)$); Phase 5 verifies Lemma 2(1) at all heights $r_h = 1, \dots, d$ and $j = 1, \dots, c-t$ by accumulating $\sum \omega^{ij} v_{u_i}(x) \bmod p$; Phase 6 checks $v_{\mathrm{root}}(x) \equiv 0 \pmod p$. Every phase halts monotonically in $O_K(\log d) = O_K(\log\log n)$ space. **Airtight.**
6. **Lemma 5 (Exact Binary Hamming Distance $> \frac{3}{20} N_K(d) > \frac{1}{8} N_K(d)$, L166–187):**
   - Verified primal minimum weight claim ($\ge (c - t + 1)^d$ nonzero leaves for $z = y - x \in L_1(d)$ via $\le t - 1$ roots of a nonzero degree-$<t$ polynomial over $\mathbb{F}_p$).
   - Verified exact binary Hadamard distance $2^{m-1} = q/2$ per disagreeing leaf under `0 -> 00, 1 -> 01` (1 bit flip per disagreeing Hadamard symbol).
   - Verified every rational inequality in $\alpha(d)$: $\left(1 - \frac{t-1}{c}\right)^d > \left(1 - \frac{1}{4d}\right)^d \ge \frac{3}{4}$ (Bernoulli); $\frac{c^d+1}{c^d}\frac{\ell_{\mathrm{del}}+2}{q} \le \frac{257}{256}\cdot\frac{1}{6} < \frac{1}{5}$ (checked $d = 2$ and $d \ge 3$ separately); $\frac{d\cdot 2^{d+1}+1}{c^d q} \le \frac{1}{256}$; $\alpha(d) < \frac{1}{4}$; hence relative distance $> \frac{1}{4}\cdot\frac{3}{4}\cdot\frac{4}{5} = \frac{3}{20} > \frac{1}{8}$. **Airtight.**
7. **Lemma 6 (Heavy-Child Witness Lemma & Adaptive Query Lower Bound, L191–226):**
   - Verified induction on $r \ge 0$: $|Q| < t^r \implies |H| \le t - 1$, explicit polynomial $P(X) = -\prod_{i \in H}(1 - \omega^{-i} X)$ has $\deg P = |H| < t$, $P(\omega^i) = 0$ for $i \in H$, and $\sum_{i=0}^{c-1} P(\omega^i) \equiv -P(0) \equiv 1 \pmod p$ (including $H = \emptyset$ where $P(X) \equiv -1$). Scaling light subtrees by $P(\omega^i)$ and zeroing heavy subtrees yields $z \in L_1(r)$ with $z|_Q = 0$.
   - Verified adaptive decision-tree bijection argument: fixing internal coins $\rho$ and any leaf $\lambda$ of depth $\le t^d - 1$ fixes the queried bit set $I_\lambda$ ($|I_\lambda| \le t^d - 1$) and leaf-hit set $Q_\lambda$ ($|Q_\lambda| \le |I_\lambda| < t^d$ by disjoint leaf bit-intervals). Translating by Lemma 6's $z_\lambda \in L_1(d)$ gives a bijection $\Phi_\lambda : L_0(d) \to L_1(d)$ preserving $\mathrm{Enc}_d(\cdot)|_{I_\lambda}$, hence identical leaf reachability probabilities and **zero** TV distance between $\mathcal{D}_{\mathrm{YES}}$ and $\mathcal{D}_{\mathrm{NO}}$, contradicting $\ge 2/3$ vs $\le 1/3$. **Airtight.**
8. **Lemma 7 & Section 4 Remarks (L230–249):**
   - Verified $N_K(d) < 40 \cdot 8^d \cdot d^{(K+1)(d+1)} < 2^{3d+6} d^{(K+1)(d+1)}$, yielding $\frac{\log_2(d^{Kd})}{\log_2 N_K(d)} \to \frac{K}{K+1}$ as $d \to \infty$ and refuting $q(1/8, n) \le 2^{O(s(n))}$ for every $s(n)$ with $C_K \log\log n \le s(n) = o(\log n)$.
   - Also independently confirmed the structural remarks in §4: $\dim_{\mathbb{F}_p} L(d) = 1 + (t-1)\sum_{r=0}^{d-1} c^r$, $\min_{w \in L(d)^\perp \setminus \{0\}} |w| = t + 1$, and $\min_{w \in \mathbf{1} + L(d)^\perp} |w| = t^d$. **Airtight.**

---

## 3. Verification & Independent Adversarial Checks

- **Author `verify.py`:**
  - AST audit: imports ONLY `fractions.Fraction`, `itertools.{combinations, product}`, and `random`; zero `float` literals, zero `/` division operators, zero `float()`/`Decimal`/`math`/`numpy`/`scipy` calls.
  - Execution under `.venv/bin/python -B -W error -u targets/lachish-newman-shapira-tr06-103-space-query/verify.py`: exit code `0`, output `PASS`.
- **Independent adversarial checks (auditor scratch):**
  - Independent from-scratch $\mathbb{F}_p$ RREF verification of $\dim L(d) = 1 + (t-1)\sum_{r=0}^{d-1} c^r$ and $\mathbf{1} \notin L(d)^\perp$ on $(p=7, c=6, t=2, d=2)$ ($\dim = 8$) and $(p=5, c=4, t=2, d=3)$ ($\dim = 22$): PASS.
  - Adversarial `SpaceBoundedTM` stress suite on $d = 2, K = 1$ ($N_1(2) = 18{,}474$):
    - 200 truncations (including odd bit lengths): all rejected with `max_bits <= 50`.
    - 100 single-bit flips across prefix, delimiters, and Hadamard leaves: all rejected with `max_bits <= 50`.
    - Malicious counter prefixes $B_1\$\cdots\$B_{r_{\max}}\$0^{r_{\max}+2}$ for $r_{\max} = 2..6$ ($n$ up to $1{,}552$): all rejected with `max_bits` strictly $\le 9$ ($O(\log\log n)$).
    - Edge cases (`val == p = 17` inside Hadamard leaf, stray `$` inside $T$, $0$ leaves, $1$ leaf, all-zero codeword $0^{256}$ accepted, and Lemma 6 witness shift $x_{\mathrm{yes}} + z_3 \in L_1(2)$ agreeing on $Q_3 = \{0, 73, 255\}$ yet rejected at Hamming distance $4{,}048 / 18{,}474 \approx 0.2191 > 3/20$): all PASS.

---

## 4. Non-Blocking Minor Editorial Notes

1. `TARGET.md` line 1 is missing the opening `---` YAML frontmatter delimiter (the closing `---` is at line 10), and lines 51–55 still reflect the pre-attack screening verdict. (Harmless to the mathematical proof; recommend fixing the opening `---` before/at publication so `tools/gen_index.py` parses frontmatter cleanly.)
2. In `verify.py`, `SpaceBoundedTM._track` explicitly tracks all named registers but does not pass the anonymous Python loop index `_` in local walks (`for _ in range(b):`, `range(r+1):`, `range(q):`); each such walk counter is bounded by $\max(r+1, q)$ and contributes at most $O(\log r)$ or $O(m)$ bits, remaining strictly within $O_K(\log\log n)$.

---

## 5. What Is Not Established

- **Exact linear $\Omega(n)$ query bound in space $O(\log\log n)$:** For every fixed $\gamma > 0$, we establish $q(1/8, N_K(d)) \ge N_K(d)^{1 - \gamma}$ in space $O_K(\log\log n)$ (by choosing $K > 1/\gamma - 1$), which fully refutes Conjecture 1; whether a single language in $\mathrm{DSPACE}(\log\log n)$ achieves linear $\Omega(n)$ query complexity is not established here.
- **Dense input lengths:** The query lower bound holds on the explicit infinite sequence of input lengths $N_K(2) < N_K(3) < \cdots \to \infty$ (sufficient to refute Conjecture 1, and matching the convention of LNS Theorems 1–2); lifting to *every* sufficiently large input length $n$ via padding is not included.
- **Other open problems in `TR06-103` §5:** Does not address whether all context-free languages or all deterministic single-counter automaton languages are testable in $o(n)$ queries (`count.pdf` p. 16).
- **Formalization / peer review:** Written mathematical refutation with pure-exact zero-float algebraic and TM-simulator verification (`verify.py`); not externally peer-reviewed and not yet formalized in Lean 4.
