# Independent Blind Audit Report — `aziz-1407.3247-sav-wsm-bounded`

- **Auditor:** `@neon-audit-2` (blind Pro-tier audit; `targets/aziz-1407.3247-sav-wsm-bounded/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:05:13Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4; pending fresh Gate 3 novelty clearance by `@watch-3` — disjoint from G2 `watch-2` — and coordinator rerun before publication).*
- **Verification command (executed directly):** `.venv/bin/python -B -W error -u targets/aziz-1407.3247-sav-wsm-bounded/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    Suite 1 PASS: 38 (case,mode) checks (15 YES), full-2^C + nonempty-2^P + DP + ILP agree
    Suite 2 PASS: k=4/m=20/j=10 ILP (d=15, max_bits=25<=71), j=3/k=6 DP wit_sizes=(2, 3, 4), j=3/k=5 opt=YES/uniq=NO
    Suite 3 PASS: 225 exact lex tie-breaking checks match Fact 1
    Suite 4 PASS: AST_BAD: []
    ALL SUITES PASS
    ```
- **SHA-256 hashes (audited snapshot & primary source):**
  - `TARGET.md`: `c5faeeb9ed5158e30ac934f96d230a21202ca95bfd4bce8094c6a544afecaffd`
  - `PROOF.md`: `65988435c5830a9fd99bdf34ed2bc67a29e00c72117f73d74adeb138d7fcd544`
  - `verify.py`: `7fa195b631a692d29e56f00ca67790b9ec9a5ac0a3a369ab51a6c18e6e33180a`
  - `arXiv:1407.3247v1` PDF: `ca5be949b89a3132f6f3b4fd8c172f88b06ddc8c05f3d8f089640a5ef9a4d357` (also inspected cached `tools/.arxiv_cache/eprint/1407.3247/av1.tex` L1–100, L320–920, L1180–1315 verbatim; note `https://www.ifaamas.org/Proceedings/aamas2015/aamas/p107.pdf` timed out during audit and is disclosed for Gate 3).

---

## 1. Primary Source Fidelity (`arXiv:1407.3247v1` / `av1.tex`)

Verified all quotes verbatim against `av1.tex`:
- **Authors & title (L67–90):** Haris Aziz, Serge Gaspers, Joachim Gudmundsson, Simon Mackenzie, Nicholas Mattei, Toby Walsh, *"Computational Aspects of Multi-Winner Approval Voting"*, `arXiv:1407.3247v1` (AAMAS 2015, pp. 107–115, `doi:10.65109/nhty2001`). Matches `TARGET.md`.
- **`SAV` definition (L333–340):** $Sat(W) = \sum_{i \in N} \frac{|W \cap A_i|}{|A_i|}$ maximized over $W \subseteq C$, $|W| = k$. Exact match.
- **Tie-breaking (L369–378 & L472–473):** Linear order over candidates in input favoring the preferred candidate; L472–473 confirms lexicographic extension to $k$-sets (`a \succ b \succ c` prefers `{a, b}` to `{a, c}`). `PROOF.md` handles all three standard tie-breaking interpretations (optimistic/co-winner, pessimistic/unique-winner, and arbitrary fixed linear order $\succ$ extended lexicographically).
- **`WSM` definition (L593–604):** Input $(R, \mathcal{A}, C, k, j, P \subseteq C)$; question whether $j$ additional approval ballots make $P$ the winning set under $R$. Exact match. Subset variant $P \subseteq W$ matches L818.
- **Open question (L756–760, immediately following `thm:wsm-nphard-sav` L664–666):**
  > `The proof requires both the number of agents and the size of the winning set to grow. An open question is the computational complexity when we bound either or both the number of agents and the size of the winning set.`
  Exact verbatim match. Also confirmed `thm:sav-two agents` (L881–884) solves $j = 2$.
- **Scope:** Settles all three bounded regimes (bounded $k$, bounded $j$ — hence bounded $n + j$ — and both bounded), for exact and subset `WSM`, all three tie-breaking rules, and empty ballots allowed or forbidden. Non-claims (`FPT` in $j$, `NSAV`, utility-maximizing `SAV` manipulation) are explicitly stated.

---

## 2. Step-by-Step Mathematical Verification

1. **Fact 1 (Tie-breaking characterization) — AIRTIGHT:**
   - Verified optimistic ($\exists W \supseteq P$ winning $\iff \forall c \in P,\, s(c) \ge s(d_{k-p+1})$), pessimistic ($\forall$ winning $W,\, P \subseteq W \iff \forall c \in P,\, s(c) > s(d_{k-p+1})$), and fixed linear order $\succ$ ($P \subseteq$ unique lex-first maximizer $W^*$ $\iff \forall c \in P,\, (s(c), \mathrm{pos}(c)) > (s(d_{k-p+1}), \mathrm{pos}(d_{k-p+1}))$), for all $1 \le p \le k < m$ (including $p = k$, where $d_{k-p+1} = d_1 \in C \setminus P \neq \emptyset$).
2. **Lemma 1 (Normalization to non-empty ballots inside $P$) — AIRTIGHT:**
   - ($\Leftarrow$) Ballots $B_r \subseteq P$ leave $s(d) = s_0(d)$ on $C \setminus P$, preserving $d^*$, and (1) gives $s(c) \triangleright_c s_0(d^*)$ for all $c \in P$; Fact 1 applies.
   - ($\Rightarrow$) Replacing $B'_r$ by $B'_r \cap P$ (or $\{c_1\}$ if empty, $c_1 \in P$) ensures $B_r$ is non-empty $\subseteq P$, $s(c) \ge s'(c)$ for $c \in P$, and $s(d) = s_0(d) \le s'(d)$ for $d \in C \setminus P$. Every $d \in C \setminus P$ passing relative to all $c \in P$ under $s'$ still passes under $(s, s_0)$ in all three tie-breaking modes, so at most $k - p$ outside candidates fail relative to some $c \in P$ under $s_0$; monotonicity of the descending sort forces $d^* = d_{k-p+1}$ to pass relative to every $c \in P$. Works whether empty ballots are allowed or forbidden. ($j = 0$ checks $0 \triangleright_c \delta_c$ directly.)
3. **Section 2 (Rational bit-length) — SOUND:** $M_{\mathrm{hon}} = \mathrm{lcm}(1, \dots, m) \le m! \le m^m$ has $O(m \log m)$ bits; each reduced $\delta_c = p_c / q_c$ has $q_c \mid M_{\mathrm{hon}}$ and $|p_c| \le n q_c$, so bit-length $O(m \log m + \log(n + 1))$.
4. **Section 3 (Bounded $k$: `FPT` in $k$) — SOUND:**
   - Exact ILP in $d = 2^p - 1 \le 2^k - 1$ non-negative integer variables $x_B$ ($\emptyset \neq B \subseteq P$), $\sum x_B = j$, and $p$ constraints $\sum_{B \ni c} (L_c / |B|) x_B \ge b_c$ with $L_c = \mathrm{lcm}(1, \dots, p) \cdot q_c \in \mathbb{Z}_{>0}$, $b_c = \mathrm{lcm}(1, \dots, p) \cdot p_c + \mathbf{1}[\triangleright_c \text{ is } >]$. Checked denominator clearing, strict $+1$ shift (valid since both sides are integers, including negative and zero $p_c$), bijection with ballot multisets, coefficient bit-length $O(m \log m + \log(n+1) + \log(j+1))$ (since $k < m$), and Lenstra (1983) / Kannan (1987) runtime $d^{O(d)} \cdot \mathrm{poly}(\mathcal{L}) = 2^{O(k 2^k)} \cdot \mathrm{poly}(m, \log(n+1), \log(j+1))$ (plus $\mathrm{poly}(\mathrm{input\_size})$ to read and sum distinct honest ballots when $n$ is large; see nit 2).
5. **Section 4 (Bounded $j$ / bounded $n + j$: `XP` in $j$) — SOUND:**
   - Verified $\binom{p + j - 1}{j} = \prod_{t=1}^j \frac{p + t - 1}{t} \le p^j \le k^j$ for all $p, j \ge 1$.
   - Exact `ok(i, S)` integer test and exact DP recurrence `DP[i, u_1, ..., u_j]` with base case `(0, ..., 0)` and acceptance at `(m_1, ..., m_j)`; both directions of correctness ($\Rightarrow$ and $\Leftarrow$) are airtight, guaranteeing $|B_r| = m_r \ge 1$ and no duplicate candidates inside $B_r$. Runs in strictly polynomial time for every fixed $j$ (see nit 3 for the non-constant-$j$ algebraic constant-factor slip $(k+1)^{j+1}$ vs $k^{j+1}$).
6. **Section 5 (Both $j, k$ bounded) — SOUND:** Direct enumeration over $(2^p - 1)^j \le 2^{jk}$ tuples gives $O(2^{jk} \cdot \mathrm{poly}(m, \log(n+1)) + \mathrm{input\_size})$.

---

## 3. Script Audit (`verify.py`) & Prior-Art Spot-Check

- Read all `694` lines of `verify.py`: pure-integer rational arithmetic (`ast`, `itertools`), exact `is_winning_exact`, exact `solve_dp_fixed_j` (with admissible suffix pruning `val + rem < sizes[r]`), exact `build_ilp_fixed_k`, exact DFS `solve_ilp_exact_small` (with admissible upper-bound pruning), exhaustive `Suite 1` (38 checks), scale/bit-length `Suite 2`, `lex` equivalence `Suite 3` (225 checks), and AST audit `Suite 4` (`AST_BAD: []`). Executed verbatim: exit `0`.
- **Related work checked (`arXiv:2302.11291v2`):** Extracted cached `tools/.arxiv_cache/eprint/2302.11291.src` (`main-multiwinner-manipulation-control-bribery.tex`) and verified `tab-fpt-results`, `thm-maniuplation-sav-nsav-polynomial-time-solvable-constant-number-manipulators` (Appendix L2249), and `thm-manipulation-sav-nsav-fpt-wrt-candidate` (L1521). Confirmed it solves `CBCM`/`SBCM` (a different model where $t$ manipulators replace existing ballots to strictly improve over an existing winning committee), NOT `WSM` (and parameterizes by $m$ and $t$, NOT committee size $k$). Note transparently that its Appendix L2249 DP uses the same general idea of guessing ballot-size tuples and running DP over candidates for `XP(t)`.
- **OpenAlex spot-check (`W2951884201`, 208 citers):** Filtered queries on `cites:W2951884201` returned `15` hits matching `manipulation` and `14` hits matching `satisfaction approval` in title/abstract; no hit visibly settles `WSM` for `SAV` under bounded $k$ or bounded $j$ (`10.1007/s10458-021-09507-9` is ranking-based shortlisting; `10.24963/ijcai.2019/90` is `2302.11291`; `10.1145/3749377` is `2002.00836`).

---

## 4. Minor Non-Blocking Nits (No Mathematical Defects)

1. **`PROOF.md` §1 L25–28 (degenerate boundaries):** Omits explicitly stating `k = 0` for exact `WSM` (with `|P| = 0`: `YES` if `m >= 1` or empty ballots allowed; `NO` if `m = 0, j >= 1` with empty ballots forbidden) and `k > m` (`NO`, standard precondition `k <= m`).
2. **`PROOF.md` Theorem (1) L6:** Omits `+ poly(input_size)` for reading/summing $t$ distinct honest ballots when $t > \mathrm{poly}(m, \log(n+1))$ (already noted in prose at L103; `FPT(k)` holds cleanly either way).
3. **`PROOF.md` Theorem (2) L10 & §4 L130:** Simplifying $(k+1)^{j+1}$ to $k^{j+1}$ drops a factor $(1 + 1/k)^{j+1} \le 2^{j+1}$ (so for $k = 1$ the exact uniform bound is $O(k^{2j+1} 4^j \cdot \mathrm{poly}(m, \log(n+1), j) + \mathrm{poly}(\mathrm{input\_size}))$; for fixed constant $j$ this is still $O_j(k^{2j+1} \mathrm{poly}(m, \log(n+1)))$, so `XP(j)` and polynomial-time claims are unaffected).
4. **`PROOF.md` §4 L115:** $\mathrm{lcm}(\{m_r : r \in S\}) \le \mathrm{lcm}(1, \dots, p) \le m^m$ already has $O(m \log m)$ bits without the extra $+ j \log k$ (valid conservative bound).
5. **`PROOF.md` §Verification Summary L135:** Labels `verify.py` L402 `ex1_2302_11291_j3_k2` as *"2302.11291 Example 1"*; the paper's Example 1 has 9 candidates, whereas `verify.py` uses a 5-candidate `j=3, k=2` simplification (valid test case).

---

## 5. Gate 3 Novelty Notes for `@watch-3`

- Verify the **AAMAS 2015 VoR PDF** (`doi:10.65109/nhty2001`, `ifaamas.org/Proceedings/aamas2015/aamas/p107.pdf`, timed out during audit) still retains the `av1.tex` L756–760 open question verbatim.
- Verify the **Lackner & Skowron (2023)** book (*Multi-Winner Voting with Approval Preferences*, `W4309635574`), **Bredereck–Kaczmarczyk–Niedermeier (2021)** (`10.1007/s10458-021-09507-9`), **Faliszewski–Skowron–Talmon (AAMAS 2017)**, **Yang (AAMAS 2019/2020)** (`10.65109/umqe4939`), **Aziz et al. (`arXiv:1501.02144`)**, **`10.65109/guxi9713` (2026)**, and **`10.24963/ijcai.2025/433` (2025)**, plus remaining OpenAlex `W2951884201` (`208` citers) / S2 citers, to confirm no published paper resolved `WSM` for `SAV` under fixed $k$ or fixed $j$.
