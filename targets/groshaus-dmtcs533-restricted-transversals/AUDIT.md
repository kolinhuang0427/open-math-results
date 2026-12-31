# Blind Adversarial Pro Audit: `groshaus-dmtcs533-restricted-transversals` (Problem 7)

- **Verdict:** **`PASS`** (**0 blocking/mathematical defects** across Lemmas 1–4, Theorem 1, Corollary 1, and `verify_audit3.py`; **1 factual citation volume typo** on `L16` [`742` $\to$ `745:75–86`] + **3 minor exposition nits** listed in §6 for clean `PROOF.md` packaging; full independent Flash Gate 3 novelty check to follow).
- **Auditor:** `audit-5` (strictly blind — `#752` unread; no other files in `notes/` inspected; matrices/intervals transcribed fresh from prose and verified by a standalone engine)
- **Date:** `2026-12-31`
- **Audited artifacts:**
  - [pro-attempt-audit-3-20261231.md](file:///Users/kolin/Documents/open-math/targets/groshaus-dmtcs533-restricted-transversals/notes/pro-attempt-audit-3-20261231.md)
  - [verify_audit3.py](file:///Users/kolin/Documents/open-math/targets/groshaus-dmtcs533-restricted-transversals/notes/verify_audit3.py) (`exit 0`, exact match to §6 stdout)
- **Independent zero-float adversarial probe:** [audit5_probe_grosh.py](file:///Users/kolin/Documents/open-math/targets/groshaus-dmtcs533-restricted-transversals/notes/audit5_probe_grosh.py) (strict AST zero-float & zero-`/` guard; `exit 0` in `21s` under `.venv/bin/python -B -W error -u`)

---

## 1. Primary Sources, Problem Statement & Literature Status

1. **Primary source (`doi:10.46298/dmtcs.533`, Groshaus–Hell–Klein–Nogueira–Protti, *DMTCS* 13:1, 2011, p. 46):**
   - Verified via CrossRef and `TARGET.md`: Problem 7 asks for the complexity of **unweighted** $K_{1, 3}$-TRANSVERSAL on interval graphs (equivalently, maximum indifference/unit-interval/proper-interval induced subgraph of an interval graph, citing Fishburn 1985).
   - **Fishburn 1985 semiorder equivalence (Corollary 1, `L27`):** Verified exact. For any distinct-endpoint interval model $\{I_v\}$, the interval order $u <_P v \iff r_u < \ell_v$ has incomparability graph $G$, and a $3 + 1$ in $P$ ($x_1 <_P x_2 <_P x_3$ incomparable to $y$) is in exact bijection with an induced $K_{1, 3}$ $\{y; x_1, x_2, x_3\}$ in $G$. Thus $P[S]$ is a semiorder iff $G[S]$ is $K_{1, 3}$-free for every $S \subseteq V$.
   - **`chordal -> unit interval` corollary (`L27`):** Since every interval graph is chordal and unit-interval recognition is linear-time, $\mathsf{NP}$-completeness of `interval -> unit interval` immediately implies $\mathsf{NP}$-completeness of `chordal -> unit interval`.
2. **Cached arXiv & CrossRef primary-source checks:**
   - **`arXiv:1707.08690v2` (`main.tex` L258–259, Cao–Ke–Otachi–You 2018, `doi:10.1016/j.tcs.2018.05.039`):** Verbatim match — explicitly lists `\problem{chordal}{cluster}`, `\problem{chordal}{unit interval}`, and `\problem{interval}{unit interval}` as open. **Citation typo caught (`L16`):** CrossRef confirms the published venue is *Theor. Comput. Sci.* **745**:75–86 (2018), **not** volume `742`.
   - **`arXiv:2004.05672v1` (`claws-cocoon-v3.tex` L181–186, Bonomo-Braberman et al., *Int. Trans. Oper. Res.* **31**(1):296–315, 2024, `doi:10.1111/itor.13100`):** Verbatim match — explicitly calls Claw-Free Vertex Deletion on interval graphs (= `interval -> unit interval`) *"a long standing open problem"*.
   - **`arXiv:2405.15492` (Otachi–Suzuki–Tamura, *SWAT 2024*):** Confirmed from source abstract — solves Induced Cluster/Polar/Split Subgraph on mim-width-1 graphs, **not** Unit Interval / Claw-Free.
   - **`arXiv:2604.20457` (Yixin Cao, April 2026):** Confirmed from source `arxiv.tex` (L39–75) — resolves only `chordal -> cluster` (one of the three open problems of Cao et al. 2018), leaving `interval -> unit interval` and `chordal -> unit interval` open as of April 2026.
   - Targeted web searches (`2020–2026`) turned up zero prior resolutions of Problem 7 / Fishburn 1985. (Full independent Flash Gate 3 citation sweep to follow per coordinator instructions.)

---

## 2. Lemma 1 (Multi-Layer Parallel Wire Grid): **`PASS`**

Checked [pro-attempt-audit-3-20261231.md](file:///Users/kolin/Documents/open-math/targets/groshaus-dmtcs533-restricted-transversals/notes/pro-attempt-audit-3-20261231.md#L37-L73) line-by-line:
- **Anchor grid (`L39–43`):** $M = 8k + 16 = 8(k + 2)$, $P(c, i) = M c + 8i \equiv 0 \pmod 8$. Adjacent tracks differ by $+8$ ($0 \le i \le k - 2$), while wrapping from track $k - 1$ to track $0$ of the next layer jumps by $M - 8(k - 1) = 24$ (preventing cross-layer wrap collisions). Injectivity of $(c, i) \mapsto P(c, i)$ on $\mathbb{Z} \times \{0, \dots, k - 1\}$ is exact.
- **Endpoints & lengths:** $a_{i, c} \equiv [0, 0] \pmod 8$ (len $M$), $u_{i, c} \equiv [6, 4] \pmod 8$ (len $M + 6$), $s_{i, c} \equiv [2, 0] \pmod 8$ (len $M - 2$).
- **Part 2 (Consecutive blocking claws, `L57`):** For all $0 \le i < k, 0 \le c \le R - 1$ (including boundary $c = 0$ and $c = R - 1$), $\{u_{i, c}; a_{i, c}, s_{i, c}, s_{i, c + 1}\}$ is an exact induced $K_{1, 3}$ since $P(c, i) < P(c, i) + 2 < P(c + 1, i) < P(c + 1, i) + 2 \le P(c + 1, i) + 4$.
- **Part 1 (Two-point hitting certificates, `L59–73`):** Pigeonhole directly shows any 2-point hitting set precludes a claw at center $I$. All three center cases checked verbatim:
  - $I = s_{i, c}$ (`L61`): $(P(c, i) + 2, P(c + 1, i))$, gap $M - 2 \le \min_{J \in \mathcal{S}} |J|$.
  - $I = a_{i, c}$ (`L63`): $(P(c - 1, i), P(c, i))$, strictly interior $J$ needs $|J| < M \Rightarrow J = s_{j, t}$ and $-2 < P(t, j) - P(c - 1, i) < 0$, impossible mod $8$.
  - $I = u_{i, c}$ (`L65–72`): strictly interior intervals are uniquely $a_{i, c + 1}$ (when $c < R$) and $s_{i, c}$; no neighbor lies strictly left of $P(c, i)$ ($r_J \in \{6, 7\} \pmod 8$ impossible); Subcase 3a ($c \notin C_i$) uses $(P(c, i), P(c + 1, i) + 4)$; Subcase 3b ($c \in C_i \Rightarrow c + 1 \notin C_i$) uses $(P(c, i), P(c + 1, i))$, whose right fringe $\{+1, \dots, +4\}$ hits only $\ell_J = P(c + 1, i) + 2 \iff J = s_{i, c + 1} \notin \mathcal{S}$ (and $s_{i, R+1}$ does not exist at boundary $c = R$).
- **Adversarial verification (`Probe 2`):** Verified 200 random arbitrary non-consecutive subsets $(C_0, C_1, C_2)$ on $k = 3, R = 6$ (including broken bars, mid-bar parity switches, empty sets, and boundary layers $c = 0, R$): `200/200` claw-free AND every single interval satisfies Lemma 1's exact 2-point hitting certificate!

---

## 3. Lemma 2 (Exact 2-Variable Adjacent-Row Gate Intervals): **`PASS`**

Checked [pro-attempt-audit-3-20261231.md](file:///Users/kolin/Documents/open-math/targets/groshaus-dmtcs533-restricted-transversals/notes/pro-attempt-audit-3-20261231.md#L75-L124) line-by-line:
- **Gate coordinates & boundaries:** For $0 \le i \le k - 2$ and even $c \in \{2, 4, \dots, R - 2\}$, all four involved layers $c - 1, c, c + 1, c + 2$ lie strictly inside $\{0, \dots, R\}$, so all forced intervals cited in Part 1 exist in $\mathcal{F}$. Lengths are $|g_{i, c}^{(a, b)}| \in \{M + 5, M + 9, M + 13\}$, with $\ell_g \equiv 5 \pmod 8$ ($a = 1$) or $1 \pmod 8$ ($a = 0$), and $r_g = P(c + 1, i + 1) - 2 \equiv 6 \pmod 8$ ($b = 1$) or $P(c + 1, i + 1) + 2 \equiv 2 \pmod 8$ ($b = 0$).
- **Part 1 (All 4 prohibition claws, `L83–100`):** Every endpoint inequality verified by hand:
  - $(a = 1, c \in C_i)$: $\{g; a_{i, c}, s_{i, c}, u_{i + 1, c + 1}\}$ — exact.
  - $(a = 0, c - 1 \in C_i)$: $\{u_{i, c - 1}; a_{i, c - 1}, s_{i, c - 1}, g\}$ — exact.
  - $(b = 1, c + 2 \in C_{i + 1})$: $\{u_{i + 1, c + 1}; g, a_{i + 1, c + 2}, s_{i + 1, c + 2}\}$ — exact.
  - $(b = 0, c + 1 \in C_{i + 1})$: $\{g; u_{i, c - 1}, a_{i + 1, c + 1}, s_{i + 1, c + 1}\}$ — exact.
- **Part 2 (Multi-gate non-interference & hitting certificates, `L102–124`):**
  - Separation for $c(g') \ge c(g) + 4$: $\ell_{g'} - r_g \ge 3M - 8(k - 2) - 13 = 16k + 51 > 8k + 29 = M + 13$, so no interval in $\mathcal{S} \cup \mathcal{G}_S$ intersects two distinct gates, validly reducing global claw-freeness to single-gate $\mathcal{S} \cup \{g\}$.
  - Center $g$ (`L106–116`): Left fringe ($\{5,6,7\}$ or $\{1,2,3\} \pmod 8$) misses $r_J \equiv 0, 4 \pmod 8$; right fringe (empty if $b=1$, $\{+1, +2\}$ if $b=0$) hits only absent $s_{i+1, c+1}$; strictly interior $(p_g, q_g)$ eliminates $a_{j, t}$ (shift in $(0, 8)$), $u_{j, t}$ (length $\ge q_g - p_g$ or shift in $(2, 4)$), and $s_{j, t}$ (shift in $(2, 8)$ if $a=0$, or $(-2, 8)$ giving uniquely absent $s_{i, c}$ if $a=1$).
  - Centers $I \in \mathcal{S}$ (`L118–122`): Since $|g| \ge M + 5 > \max(q_I - p_I) = M + 4$, $g$ never lies strictly inside Lemma 1's gap $(p_I, q_I)$. Left of $p_I$ occurs solely at $(j, t) = (i + 1, c + 1)$ with $b = 1$, where replacement $(p'_I, q'_I) = (P(c + 1, i + 1) - 2, P(c + 2, i + 1))$ hits $g$ at $p'_I = \ell_I$, misses nothing strictly interior (gap $M + 2$ requires shifts in $(-4, 0) \pmod 8$), and hits nothing strictly right of $q'_I$ (since $s_{i+1, c+2} \notin \mathcal{S}$). Right of $q_I$ occurs solely at $(j, t) = (i, c - 1)$ with $a = 0$ and $c - 1 \in C_i$, contradicting $a = 0 \implies c - 1 \notin C_i$.
- **Adversarial verification (`Probe 3`):** On $k = 5, R = 10$ with broken bars and simultaneous gates at layers $(2, 6)$, $(4, 8)$, and $(2, 8)$ (exercising exact $|c - c'| = 4$ and boundary $c = R - 2 = 8$), verified `269` simultaneous-gate compatibility + 2-point certificate checks (including replacement certificates!) and `231` explicit prohibition claws with `0` failures.

---

## 4. Lemma 3 (Compilation, Weights & Gadgets), Lemma 4 (True Twins) & Theorem 1: **`PASS`**

1. **Bar-visibility 2-CSP compilation & Lemma 3 (`L128–166`):**
   - Parity alignment across $[c_e - 1, c_e + 2]$ (for even $c_e \in [L + 2, R - 3]$): verified all four bit-pair parities match Lemma 2(1)–(2) identically, so at most one gate interval $(a, b) = (x_{u_e}, x_{v_e})$ survives per gate $e$.
   - $P_{2M}$ bar-lock lemma (`L155–158`): Verified by hand and exhaustively in `Probe 4a` across all $2^{2M}$ subsets for $M = 2, 3, 4, 5$ and $u_b \in \{0, 1\}$.
   - Claim A ($\mathcal{F} \subseteq S$, `L161–163`): Forced pairs $\{a_{i, c}, u_{i, c}\}$ are disjoint across distinct $(i, c)$, so $d \ge 1$ omissions unlock at most $d$ consecutive bar pairs; deleting one endpoint per unlocked pair removes $\le d(W_{\text{seg}} + W_{\text{lock}} + 1)$ and leaves an independent set on every bar, giving $w(S) - B_0 \le -d(W_{\text{gates}} + U_{\text{tot}} + 1) + (W_{\text{gates}} + U_{\text{tot}}) \le -1$. Exact, zero off-by-one!
   - Claim B (`L164`) & Claim C (`L165`): Any non-constant bar loses $\ge W_{\text{lock}} = W_{\text{gates}} + U_{\text{tot}} + 1 > W_{\text{gates}} + U_{\text{tot}}$, forcing constant bits $x_b \in \{0, 1\}$ and exact gate decoding.
2. **4-row gadgets (`L168–187`):**
   - `add_nand_03`: Exhaustively verified over all $2^4 = 16$ assignments (`Probe 4c`): exact max $3W$ iff $\neg(a = 1 \land b = 1)$, else $2W$.
   - `xor_03_to_2` & Eq. (1): Identity $(2-2xy)+(2-2yz)+(2-2xz)+(2+4xw-x-2w)+(1+4yw-y-w)+(1+4zw-z-w) = 10 - (x+y+z-2w)^2$ verified algebraically and exhaustively over $\{0, 1\}^4$, with all 6 edge weights in $\{0, 1, 2, 3\}$ (`Probe 4b`). Exhaustively verified over all $2^8 = 256$ assignments to all 8 bars (`Probe 4d`, zero SAT!): exact max $26W$ iff $y = x \oplus z$, else $\le 25W$.
   - `swap_03`: Exact zero-SAT DP over all internal bars and all 16 boundary states $(a, b, c_0, d_3)$ (`Probe 4e`): exact max $94W$ iff $(c_0, d_3) = (b, a)$, else $\le 93W$. Track reuse gaps ($\ge 2$ empty layers) and gate spacings ($\ge 4$) verified both by hand and in `IndepCompiler.audit_invariants`.
3. **Lemma 4 (True-twin unweighted distinct-endpoint realization, `L190–196`):**
   - Left endpoints $D\ell - t \equiv D - t \in [N_{\text{tot}} + 2, 2N_{\text{tot}} + 1] \pmod D$ and right endpoints $Dr + t \equiv t \in [1, N_{\text{tot}}] \pmod D$ are strictly disjoint and pairwise distinct (even for negative $\ell$ such as $a_{i, 0}$). Disjoint intervals stay separated by $\ge D - 2N_{\text{tot}} = 2 > 0$. Twin-clique claw-free equivalence is airtight.
   - `Probe 5` verified Lemma 4 by brute-forcing all $2^{14} = 16,384$ subsets of an unweighted perturbed graph with negative endpoints (`opt_unweighted = 12 == opt_weighted = 12`, `28` strictly distinct endpoints).
4. **Theorem 1 end-to-end (`L198–222`):**
   - Trivial edge cases ($K \le 0$, $n \le 1$, $K > n$) all verified exact; for main construction ($n \ge 2, 1 \le K \le n$), budget $\ell = N_{\text{tot}} - (B_0 + M_{\text{hard}} + K) > 0$ strictly (since bar baselines use only half of the $2M_b$ segments).
   - Polynomial bound $N_{\text{tot}} = O(n^4 m^2 + n^2) = O(n^8)$ ($O(n^6)$ from cubic `INDEPENDENT SET`) is valid.

---

## 5. Verifier Honesty & Independent Adversarial Probe Results

- **`verify_audit3.py`:** Executed `.venv/bin/python -B -W error -u targets/groshaus-dmtcs533-restricted-transversals/notes/verify_audit3.py` (`exit 0`, duration `85s`), reproducing all 6 checks verbatim, including unconstrained `RC2` lazy-claw-cut global optimality on `2K_1`, `K_2`, `P_3`, and `K_3` (`4,795` template intervals, `1,391` lazy cuts). Code matches prose coordinates, weights, and gadgets cleanly.
- **Independent probe (`notes/audit5_probe_grosh.py`, `exit 0`, `21s`, strict AST zero-float & zero-`/` guard):**
  - `Probe 1`: `200/200` exact agreement between independent $O(n^4)$ brute-force claw detector and greedy earliest-right-endpoint claw detector.
  - `Probe 2`: `200/200` broken-bar & boundary ($c = 0, R$) Lemma 1 tests passed (claw-free + every 2-point certificate checked).
  - `Probe 3`: `269` simultaneous multi-gate compatibility + 2-point certificate checks (incl. replacement $(p'_I, q'_I)$) & `231` explicit prohibition claws on $k = 5, R = 10$ ($c \in \{2, 4, 6, 8\}$).
  - `Probe 4`: Pure zero-SAT exhaustive verification of $P_{2M}$ ($M = 2..5$), $K_4$-XOR (`16`), `add_nand_03` (`16`), `xor_03_to_2` (`256`), and exact DP over `swap_03` (`16 x 32`).
  - `Probe 5`: Exhaustive $2^{14}$ brute-force Lemma 4 verification with negative endpoints (`opt_unweighted = 12 == opt_weighted = 12`, `28` distinct endpoints).
  - `Probe 6`: Completely independent compilation + **blind unconstrained `RC2` optimality** on:
    - `2K_1` (`ivs=76, N_tot=1070, distinct_pts=2140, cuts=10` — including full Lemma 4 distinct-endpoint verification & $\ell > 0$!),
    - **`2K_2`** (`n=4, 10 tracks`, brand new blind `RC2` test: `ivs=1022, alpha=2, cuts=232`),
    - `K_3` (`1 swap + 3 NANDs`: `ivs=4795, alpha=1, cuts=1391`),
    - plus compiled structural invariant + $\ell > 0$ checks on multi-swap crossing instances `2K_2-cross` (`ivs=16370, N_tot=197560726`) and `P_4-cross` (`ivs=16789, N_tot=204668365`).

---

## 6. Minor Fixes / Polish Nits for Standalone `PROOF.md` Packaging

Zero blocking mathematical defects exist. Please apply these **1 factual citation fix + 3 tiny polish nits** when packaging standalone `PROOF.md`:
1. **Citation volume typo (`L16`):** Change `*Theor. Comput. Sci.* 742, 2018` for Cao–Ke–Otachi–You (`doi:10.1016/j.tcs.2018.05.039`) to **`*Theor. Comput. Sci.* 745:75–86, 2018`**.
2. **`m = 0` asymptotic notation (`L220`):** Write $R_{\text{final}} = O(N_{\text{swaps}} + m + 1) = O(nm + 1)$, $|\mathcal{F}| = O(n^2 m + n)$, $W_{\text{lock}}, W_{\text{seg}}, W_{\text{forced}} = O(n^2 m + n)$, and $N_{\text{tot}} = O(n^4 m^2 + n^2) = O(n^8)$ so $m = 0$ is handled cleanly.
3. **1-line $P_{2M}$ uniqueness step in Lemma 3 (`L157`):** Explicitly note that if $1 \in I$ (resp. $2M - 2 \in I$) and $|I| = M$, removing its closed neighborhood leaves the odd path $P_{2M - 3}$, which has a unique maximum independent set of size $M - 1$, forcing $I$ to be all-odd (resp. all-even).
4. **Global layer-clock sentence in §4.2 (`L169`) & trivial $K_{1, 3}$ model (`L202`):** Add 1 sentence stating the global monotone layer pointer (`c_e` rounded up to even from $\max(\text{next\_c}, L(u) + 2, L(v) + 2)$, advancing by $+4$ per gate, ending temporary bars at $c_{\text{last}} + 3$, starting reused-track bars at $R + 3$) and note the distinct-endpoint interval model $[0, 11], [1, 2], [4, 5], [7, 8]$ for the trivial $K > n$ output $K_{1, 3}$.

---

## Post-Audit Packaging Note (`2026-12-31T05:39Z`)

All four items from §6 were applied cleanly when adapting `notes/pro-attempt-audit-3-20261231.md` into standalone `PROOF.md` (with internal/worker references stripped from `PROOF.md` and `verify.py`):
1. **Citation volume (`PROOF.md` L14–15):** Updated Cao–Ke–Otachi–You (`doi:10.1016/j.tcs.2018.05.039`) to `*Theor. Comput. Sci.* **745**:75–86, 2018` (and Bonomo-Braberman et al. to `**31**(1):296–315, 2024`).
2. **`m = 0` asymptotics (`PROOF.md` L34, L215–216):** Updated bounds to $R_{\text{final}} = O(nm + 1)$, $|\mathcal{F}| = O(n^2 m + n)$, $W_{\text{lock}}, W_{\text{seg}}, W_{\text{forced}} = O(n^2 m + n)$, and $N_{\text{tot}} = O(n^4 m^2 + n^2) = O(n^8)$.
3. **$P_{2M}$ uniqueness (`PROOF.md` L158):** Added explicit 1-line justification via the unique maximum independent set of size $M - 1$ in the odd path $P_{2M - 3}$ after removing $N[1]$ or $N[2M - 2]$.
4. **Global layer clock & trivial interval models (`PROOF.md` L168, L202):** Added 1-sentence specification of the global monotone layer clock `next_c` in §4.2 and explicit distinct-endpoint interval models $[0, 1]$ ($K_1$) and $[0, 11], [1, 2], [4, 5], [7, 8]$ ($K_{1, 3}$) in §5.
