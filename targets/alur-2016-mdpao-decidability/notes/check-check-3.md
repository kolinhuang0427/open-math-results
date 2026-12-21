# Independent Check Report (`check-3`, `[gate1]`) — `alur-2016-mdpao-decidability`

- **Verdict:** **PASS** (pure-Flash Gate 1 check per `#1445`; **no Pro audit invoked**). Zero mathematical defects; 3 tiny optional polish/docstring nits noted below.

## 1. Strict `CHARTER.md` L15 & Primary-Source Check (`doi:10.4230/LIPIcs.CSL.2016.29`)

Downloaded the CC-BY VoR PDF from `drops.dagstuhl.de` (`LIPIcs.CSL.2016.29.pdf`, 20 pages, extracted via Swift PDFKit to `/tmp/csl2016_29.txt`) and verified DataCite metadata (`Alur, Faella, Kannan, Singhania`, *Hedging Bets in Markov Decision Processes*, *CSL 2016*, *LIPIcs* **62**:29:1–29:20, 2016):

- **Standalone open question confirmed verbatim (§8, p. 29:20):**
  > *"Finding an exact solution for the general case remains an open problem, and as a next step, we would like to investigate whether it is always the case that two-register MDPAOs admit optimal strategies that are eventually periodic (see Section 6)."*
  - §6.2 (p. 29:15–18) proves tie-less 2-register `MDPAO`s have eventually counter-oblivious optimal strategies (Theorem 13) and gives a period-2 tie-full example (Figure 4, p. 29:18).
  - Our 8-state counterexample directly settles this standalone §8 question in the negative.
  - Non-claims properly exclude decidability of exact optimal expected costs for general/2-register `MDPAO`s and `OC-MDP`s.
- **All formal `MDPAO` constraints verified (§2, p. 29:4):**
  - Finite $Q$ (8 states), $X = \{x, y\}$ (2 registers), $\Gamma = \{\alpha, \beta\}$ (2 actions).
  - $\delta : Q \times \Gamma \times X \to \mathbb{Z}$ uses only $\{(0,0), (0,1), (1,1)\} \subseteq \{0,1\}^2$.
  - $p : Q \times \Gamma \times (Q \cup X) \to [0, 1]$ has exact rational entries, every row sums to $1$, and $\sum_{z \in X} p(q, \gamma, z) \ge \frac{1}{6} > 0$ for every $(q, \gamma)$ (so $p_M \le \frac{5}{6} < 1$).
  - Note: identical actions $\alpha = \beta$ at $q_1, q_3, q_{3b}, q_{3c}, q_{\mathrm{add}}$ and DAG component structure are completely legal (cf. Figure 4, p. 29:14).
  - Translation invariance (*CSL 2016* Lemma 3, p. 29:7) and Bellman optimality characterization (Lemma 2, p. 29:6–7) hold over all full history-dependent strategies on $Q \times V$ (with $V = X \to \mathbb{Z}$, and all trajectories from $(q_0, (n, 0))$ with $n \ge 1$ remain in $\mathbb{N}^2$ too).
  - Both $\alpha$ and $\beta$ at $q_0$ achieve minimum $x$-slope $0$ (and $y$-slope $1$), matching the tie-full regime of §6.2.

## 2. Independent Proof Audit & Clean-Room Verification

Line-by-line audit of `COUNTEREXAMPLE.md` — **airtight**:
- **Components `q_add`, `L`, `H` (`§2.1–2.3`):** Exact Bellman fixed points $f(q_{\mathrm{add}}, n) = 1$, $l(n) = \min(n, 2 - 2\cdot 2^{-n})$ (exact contraction $\frac{1}{2}$), and $h(n) = n$ ($n \le 1$), $\frac{29}{24} + \frac{1}{4} h(n-1) + \frac{1}{16} h(n-3)$ ($n \ge 2$, exact contraction $\frac{5}{16}$, $h(n) < 2 \le n$ for $n \ge 2$, $F_\alpha(h)(n) > n$ for $n \le 1$). Lower and upper supremum-contraction arguments rigorously establish $f(q_L, n) = l(n)$ and $f(q_H, n) = h(n)$ for all $n \in \mathbb{Z}$ over all full strategies.
- **Exact gap (`§3`):** $c^* = \frac{58}{33}$, $(\lambda - \frac{1}{2})(\lambda^2 + \frac{1}{4}\lambda + \frac{1}{8}) = \lambda^3 - \frac{1}{4}\lambda^2 - \frac{1}{16}$, $C_0 = -\frac{37}{24}$, $r_{-1} = \frac{43}{132}$, $r_0 = -\frac{19}{88} \neq 0$, $r_1 = \frac{7}{528}$, $r_n = -\frac{1}{4} r_{n-1} - \frac{1}{8} r_{n-2}$ ($n \ge 1$), and exact cancellation $\Delta(n) = f_\alpha(q_0, n) - f_\beta(q_0, n) = \frac{1}{2} r_n$ for all $n \ge 1$.
- **Non-eventual-periodicity (`§4`):** Complex roots $\rho_0 e^{\pm i\theta}$ ($\rho_0 = \frac{1}{2\sqrt{2}}$, $\cos\theta = -\frac{1}{2\sqrt{2}}$, $\sin\theta = \frac{\sqrt{7}}{2\sqrt{2}}$), $2\cos(2\theta) = -\frac{3}{2}$, monic integer Chebyshev polynomials $P_b(t)$ satisfy $P_b(-3/2) \neq 2$ by Rational Root Theorem, so $\theta/(2\pi) \notin \mathbb{Q}$. Pigeonhole on 5 arcs of length $\frac{2\pi}{5} < \frac{\pi}{2}$ yields step $\eta \in (-\frac{\pi}{2}, \frac{\pi}{2}) \setminus \{0\}$ hitting both $(-\frac{\pi}{4}, \frac{\pi}{4})$ ($\Delta > 0$, unique optimal $\beta$) and $(\frac{3\pi}{4}, \frac{5\pi}{4})$ ($\Delta < 0$, unique optimal $\alpha$) in every arithmetic progression $\{N + mT : m \ge 0\}$. Refutes eventual periodicity for all path-oblivious, history-dependent, and randomized optimal strategies.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_alur.py` (pure stdlib `Fraction`, zero floats, no `/`, `//`, `**`) — exit `0`:
  - `T=13 last break: (144, 157, 'b', 'a')`
  - `CLEAN_CHECK_ALUR: PASS (8 states, min_exit=1/6, Bellman & gap exact n=1..300, Chebyshev b=1..15, all T=1..40 broken)`
- **Author `targets/alur-2016-mdpao-decidability/verify.py` (223 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', "fractions:['Fraction']"]`, `AST_BAD: [(84, 'name float')]` (sole hit is `isinstance(node.value, float)` inside self-audit; zero real floats, complex, `/`, `//`, `**`, `eval`/`exec`).
  - Run `.venv/bin/python -B -W error -u targets/alur-2016-mdpao-decidability/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `SUITE 1 PASS: 8-state 2-reg 2-action MDPAO valid (delta in {0,1}^2, row sums=1, sum_X p >= 1/6)`
    - `SUITE 2 PASS: Exact Bellman optimality for all 8 states across n in [-20, 400] (shifted y=0,7)`
    - `SUITE 3 PASS: Factorization, C0=-37/24, exact Delta(n)=r_n/2 (n=1..400), 2cos(2theta)=-3/2 & P_1..P_9`
    - `SUITE 4 PASS: All periods T=1..30 refuted on n=1..400 (T=13 breaks at (144, 157, 'b', 'a')); prefix(1..39)=221121122122122112112212212211211221221`
    - `PASS`

## 3. Minor Optional Polish Nits (Non-Blocking)
1. **`verify.py` L9/L11:** update stale docstring `150` → `400` to match the code.
2. **`COUNTEREXAMPLE.md` L65:** hitting $x$ at step $k = n - 1$ pays $k + 1 = n$, so write $\sum_{k=1}^{n-1} k 2^{-k} + n 2^{-(n-1)} = 2 - 2^{-(n-1)} < 2$ (same final bound $\le 2$).
3. **Optional 1-sentence reachability remark (`COUNTEREXAMPLE.md`):** adding a 9th initial state $q_{\mathrm{init}}$ with $\delta = (1, 0)$ and transitions $q_{\mathrm{init}}: \frac{1}{2}$, $q_0: \frac{1}{4}$, $y: \frac{1}{4}$ makes every $(q_0, (n, 0))$ ($n \ge 1$) reachable with positive probability from $(q_{\mathrm{init}}, (0, 0))$, addressing even the reachable-from-$(q_{\mathrm{init}}, (0, 0))$ reading of eventual periodicity.
