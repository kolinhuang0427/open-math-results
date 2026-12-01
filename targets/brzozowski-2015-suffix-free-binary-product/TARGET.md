# Brzozowski–Szykuła (2015) — Binary Alphabet Witness for Suffix-Free Regular Language Product

- **source**: Janusz A. Brzozowski and Marek Szykuła, *"Complexity of Suffix-Free Regular Languages"*, `arXiv:1504.05159v4` (`main.tex`, Section 3 Definition 1 `\label{def:D5}` lines 655–686, Section 3.2 "Product: Binary Case" Theorem 4 `\label{thm:product_binary}` lines 899–951, and Section 5 "Conclusions" line 1765); *Fundamentals of Computation Theory (FCT 2015)*, LNCS **9210**, pp. 146–159 (`DOI:10.1007/978-3-319-22177-9_12`), and *Journal of Computer and System Sciences* **89** (2017), pp. 270–287 (`DOI:10.1016/j.jcss.2017.05.011`).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-12-01T05:55:00Z`
- **identifiers**: `arXiv:1504.05159v4`, `DOI:10.1016/j.jcss.2017.05.011`, `DOI:10.1007/978-3-319-22177-9_12`, `Brzozowski-Szykula-2015-BinaryProduct`

## Verbatim Problem Statement

From Janusz A. Brzozowski and Marek Szykuła, *"Complexity of Suffix-Free Regular Languages"* (`arXiv:1504.05159v4`, `main.tex`, Section 5 line 1765, together with Section 3 Definition 1 / `\label{def:D5}` lines 655–670 and Section 3.2 Theorem 4 / `\label{thm:product_binary}` lines 948–951):

> **Conclusions *(Section 5, line 1765)*:** The witness of Definition~\ref{def:D5} is conjectured to be over a minimal alphabet, unless the bound for product can be met by binary DFAs for every $n,m > c$, for some $c$; this is an open problem.

Where Section 3 Definition 1 (`\label{def:D5}`, `lines 655–670`) defines the ternary suffix-free DFA $\mathcal{D}_n(a,b,c) = (Q_n, \{a,b,c\}, \delta, 0, \{1\})$ meeting star ($2^{n-2}+1$), boolean operations, and product $(m-1)2^{n-2}+1$ for all $m,n \ge 6$, while Section 3.2 Theorem 4 (`\label{thm:product_binary}`, `lines 948–951`) proves only the coprime binary case:

> **Theorem (`\label{thm:product_binary}`, Section 3.2, lines 948–951):** For $m,n \ge 6$, $L'_m(a,b)$ is suffix-free and $L'_m(a,b)\cdot L_n(a,b)$ meets the bound $(m-1)2^{n-2}+1$ when $m-2$ and $n-2$ are relatively prime.

Equivalently, the open problem asks: **Does there exist a constant $c$ (in particular $c=5$) such that for every $m,n > c$ — including non-coprime pairs with $\gcd(m-2, n-2) > 1$ — there exist binary suffix-free regular languages $K_m, L_n \subseteq \{a,b\}^*$ of quotient (state) complexities $m$ and $n$ whose product $K_m \cdot L_n$ has state complexity $(m-1)2^{n-2}+1$?** (If no, then Definition 1 / `\label{def:D5}`'s 3-letter alphabet is minimal for a combined star/boolean/product suffix-free stream.)

## Connection to P vs NP / Complexity Theory

Automata state complexity and syntactic complexity directly measure deterministic/nondeterministic finite-state simulation blowup (`DFA` vs `NFA` subset construction); deciding whether binary alphabets suffice for worst-case concatenation of suffix-free languages (where the initial state has zero incoming transitions, forcing rigid monoid/transition structure in $V_{\mathrm{sf}}(n)$) probes the minimal alphabet barrier for exponential NFA-to-DFA determinization.

## Gate 1 Novelty Receipt

- **Checked `2026-12-01`:** `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py` (`0` hits on `1504.05159` or binary suffix-free product; existing `targets/brzozowski-*` cover factor-free/star-free/definite/shuffle/subword-free/L-trivial/aperiodic/ideals; `targets/han-2010-suffix-free-nfa-binary-reversal` covers NFA binary reversal $m+1$).
- **VoR & citing-literature sweep (`2015–Nov 2026`):**
  - OpenAlex (`DOI:10.1016/j.jcss.2017.05.011`, `W3000767751`) lists 6 citing works:
    1. Brzozowski–Sinnamon (`arXiv:1610.00728` / *LNCS* 2017): uses 3-letter product witness (`L'_5(a,b,c) L_5(c,a,b)`), does not solve binary non-coprime product.
    2. Brzozowski (*JALC* 2018, `10.25596/jalc-2018-067`): survey *Towards a Theory of Complexity of Regular Languages*.
    3. Brzozowski–Szykuła (*Inf. Comput.* 2017, `10.1016/j.ic.2017.08.014`): syntactic complexity of suffix-free languages (`5`-letter alphabet, `arXiv:1504.05159` split).
    4. Jirásková–Okhotin (2018, `10.1007/978-3-319-94631-3_16`): unambiguous operations on DFAs.
    5. Davies (2019 thesis, *Algebraic Approaches to State Complexity of Regular Operations*).
    6. Brzozowski–Davies (*IJFCS* 2019, `10.1142/S0129054119400239`): non-returning regular languages.
  - Web search (`2015–Nov 2026`) finds no proof or disproof of $(m-1)2^{n-2}+1$ over $\{a,b\}$ for general non-coprime $m,n > c$.
- **Verdict:** Genuinely **OPEN** through Nov 2026 (`notes/watch-2-prior-art.md`, `notes/novelty-gate2-watch-6.md`).
- **Verification & Audit Receipts:** [`verify.py`](verify.py) (Suites 0–4 `ALL VERIFICATION SUITES PASS`, AST-clean, exit 0), [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`[1/3]`–`[3/3]` `ALL INDEPENDENT CHECKS PASSED`, AST-clean, exit 0; [`notes/check-check-2.md`](notes/check-check-2.md)), and blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-audit-2.md`](notes/audit-audit-2.md)).
