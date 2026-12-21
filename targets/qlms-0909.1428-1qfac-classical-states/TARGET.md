---
source: "Daowen Qiu, Lvzhou Li, Paulo Mateus, & Amílcar Sernadas, \"Exponentially more concise quantum recognition of non-RMM regular languages\", arXiv:0909.1428v5 (J. Comput. Syst. Sci. 81(2):359–375, 2015, doi:10.1016/j.jcss.2014.06.008), §6 Open Problem 1 (main.tex L1518); tightened in Ligang Xiao & Daowen Qiu, arXiv:2112.03746v2 (JCSS 154:103659, 2025, doi:10.1016/j.jcss.2025.103659), §6 Open Problem 1 (IC-1QFAC.tex L618)"
status: reported
owner: scout-2
started: "2026-12-21T02:26:00Z"
updated: "2026-12-21T03:10:18Z"
identifiers:
  - "arXiv:0909.1428"
  - "doi:10.1016/j.jcss.2014.06.008"
  - "arXiv:2112.03746"
  - "doi:10.1016/j.jcss.2025.103659"
---

# `qlms-0909.1428-1qfac-classical-states`

## Primary Statements (Verbatim)

1. From `tools/.arxiv_cache/eprint/0909.1428/main.tex` (Section 6, line 1518; *JCSS* 81(2):359–375, 2015, **17.3 yrs old**):

> State complexity of 1QFAC: For any given regular language $L$, if the minimal number of states of the DFA accepting $L$ is $n$, then for any $n_1 < n$, whether or not there exists a 1QFAC accepting $L$ with $n_1$ classical states and some quantum basis states?

2. Follow-up from `tools/.arxiv_cache/eprint/2112.03746/IC-1QFAC.tex` (Section 6, line 618; *JCSS* 154:103659, Dec. 2025):

> We have given a lower bound of the classical state number of 1QFAC for recognizing any given regular language, but this bound is still not tight if the given language is infinite language, so a natural problem is what is the tight lower bound if the given language is infinite?

*(Acceptance convention from `0909.1428/main.tex` L284: bounded error / isolated cutpoint — there exist $\lambda > 0, \varepsilon > 0$ such that $x \in L \implies p_{\mathcal{A}}(x, a) \ge \lambda + \varepsilon$ and $x \notin L \implies p_{\mathcal{A}}(x, a) \le \lambda - \varepsilon$. Note: `0909.1428` Def. 1 L486–516 lets both $U_{s\sigma}$ and $\mathcal{M}_s$ depend on the classical state $s \in S$.)*

## Answer (Complete Exact Settlement of Both Questions)

1. **Direct answer to `0909.1428` Open Problem 1 (universal reading): NO** *(already proved for finite $L$ with $|\Sigma|=1$ or $|L|=1$ by Xiao & Qiu, `arXiv:2112.03746v2` Corollary after Thm. `\ref{finite_RL}`, `IC-1QFAC.tex` L392–394; recovered in our Theorem 1 as an immediate corollary of Theorem 2)*. For every $n \ge 2$ and every $1 \le n_1 < n$, the regular language $L_n = \{a^{n-2}\}$ over $\{a\}$ has minimal complete DFA size $n$, yet no bounded-error `1QFAC` with $n_1$ classical states (and any finite number of quantum basis states) accepts $L_n$.
2. **New complete exact `IFF` characterization & tight classical state complexity $c_{\min}(L)$ (instance-by-instance reading of `0909.1428` OP1 + `2112.03746` OP1):** For every regular language $L \subseteq \Sigma^*$ with minimal complete DFA $\mathcal{M}_L = (Q, \Sigma, q_0, \delta_L, F)$ ($n = |Q|$) and every $k \ge 1$, the following are equivalent:
   - (a) $L$ is accepted with bounded error (isolated cutpoint $\lambda \in (0, 1)$, margin $\varepsilon > 0$) by a `1QFAC` with $k$ classical states (and some finite quantum basis);
   - (b) $L$ is accepted **exactly** (error $0$) by a `1QFAC` with $k$ classical states (and at most $n(n+1)^{r-1}$ quantum basis states, where $r \le k$ is the number of reachable SCCs of $\mathcal{D}$);
   - (c) there exists a complete deterministic semi-automaton $\mathcal{D} = (S, \Sigma, s_0, \delta)$ with $|S| = k$ that is **loop-injective for $L$**: for every reachable $s \in S$ and every loop word $u \in \Sigma^*$ ($\delta^*(s, u) = s$), $\delta_L^*(\cdot, u)$ is injective on $Q_s := \{\delta_L^*(q_0, x) : \delta^*(s_0, x) = s\}$;
   - (d) there exists $\mathcal{D} = (S, \Sigma, s_0, \delta)$ with $|S| = k$ such that for every reachable intra-SCC edge $s \xrightarrow{\sigma} s'$ of $\mathcal{D}$, $\delta_L(\cdot, \sigma)$ is injective on $Q_s$.
   Thus $c_{\min}(L) = \min\{|S| : \mathcal{D} \text{ satisfies (d)}\}$ is exact for **all** regular languages (finite and infinite), coincides with exact `0`-error recognition, is decidable in $\mathsf{NP}$ (given any complete DFA for $L$ and $k \ge 1$), strictly recovers `2112.03746` Thms. `\ref{finite_RL}`/`\ref{infinite_RL}` ($\max_x C_L(x) \le c_{\min}(L)$, exact equality $\max_{x \in L}|x| + 2$ for nonempty finite $L$ with $|\Sigma| \ge 1$), yields exact $c_{\min}(L(h, p)) = h + 3$ for Xiao–Qiu's infinite family $L(h, p) := L(\mathcal{D}_2) = (1^* 0 0^* 1 0^h)^* 1^* \cap \{|w| \equiv 0 \pmod p\}$ for all integers $h \ge 1, p \ge 1$ (in particular all primes $p \ge 2$, where Xiao–Qiu's bound gives $C_{L(h,p)}(x) \equiv 1$; noting `2112.03746` L457 omits the trailing $1^*$ from its own `DFA1.png`/$\mathcal{D}_2$), and strictly beats congruence-quotient bounds (explicit 4-state minimal DFA with $c_{\min}(L) = 3 < 4 = k_{\mathrm{quot}}(L)$).

*(Scope note: `2112.03746` OP2 — unbounded-error / non-isolated cutpoint `1QFAC` — is separate and not claimed here. Also, determining whether deciding $c_{\min}(L) \le k$ is in $\mathsf{P}$ or $\mathsf{NP}$-complete is noted as an open follow-up.)*

## Gate 1 Novelty Receipt

Checked `2026-12-21T02:26Z–02:30Z`:
1. **arXiv `Comments:` metadata (`tools/arxiv_fetch.py query`):** `0909.1428v5` clean (title/proof-method revisions only, published *JCSS* 81(2):359–375, 2015); `2112.03746v2` clean (`19 pages, comments are welcome`, published *JCSS* 154:103659, Dec. 2025).
2. **Repo uniqueness:** `targets/` has only `qlms-0909.1428-1qfac-eps-equivalence/` (a completely separate problem: `0909.1428` §6 Open Problem 3, $\varepsilon$-equivalence decidability, `main.tex` L1527). Zero overlap with Open Problem 1 (`main.tex` L1518). `tools/isitsolved_watch.py query "1QFAC"` -> `0` hits.
3. **Citation sweep (`2015–2026-12`):**
   - OpenCitations v2 (`10.1016/j.jcss.2014.06.008`): `23/23` citing works identified, incl. `10.1016/j.jcss.2025.103659` (`arXiv:2112.03746v2`, Xiao & Qiu 2025, full eprint inspected — explicitly leaves the tight classical state bound for infinite regular languages open at L618!), `1404.1689` / `10.1142/s0129054115500215`, `1407.7342` / `10.1007/978-3-319-13350-8_18`, `10.1016/j.tcs.2015.09.031`, `10.1016/j.tcs.2016.12.025`, `10.1016/j.jcss.2015.01.001`, `10.1016/j.ic.2015.07.001`, `10.1016/j.ipl.2016.12.002`, `10.1051/ita/2018020`, `10.1017/s0960129515000158`, `10.1017/s0960129523000373`, `10.1093/comjnl/bxae089`.
   - OpenCitations v2 (`10.1016/j.jcss.2025.103659`): `1` citing work (`10.1016/b978-0-44-327704-7.00010-4`, Daowen Qiu 2026 Elsevier book chapter *"Quantum Computing Models"*).
   - Live arXiv query `'all:"quantum finite automata together with classical states"'` -> only `2` entries (`0909.1428v5`, `2112.03746v2`).
   - `search_web` queries (`"1QFAC" "classical states" "minimal" "DFA"`, `"10.1016/j.jcss.2025.103659" "tight" OR "infinite" OR "characterization"`, `"1QFAC" "exact" "bounded-error" "injective" OR "permutation" OR "group"`): no prior exact characterization or `0`-error collapse found.
4. **Not covered / unread residuals:** Paywalled full texts of *JCSS* 2015 VoR (`10.1016/j.jcss.2014.06.008`), *JCSS* Dec. 2025 VoR (`10.1016/j.jcss.2025.103659`, mitigated by `2112.03746v2` preprint), Daowen Qiu's 2026 Elsevier book chapter (`10.1016/b978-0-44-327704-7.00010-4`), and non-arXiv citers of `2014–2024` (inspected by title/abstract via `search_web`); `CR 2025` returned `HTTP 429`.

## Files

- `PROOF.md`: Complete proofs of Theorems 1–2, Corollaries 3–4 (`C_L(x)` recovery + exact $c_{\min}(L(h, p)) = h + 3$), and Proposition 5 ($k_{\mathrm{gen}} = 3 < 4 = k_{\mathrm{quot}}$).
- `verify.py`: Exact-arithmetic, zero-float, zero-division verification of Theorem 1 ($L_n = \{a^{n-2}\}$ for $n = 2..6$), Corollary 4 ($L(h, p)$ minimality, $C_{L(h,p)} \equiv 1$, exhaustive $k \le h + 2$ impossibility, explicit Theorem 2 `(d) => (b)` `0`-error simulation `k=4, d=56` on $L(1,2)$ len $\le 9$, and analytical Case 1–6 witnesses for $h = 1..4, p = 1..5$), and Proposition 5 (14/14 proper partitions rejected, $k_{\min} = 3 < k_{\mathrm{quot}} = 4$, explicit `(k=3, d=2)` `1QFAC` on all 1,023 binary words of length $\le 9$).
