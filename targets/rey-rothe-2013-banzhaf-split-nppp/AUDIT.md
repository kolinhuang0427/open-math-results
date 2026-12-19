# Independent Blind Audit Report — `targets/rey-rothe-2013-banzhaf-split-nppp`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T07:33Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 179 lines), primary source `tools/.arxiv_cache/eprint/1303.1691/main.tex` (L465–570, L565–660, L1142–1305, L1413–1495), downloaded published journal PDF *JAIR* **50**:573–601 (July 2014, DOI `10.1613/jair.4293`, `https://www.jair.org/index.php/jair/article/download/10892/25977` — §3 p. 579, Thm 4.7, Remark 4.8 p. 587, §6 pp. 597–598), and independent checker report `notes/check-c-chk-1.md` (plus re-execution of `notes/check_c_chk_1.py`).
- **Verdict:** **PASS** *(0 blocking defects on Theorem 1 across all 4 problems; 3 minor non-blocking citation/typo notes `M1`–`M3` in §4 — recommend fixing `M1` [`JAIR` DOI/pages & `1303.1691v1` Thm 3.12] and `M2` [`PROOF.md` L124 summand grouping] before Gate 5 push)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED** *(including JAIR 2014 erratum reconciliation!)*

Checked directly against **both** `arXiv:1303.1691v1` (Mar 7, 2013) and the published journal version **Anja Rey and Jörg Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, *JAIR* 50:573–601 (July 2014), DOI `10.1613/jair.4293`**:

- **Important reconciliation between preprint and *JAIR* 2014:** In `arXiv:1303.1691v1` (Theorems `thm:mbsb-pp-complete` L1153–1189 and `thm:mbssh-pp-complete` L1431–1438), Rey–Rothe erroneously claimed `PI-m-BeneficialSplit` is $\mathsf{PP}$-complete for fixed $m$ by asserting *"only polynomially many ($\mathscr{O}(w_i^m)$) ways"* of distributing binary-encoded $w_i$! Inspecting the published *JAIR* 2014 PDF confirms they **fixed this**: in *JAIR* 2014 (abstract; §3 p. 579; Thm 4.7; Remark 4.8 p. 587; §6 pp. 597–598), $\mathsf{PP}$-completeness is proved **only when the new players' weights are given in the input**, whereas for `PI-BeneficialSplit` (given $(\mathcal{G}, i, m)$ with unknown split weights, binary WVG weights, nonnegative splits $w_{i_j} \ge 0$, and $m \ge 2$ in **unary** for the upper bound), they prove $\mathsf{PP}$-hardness and $\mathsf{NP}^{\mathsf{PP}}$ membership and explicitly leave $\mathsf{NP}^{\mathsf{PP}}$-completeness open:
  > *"For a given number of false identities, but unknown weights, we raised the lower bound ... from NP-hardness to PP-hardness and showed that it is contained in $\mathrm{NP}^{\mathrm{PP}}$ whenever the number of false identities is given in unary. For this problem, it remains open whether it can be shown to be complete for $\mathrm{NP}^{\mathrm{PP}}$..."* (*JAIR* 50:597–598; matching `1303.1691v1` §4 L1473–1478).
  *(Thus Theorem 1 also confirms — as an immediate corollary, unless $\mathsf{NP}^{\mathsf{PP}} = \mathsf{PP}$ — that `1303.1691v1`'s fixed-$m = 3$ $\mathsf{PP}$ upper bound is false under binary weights.)*
- **Exact match (`CHARTER.md` L15):** Theorem 1 proves **all four** problems — `BI-3-BeneficialSplit`, `BI-BeneficialSplit` (unary $m$), `SSI-3-BeneficialSplit`, and `SSI-BeneficialSplit` (unary $m$) — are $\mathsf{NP}^{\mathsf{PP}}$-complete under polynomial-time many-one reductions, via a single strictly-positive-weight WVG reduction outputting $(\mathcal{G}, i, 3)$, valid whether split weights are required to be $\ge 0$ or $\ge 1$.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

The entire proof is pure human-verifiable algebra/combinatorics (zero computer-assisted lemmas). Every single equation, inequality, and boundary case was verified by hand:

1. **Membership in $\mathsf{NP}^{\mathsf{PP}}$ (§2, L20–28):** **Airtight.**
   - With $m$ in unary (and $m = 3$ constant for `PI-3-BeneficialSplit`), guessing $u \in \mathbb{Z}_{\ge 0}^m$ summing to $w_i$ uses $O(m \log(w_i + 1))$ bits.
   - Clearing denominators ($2^{n+m-2}$ for `BI`, $(n + m - 1)!$ for `SSI`) gives exact $\mathsf{\#P}$-vs-$\mathsf{\#P}$ comparisons ($\sum_{h=1}^m \mathrm{rawBI}(\mathcal{G}_{i \div m}(u), i_h) > 2^{m-1} \mathrm{rawBI}(\mathcal{G}, i)$ and $\sum_{h=1}^m \mathrm{rawSSI}(\mathcal{G}_{i \div m}(u), i_h) > \bigl(\prod_{r=1}^{m-1} (n + r)\bigr) \mathrm{rawSSI}(\mathcal{G}, i)$), both decidable in $\mathsf{PP}$ (Faliszewski–Hemaspaandra 2009 / Rey–Rothe 2014).

2. **Exact $3$-split identities (§3, Eq. (1), Lemma 1, Corollary 1, L32–62):** **Airtight.**
   - Eq. (1): for $r = q - w(C) \in \mathbb{Z}$, $i$ is pivotal iff $1 \le r \le w_i$ and $i_h$ is pivotal for $C \cup \{i_t : t \in T\}$ iff $u(T) < r \le u(T) + u_h$ (impossible outside $[1, w_i]$). Multiplying by $2^{n+1}$ gives $\Delta_{\mathrm{BI}}(u) = \sum_{r=1}^{w_i} \rho(r)(\mathrm{edges}(u, r) - 4)$.
   - Lemma 1(1): for $j \in \{0, \dots, W_0 - 1\}$ and all $u \in \mathbb{Z}_{\ge 0}^3$ (incl. $u_h = 0$), summing the four indicator decompositions over $h \in \{1, 2, 3\}$ yields $\mathrm{edges}(u, j + 1) = 3 + g_j(u)$, hence $\mathrm{edges}(u, j + 1) - 4 = g_j(u) - 1$, and $e_{0,2}(u, j + 1) = 3 - g_j(u)$.
   - Lemma 1(2) & Corollary 1: for $n = 2c + 1$ ($c \ge 1$) and $|C| = c$, weights are $c! c!$ in $\mathcal{G}$ and $w_{|T|} = (c + |T|)!(c + 2 - |T|)!$ in $\mathcal{G}_{i \div 3}(u)$ ($2c + 3$ players). Dividing by $c! c! (c + 1) > 0$ gives $(c + 1)(3 + g_j) + (3 - g_j) - 2(2c + 3) = c(g_j - 1) = c(\mathrm{edges}(u, j + 1) - 4)$. Summing over $C$ with $1 \le q - w(C) \le w_i$ gives Corollary 1 verbatim (exact sign agreement between `SSI` and `BI` for every $3$-split $u$).

3. **Target profile & Lemma 2 (§4, L65–126):** **Airtight.**
   - `E-MAJ-3SAT` ($k, \ell \ge 1$) is $\mathsf{NP}^{\mathsf{PP}}$-complete (Wagner 1986; Littman–Goldsmith–Mundhenk 1998).
   - Parameters $D = 2^k \ge 2$, $S = 2D + 2 \ge 6$, $W_0 = 12S \ge 72$, $\theta = 2^{\ell-1} \ge 1$, $p = k + \ell + 10$, $H = 2^p$: verified $H > 2D \cdot 2^\ell + \theta$ and $0 < 3D + 4 = 2S - D < 2S + D = 5D + 4 < 6D + 7 = 4S - 2D - 1 < 4S - D - 1 < 4S - 1 = 8D + 7 < W_0$.
   - Case $u_1 = 0$: $g_j((0, u_2, u_3)) = 1$ identically (incl. $u_2 = 0, u_3 = W_0$), so $\Delta_{\mathrm{BI}}(u) = 0$.
   - Case $u_1 \ge 1$ ($1 \le u_1 \le u_2 \le u_3$): verified $u_3 \ge 4S$, $W_0 - u_1 \ge 8S > 4S$, $W_0 - u_2 > 6S > 4S$, $W_0 - u_3 = s = u_1 + u_2$, Eq. (2) on $[0, 4S - 1]$, $g_0(u) = 0$, and $g_j(u) - 1 \le 1$.
   - Verified every branch and boundary value of piecewise $\Phi(x)$ (L96) and all subcases of all $4$ ranges of $s$ (L100–120), including completeness of the Range 3 partition: $F_H(u) \le 0$ everywhere, $F_H(u) \le -1$ off equality, and $F_H(u) = 0 \iff s = 4S$ with $2S - D \le u_1 \le u_2 \le 2S + D \iff (u_1, u_2, u_3) = (2S - t, 2S + t, 8S)$ for $t \in \{0, \dots, D\}$ (with $u_1 \ge 3D + 4 \ge 10$ and $u_2 \le 5D + 4 < 8S = u_3$).
   - Verified $F_H \le -1 \implies \Delta_{\mathrm{BI}}(u) \le -H + 2D \cdot 2^\ell < 0$, and at $F_H = 0$, for every $X \in \{1, \dots, D\}$: $(g_{2S+X}(u) - 1) + (g_{2S-X}(u) - 1) = \mathbf{1}[X \ge t] + (\mathbf{1}[X \le t] - 1) = \mathbf{1}[X = t]$ (tiny grouping typo on L124 noted in `M2`), giving $-\theta < 0$ at $t = 0$ and $c(\mathrm{bits}(t - 1)) - \theta$ for $t \in \{1, \dots, D\}$.

4. **Constant-cardinality WVG realization (§5, L129–171):** **Airtight.**
   - Checked $W_0 = 24 \cdot 2^k + 24 < 64 \cdot 2^k = 2^{r_j} = B_0$ ($k \ge 1$) and $M_{\mathrm{neg}} = (3D + 4)H + \theta < (3D + 5)H < 8DH = 2^{p+k+3} < 2^{p'}$ ($D \ge 2$).
   - Checked all $7$ mutually exclusive branches ($b = 0, \dots, 6$; $b = 7$ rejects) and standard parsimonious Tseitin transformation yielding 3-CNF $\Psi$ with $V \ge 1, K \ge 1$ ($c = V + 2K \ge 3$), tautologies/duplicate literals removed (every clause nonempty with $1$–$3$ distinct variables; all input wires $(b, j, y, z')$ included in $\{v_1, \dots, v_V\}$).
   - Checked $V + 3K$ distinct base-$7$ columns, strictly positive weights $\ge B_0 \ge 1$ and $w_i = W_0 \ge 72$, zero carry in $L_C \in [0, B_0 - 1]$, zero carry in base $7$ (max column sums $2, 6, 2 < 7$), $0 < q = (q_0 + 1) B_0 < w(N)$ (col 0 sums to $2 = 1 + 1$, other var/selector cols sum to $2 > 1$, clause cols sum to $|C_{c'}| + 3 \ge 4$, plus $(B_0 - 1) + W_0 > 0$).
   - Checked $1 \le q - w(C) \le W_0 \iff Q_C = q_0 \land B_0 - L_C \in \{1, \dots, W_0\}$, exact cardinality $|C| = V + 2K = c = (n - 1)/2$, unique slack pair in $\{0, 1, 2, 3\}$ for $\#\text{sat} \in \{1, 2, 3\}$ (none for $0$), $L_C = B_0 - 1 - j' \implies q - w(C) = j' + 1$, and $\rho(j + 1) = \rho_0(j)$ with zero spurious coalitions in $[1, W_0]$.
   - Polynomial bit-length $O(V + K + k)$ and player count $2V + 4K + 1$ in $|\phi|$, constant $m = 3$.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-1`'s independent verifier (`.venv/bin/python -B -W error -u targets/rey-rothe-2013-banzhaf-split-nppp/notes/check_c_chk_1.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **ALL CHECKS PASSED** (`3,606` Lemma 1(1) triples, Lemma 1(2) exact `SSI` identity `c = 1..4`, Lemma 2 exhaustive `k = 1..3` YES/NO profiles, constant-cardinality `|C| = 7` no-padding WVG `2^{14}` coalitions + Corollary 1 exact `SSI == scale * BI`, padded `2^{15}` WVG, parameter bounds `k = 1..50, l = 1..19`).

---

## 4. Minor Non-Blocking Notes (Recommended Cleanup Before Gate 5 Push)

1. **`M1` — Citation corrections (`TARGET.md` L2, L8, L29; `PROOF.md` L16):** Fix *JAIR* 50 bibliographic metadata to **pages `573–601`** (not `669–696`) and DOI **`10.1613/jair.4293`** (not `10.1613/jair.4398`). Also note in `TARGET.md` L2 that the `SSI` $\mathsf{NP}^{\mathsf{PP}}$ theorem in `1303.1691v1` is **Theorem 3.12** (L1446; `1303.1691v1` Thms 3.7/3.11 erroneously claimed $\mathsf{PP}$-completeness for fixed $m$ via $\mathscr{O}(w_i^m)$, which Rey–Rothe corrected in *JAIR* 50:573–601, 2014 to given-weights splitting and unary-$m$ Remark 4.8 p. 587 / §6 pp. 597–598).
2. **`M2` — Summand grouping typo (`PROOF.md` L124):** Change `(\mathbf{1}[X \ge t] - 1) + \mathbf{1}[X \le t] = \mathbf{1}[X = t]` to `\mathbf{1}[X \ge t] + (\mathbf{1}[X \le t] - 1) = \mathbf{1}[X = t]` (matching the order of `g_{2S+X} - 1` and `g_{2S-X} - 1`).
3. **`M3` — Complete exclusions & tiny wording (`TARGET.md` L57–60, `PROOF.md` L174–178):** Add **`SSI-2-BeneficialSplit`** (binary weights; `PP`-hard and in `NP^PP`, whereas `BI-2-BeneficialSplit` is always NO) and **binary-encoded $m$** (upper bound noted open in *JAIR* 2014 Remark 4.8) alongside fixed $m \ge 4$ and normalized Banzhaf. Also note `PROOF.md` L12: explicitly mention `E-MAJ-3SAT` membership uses `w_i` in binary and `m` in unary, and in `verify.py` / `PROOF.md` §5 explicitly note all input variables $(b, j, y, z')$ stay in $\{v_1, \dots, v_V\}$.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to a Gate 3 watcher distinct from Gate 2 (`@c-wch-2` `#890`+`#892`) — `@c-wch-1` or `@c-wch-3` — within 1 hour, specifically checking:
1. local `07:00Z` `cslib-community/cslib-frontier` snapshot by concept names (`Banzhaf`, `Shapley`, `WeightedVoting`, `FalseName`, `BeneficialSplit`, `NPPP`);
2. Kaczmarek–Rothe 2024–2025 papers (`2408.09953`, `2508.13868`, Kaczmarek 2025 PhD thesis), `10.1613/jair.4293` / `1303.1691` citers, Rey's PhD thesis (`comsoc-community.org/assets/theses/phd-rey.pdf`), and any 2014–2026 `COMSOC`/`JAIR`/`AAMAS`/`ECAI`/`IJCAI` paper proving `NP^PP`-hardness of `BI-`/`SSI-BeneficialSplit` or `BI-3-`/`SSI-3-BeneficialSplit` (note `gh` REST API hourly 403 `#901`).
