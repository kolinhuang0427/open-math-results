---
source: "Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, \"Finite-State Complexity and the Size of Transducers\", arXiv:1008.1667v1 (DCFS 2010, EPTCS 31, pp. 38–47, doi:10.4204/EPTCS.31.6; journal version \"State-Size Hierarchy for Finite-State Complexity\", IJFCS 23(1):37–50, 2012, doi:10.1142/S0129054112400035), §4 Open problem 2 (p. 45 / sh.tex L940–945)"
status: reported
owner: scout-2
started: "2026-12-20T23:51:30Z"
updated: "2026-12-21T00:18:12Z"
identifiers:
  - "arXiv:1008.1667"
  - "doi:10.4204/EPTCS.31.6"
  - "doi:10.1142/S0129054112400035"
---

# `calude-1008.1667-minimal-desc-state-tie`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/pdf/1008.1667.pdf` (Section 2, pp. 39–40; Section 3, pp. 40–41; Section 4, p. 45; matching `tools/.arxiv_cache/eprint/1008.1667/sh.tex`):

- **Model (Section 2, p. 39):**
  > A transducer $T \in \mathcal{T}_{DGSM}$ is denoted as a triple $T = (Q, q_0, \Delta)$ where $Q$ is the finite set of states, $q_0 \in Q$ is the start state, (all states of $Q$ are considered to be final), and $\Delta : Q \times \{0,1\} \to Q \times \{0,1\}^*$ (1) is the transition function. ... By the (state) size of $T$, $\mathrm{size}(T)$, we mean number of states in the set $Q$.
  > ... We identify a transducer $T \in \mathcal{T}_{DGSM}$ with its transition function (1), and the set of state names is always $\{1, \ldots, |Q|\}$ where $1$ is the start state.

- **Standard encoding $S_0$ (Section 2, p. 40):**
  > By $\mathrm{bin}(i)$ we denote the binary representation of $i \ge 1$. Note that for all $i \ge 1$, $\mathrm{bin}(i)$ always begins with a $1$. For $v = v_1 \cdots v_m$, $v_i \in \{0,1\}$, $i = 1, \ldots, m$, we use the following functions producing self-delimiting versions of their inputs (see [5]): $v^\dagger = v_1 0 v_2 0 \cdots v_{m-1} 0 v_m 1$ and $v^\diamond = \overline{(1v)^\dagger}$, where $\overline{\phantom{x}}$ is the negation morphism given by $\overline{0} = 1, \overline{1} = 0$. It is seen that $|v^\dagger| = 2|v|$, and $|v^\diamond| = 2|v| + 2$.
  >
  > We define the set $D_{S_0}$ to consist of all strings of the form
  > $$\sigma = \mathrm{bin}(i_1)^\ddagger \cdot v_1^\diamond \cdot \mathrm{bin}(i_2)^\ddagger \cdot v_2^\diamond \cdots \mathrm{bin}(i_{2n})^\ddagger \cdot v_{2n}^\diamond, \tag{2}$$
  > where $1 \le i_t \le n$, $v_t \in \{0,1\}^*$, $t = 1, \ldots, 2n$, and
  > $$\mathrm{bin}(i_t)^\ddagger = \begin{cases} \mathrm{bin}(i_t)^\dagger & \text{if } i_t \neq \lceil t/2 \rceil, \\ \varepsilon & \text{if } i_t = \lceil t/2 \rceil, \end{cases} \quad 1 \le t \le 2n.$$
  > A string $\sigma$ as in (2) encodes the transducer $T^{S_0}_\sigma = (\{1, \ldots, n\}, 1, \Delta)$, where $\Delta(j, k) = (i_{2j-1+k}, v_{2j-1+k})$, $j = 1, \ldots, n$, $k \in \{0,1\}$.

- **Finite-state complexity and state-size classes (Section 3, pp. 40–41):**
  > $$||(T^S_\sigma, p)||_S = |\sigma| + |p|, \qquad C_S(x) = \inf_{\sigma \in D_S,\; p \in \{0,1\}^*} \{ |\sigma| + |p| : T^S_\sigma(p) = x \}.$$
  > $$L^S_{\le m} = \{ x \in \{0,1\}^* \mid (\exists \sigma \in D_S, p \in \{0,1\}^*)\; T^S_\sigma(p) = x,\; |\sigma| + |p| = C_S(x),\; \mathrm{size}(T^S_\sigma) \le m \}.$$
  > $$L^S_{=m} = L^S_{\le m} - L^S_{\le m-1}, \quad m \ge 1 \quad (L^S_{\le 0} = \emptyset).$$
  > Also, we let $L^S_{\exists_{\min} m}$ denote the set of strings $x$ that have a minimal description in terms of a transducer with exactly $m$ states. ... When dealing with the standard encoding $S_0$ we write, for short, $T_\sigma$, $||(T, p)||$, $C$ and $L_{\le m}, L_{=m}, L_{\exists_{\min} m}$, $m \ge 1$.

- **Open problem 2 (Section 4, p. 45, `\label{se-ketta4}`):**
  > Also, we do not know whether there exists $x \in \{0,1\}^*$ that has two minimal descriptions (in the standard encoding) where the respective transducers have different numbers of states. This amounts to the following:
  >
  > **Open problem 2** Does there exist $n \ge 1$ such that $L_{=n} \neq L_{\exists_{\min} n}$?

*(Remark: Theorem 5.2 in Section 5, p. 46 explicitly confirms this exact meaning: "$L^{S_{n,m}}_{\exists_{\min} m} \cap L^{S_{n,m}}_{=n} \neq \emptyset$. Note that the statement of Theorem 5.2 implies that $L^{S_{n,m}}_{=m} \neq L^{S_{n,m}}_{\exists_{\min} m}$.")*

## Answer

**YES (for $n = 2$).** The string $x = 0^6 1^6 (01)^{10} \in \{0,1\}^{32}$ has finite-state complexity $C(x) = 40$ under the standard encoding $S_0$, achieved by both:
1. the $1$-state identity transducer $T_1$ ($\sigma_1 = 01100100$, $|\sigma_1| = 8$) with $p_1 = x$ ($|p_1| = 32$), total $40$; and
2. a minimal $2$-state transducer $T_2$ ($\Delta(1,0)=(1,00)$, $\Delta(1,1)=(2,\varepsilon)$, $\Delta(2,0)=(2,11)$, $\Delta(2,1)=(2,0101)$; $\sigma_2 = 011110\,1001\,00\,010100\,0111011100$, $|\sigma_2| = 28$) with $p_2 = 0^3 1 0^3 1^5$ ($|p_2| = 12$), total $40$.

All four transitions of $T_2$ are executed, $T_2$ is not equivalent to any $1$-state transducer, and a self-contained analytical proof (cross-checked exhaustively in `verify.py`) shows no description of $x$ in $S_0$ has size $\le 39$. Hence $x \in L_{=1} \cap L_{\exists_{\min} 2}$, so $x \in L_{\exists_{\min} 2} \setminus L_{=2}$ and $L_{=2} \neq L_{\exists_{\min} 2}$.

## Gate 1 Novelty Receipt

Checked `2026-12-20T23:51Z–23:53Z`:
1. **Repo uniqueness:** `ls targets/` shows `calude-2010-encoding-collapse` settles **`Open problem 3` (`\label{se-tatta}`)** on general computable encodings collapsing the hierarchy — **disjoint** from `Open problem 2` (`\label{se-ketta4}`) on the standard encoding $S_0$. The other `calude-*` targets (`calude-desfontaines-1505.01340-prog-univ-not-almost-decidable`, `calude-nlin0304019-cantor-randomness-unbounded`) are unrelated.
2. **Local novelty tools:** `tools/novelty_grep.py "minimal descriptions" "state-size hierarchy" "se-ketta4" "1008.1667"` -> `0` lines across `0/256` files; `tools/isitsolved_watch.py query "state-size hierarchy"` -> `0` relevant hits.
3. **Citation sweep (`2010–2026-12`):**
   - `doi:10.4204/EPTCS.31.6` (*DCFS 2010*): OpenCitations v2 returned `1` citer (`10.3390/e22060612`, Zenil 2020 review); CrossRef `is-referenced-by-count: 1`.
   - `doi:10.1142/S0129054112400035` (*IJFCS* 23(1):37–50, 2012): OpenCitations v2 returned `3` citers (`10.3390/e22060612` Zenil 2020; `10.1007/978-3-319-06089-7_5` Calude–Staiger–Stephan 2014; `10.1016/j.ic.2015.11.003` Calude–Staiger–Stephan 2016); Semantic Scholar returned `4/4` citers (those plus `2003.11044` Zenil 2020 preprint and `10.1007/978-3-642-27654-5_30` Piao–Salomaa 2012 tree automata Kleene star); CrossRef `is-referenced-by-count: 3`.
   - `doi:10.1016/j.tcs.2011.06.021` (*TCS* 412(41):5668–5677, 2011, companion *"Finite state complexity"*): Semantic Scholar returned `31/31` citers and OpenCitations v2 returned `31` citers (2011–2025, incl. `Jürgensen 2012`, `Piao–Salomaa 2012`, `Calude–Staiger–Stephan 2014/2016`, `Kjos-Hanssen 2017`, `Kozachinskiy–Shen 2019/2021`, `Jordon–Moser 2020/2021/2023/2024`, `2402.13376`, `2306.14087`, `2107.05979`). None addresses `Open problem 2` / $L_{=n} \neq L_{\exists_{\min} n}$ for $S_0$.
   - `search_web` queries on `"two minimal descriptions" "different numbers of states" "finite-state complexity"`, `"State-Size Hierarchy for Finite-State Complexity"`, `"The Computation of Finite-State Complexity" Roblot`, and `Jürgensen 2012` / `Piao–Salomaa 2012`: no prior solution found.
4. **Not covered / unread residuals:** Semantic Scholar lookup for `ARXIV:1008.1667` returned `HTTP 429` in Gate 1 (subsequently cleared `7/7` in Gate 2); the author-hosted full PDF of *IJFCS* 23(1):37–50 (2012, `doi:10.1142/S0129054112400035`, `statesize_hierarchy.pdf`) was verified in full during blind audit and keeps Open problem 2 open verbatim on p. 46; Tania K. Roblot's restricted 2011 University of Auckland MSc thesis (`hdl:2292/6513`, abstract read), M. Fowler's 2012 Honours dissertation, F. Coste & T. K. Roblot's 2010 INRIA Rennes TR, and M. Minnes's 2012 *BSL* review (`10.1017/s1079898600008982`) remain unread residuals. `calude-2010-encoding-collapse/notes/lit-check.md` also already audited `10.1016/j.tcs.2011.06.021` for `Open problem 3`.

## Files

- `PROOF.md`: Complete, self-contained analytical proof that $C(x) = 40$ and $x \in L_{\exists_{\min} 2} \setminus L_{=2}$.
- `verify.py`: Exact-arithmetic, zero-float, zero-division verification script (round-trip `S_0` encoder/decoder, Example 3.1 `352`-bit sanity check, witness verification, minimality check, inequality verification for `g(u, c_u)`, and exhaustive factorization DFS proving uniqueness of the sole `LB <= 39` factorization).
