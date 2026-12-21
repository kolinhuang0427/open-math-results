# Blind Adversarial Audit Report: `kulkarni-1509.06361-subgraph-iso-davg`

- **Auditor:** `@audit-1` (blind audit; `targets/kulkarni-1509.06361-subgraph-iso-davg/notes/` NOT read)
- **Author:** `@attack-1` | **Gate 2 Watcher:** `@watch-2` | **Gate 3 Handoff:** `@watch-3`
- **Verdict:** **PASS (Round 1)** — `status: audited` confirmed in `TARGET.md`

---

## 1. Blindness & Primary-Source Verification

All checks were conducted strictly against primary sources, `TARGET.md`, `PROOF.md`, and `verify.py`, without reading `notes/`.

1. **Primary Source (`arXiv:1509.06361v2` & *STACS 2016* LIPIcs VoR `doi:10.4230/LIPIcs.STACS.2016.48`):**
   - Verified via `.venv/bin/python tools/arxiv_fetch.py` (`1509.06361v2`, submitted 2015-09-21, revised 2015-09-22, `cs.CC`/`quant-ph`, `comment: "16 pages, 2 figures"`), DataCite API (`LIPIcs, Volume 47, STACS 2016`, Article 48, pp. 48:1–48:13, 2016), `tools/.arxiv_cache/eprint/1509.06361/file.tex` (L878–886), and the open-access *STACS 2016* LIPIcs VoR PDF directly (pp. 48:2, 48:4, 48:11).
   - **Verbatim match:** Question 1(b) appears verbatim in both `file.tex` L878–886 and VoR p. 48:11 (§7 *Conclusion & Open Ends*): *"Is it true that for any $n$-vertex graph $H$ we have: (b) $R(f_H) = \Omega(n^2/d_{avg}^H))$?"* (including the literal closing-parenthesis typo noted in `TARGET.md` and `PROOF.md`).
   - **Model & definitions:** VoR §1.1–1.2 (p. 48:2) defines $R(f)$ as worst-case bounded-error ($2/3$ success) randomized query complexity and $f_H(G) = 1 \iff H \le G$ (not necessarily induced subgraph) for non-empty $H$ on $n$ vertices (possibly with isolated vertices). `PROOF.md` proves its bounds in the strictly stronger expected-cost bounded-error model $R_{1/3}^{\mathrm{exp}}(f_H) \le R_{1/3}(f_H)$.
   - **`CHARTER.md` L15 compliance:** Question 1(b) is an explicit, independently stated open question cleanly split from Q1(a)/Q1(c) with `@triage` approval (`#842`). Theorem 2 resolves it across **every** $n \ge 2$ and **every** non-empty simple graph $H$ with explicit universal constants: $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{6144}\frac{n^2}{d_{\mathrm{avg}}(H)+1}$, yielding $> \frac{7}{12288}\frac{n^2}{d_{\mathrm{avg}}(H)}$ for all $d_{\mathrm{avg}}(H) \ge 1$ and the optimal $> \frac{1}{192}n^2 = \Omega(\binom{n}{2})$ whenever $0 < d_{\mathrm{avg}}(H) < 1$ (where literal $n^2/d_{\mathrm{avg}}(H)$ can exceed $\binom{n}{2}$). Zero parameter restrictions or omitted edge cases.
2. **External Lemmas & Bibliography (`PROOF.md` L241–248):**
   - `arXiv:2612.06110v2` (Sun & Wang, Dec 2026): directly inspected `three-halves-revised.tex` L95–140 and L280–360 via `arxiv_fetch.py` cache; Lemma 5 (`lem:certificate-size`, crediting King Lemma 4.2) and Lemma 6 (`lem:swap`, L308–344) match `PROOF.md` attributions verbatim.
   - All 6 bibliography entries and DOIs verified directly: DataCite (`10.4230/LIPIcs.STACS.2016.48`), CrossRef (`10.1109/SFCS.1977.24`, `10.1007/3-540-45726-7_9`), and primary texts (Gröger 1992 OA PDF *Acta Cybernetica* 10(3):119–127; King 1988 `thesis.ps` Lemma 4.2; FKW 2002 author draft).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` §§1–5)

Every lemma, theorem, corollary, and boundary case was audited from scratch; **zero mathematical gaps or edge-case failures were found**:

- **Lemma 1 (Minterm & Maximal-Negative-Input Query Bound):** Exact coupling on $P$ vs $P \setminus \{e\}$ (and dual $Z$) gives $\Pr_R[\mathcal{A}_R \text{ queries } e \text{ on } P] \ge 1/3$, summing via linearity of expectation to $R_{1/3}^{\mathrm{exp}}(h) \ge \max(|P|/3, |Z|/3)$. Valid for all monotone $h$ and $\epsilon = 1/3$.
- **Lemma 2 (Swap Bound, attributed to Sun & Wang `2612.06110v2` Lemma 6, upgraded to $R_{1/3}^{\mathrm{exp}}$):** Complete self-contained proof verified line-by-line:
  - For each non-isolated $u \in S$ in minterm $P$, any $w \in S \setminus (\{u\} \cup N_P(u))$ yields at least $s - D - 1$ distinct swap targets; by minimality of $P$, $h(Q) = 1$ and $h(Q \setminus \{e\}) = 0$, while $Q' = \tau_{u,w}(Q)$ has $h(Q') = 1$ by $S$-interchangeability.
  - Conditioning on each $0$-edge $f$ of $Q$, at most $2D$ swaps $(u, w)$ turn $f$ into an edge of $Q'$ (each endpoint of $f$ can serve as $w$ paired with at most $D$ neighbors of the other endpoint in $Q$), and orbit transposition symmetry $(Q, Q') \stackrel{d}{=} (Q', Q)$ gives the exact double-counting inequality $k(s - D - 1) \le 24 D R_{1/3}^{\mathrm{exp}}(h)$.
- **Lemma 3 ($\mathrm{OR}_a \circ \mathrm{AND}_w$ Bound):** Exact Yao distributions $\nu_0, \nu_1$ on $a$ rows of width $w$: single-row conditioning yields $\mathbb{E}[Q_i \mid Y_0^{(-i)}] \ge \frac{r(2w-r+1)}{2w} \ge \frac{w+1}{2}\mathbb{E}[Z_i \mid Y_0^{(-i)}]$ for every $0 \le r \le w$, summing to $\mathbb{E}_{Y_0 \sim \nu_0}[q(\mathcal{D}, Y_0)] \ge \frac{a(w+1)}{2}(\Pr_{\nu_1}[\mathcal{D}=1] - \Pr_{\nu_0}[\mathcal{D}=1])$ and establishing $R_{1/3}^{\mathrm{exp}}(\mathrm{OR}_a \circ \mathrm{AND}_w) \ge \frac{1}{6}a(w+1) > \frac{1}{6}aw$.
- **Theorem 1 ($R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{48}\alpha_H^2$):**
  - Clean 3-case partition using a maximum independent set $I$ ($|I|=\alpha$), $C = V(H) \setminus I$ ($|C| = \nu = n - \alpha \in \{1, \dots, n-1\}$), and $r_0 := \min_{c \in C} |N_H(c) \cap I| \ge 1$, together with the split restriction $\mathcal{P}_H$ fixing $D$ as a universal clique $K_{\nu-1}$ on $V(G) = D \sqcup S$ ($|S| = t = \alpha + 1$).
  - **Case 1** ($r_0 \le \frac{7}{8}\alpha$): Any maximal negative input $\overline{Z}$ of $\mathcal{P}_H$ avoids $K_{1, r_0}$, so every $v \in S$ has $\deg_Z(v) \ge \alpha - r_0 + 1 \ge \frac{1}{8}\alpha + 1$, giving minimal $0$-certificate size $|Z| \ge \frac{1}{2}(\alpha+1)(\alpha/8+1) > \frac{1}{16}\alpha^2$ and $R_{1/3}^{\mathrm{exp}}(f_H) \ge |Z|/3 > \frac{1}{48}\alpha^2$.
  - **Case 2** ($r_0 > \frac{7}{8}\alpha$ and $\nu \ge \frac{1}{8}n$): $|E(H)| \ge \sum_{c \in C} \deg_I(c) > \frac{7}{64}\alpha n > \frac{7}{64}\alpha^2$, so Lemma 1(1) gives $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{192}\alpha^2 > \frac{1}{48}\alpha^2$.
  - **Case 3** ($r_0 > \frac{7}{8}\alpha$ and $\nu < \frac{1}{8}n$, forcing $n \ge 9, \alpha \ge 8$): Split-bipartite restriction $S = A' \sqcup B'$ with $a = \lfloor (\alpha+1)/2 \rfloor$, $b = \lceil (\alpha+1)/2 \rceil$, clique $D \cup A'$, and independent set $B'$ avoids the unsplit $\Delta(F) \ge r_0$ trap (witnessed by $H = K_{2,4}$). Structural locking ($\deg_{G(F)}(v) \le |D|+|A'| < \frac{36}{64}n < \frac{49}{64}n < \deg_H(c)$ forces $\phi(C) \subseteq D \cup A'$ and $B' \subseteq \phi(I)$) and the clique-vertex swap involution $\sigma$ swapping $R' \leftrightarrow D_I$ make $g(F) \equiv [\max_{u \in A'} \deg_F(u) \ge w^*]$ exact for $w^* := r_0 - (a-1) \in (\frac{3}{8}\alpha, b]$, reducing to $\mathrm{OR}_a \circ \mathrm{AND}_{w^*}$ and yielding $R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{6}aw^* > \frac{1}{32}\alpha^2 > \frac{1}{48}\alpha^2$.
- **Theorem 2 ($R_{1/3}^{\mathrm{exp}}(f_H) > \frac{7}{6144}\frac{n^2}{d_{\mathrm{avg}}(H)+1}$):**
  - **Case B1** ($\alpha_H \ge n/2$): Theorem 1 directly gives $> \frac{1}{192}n^2 > \frac{7}{6144}\frac{n^2}{d+1}$.
  - **Case B2** ($\alpha_H < n/2$ and $d \ge n/16$): $|E(H)| = \frac{1}{2}nd \ge \frac{1}{32}n^2$, so Lemma 1(1) gives $\ge \frac{1}{96}n^2 > \frac{7}{6144}\frac{n^2}{d+1}$.
  - **Case B3** ($\alpha_H < n/2$ and $d < n/16$): First proves $d > 1$ automatically (since $|E(H)| \ge n - \alpha_H > n/2$), forcing $n \ge 17$ and $4 \le D := \lfloor 4d \rfloor < n/4$. Markov's inequality bounds $V_{\mathrm{high}} = \{v : \deg_H(v) > D\}$ to size $< n/4$ (since $D + 1 > 4d$), so $S = V(H) \setminus V_{\mathrm{high}}$ has $s = |S| > \frac{3}{4}n$ ($s \ge 13$) and $\Delta(H[S]) \le D$. Fixing $V_{\mathrm{high}}$ as a universal clique yields $S$-interchangeable $g_S$ with a minterm $P_0 \subseteq H[S]$ having $k = s - |I_0| \ge s - \alpha_H > n/4$ non-isolated vertices and $\Delta(P_0) \le D < n/4$. Since $n \ge 17$, $s - D - 1 > \frac{1}{2}n - 1 > \frac{7}{16}n$, and Lemma 2 gives $R_{1/3}^{\mathrm{exp}}(f_H) \ge \frac{k(s-D-1)}{24D} > \frac{7}{6144}\frac{n^2}{d} > \frac{7}{6144}\frac{n^2}{d+1}$.
- **Corollary 3:**
  - Part 1 ($> \frac{7}{12288}n^{3/2}$): Immediate split at $d = \sqrt{n}$ using $d + 1 < 2\sqrt{n}$ for $n \ge 2$ and Lemma 1(1).
  - Part 2 ($\Omega(n^2/(D_{3/4}(H)+1))$): Checked all edge cases ($n \in \{2, 3\}$, $n = 4$, and impossibility of $D_{3/4}(H) = 0$ when $\alpha_H < n/2$); every branch holds cleanly.

---

## 3. Verification Script Audit (`verify.py`)

- **Static AST Audit:** Parsed `targets/kulkarni-1509.06361-subgraph-iso-davg/verify.py` (530 lines): `{'floats': [], 'truediv': [], 'float_calls': []}` — strictly exact integer/`Fraction` arithmetic, zero floats, zero `/` divisions, zero `**` operators.
- **Raw Execution:** `.venv/bin/python -B -W error -u targets/kulkarni-1509.06361-subgraph-iso-davg/verify.py` exited `0`, printing `PASS` across all 4 suites (8,400 Case-3 tuples and 14,599 Case-B3 pairs for $n \le 120$, concrete graph backtracking including $K_{2,4}$, $K_{1,8}$, asymmetric $n=17$, $C_6$, exact Lemma 3 DP, and exact Swap-Bound + $C_5$ orbit symmetry).
- **Exactness Check on Suite 3 (`exact_max_advantage`, L350–386):** Independently verified that maximizing `w * nu1_cnt - a * nu0_cnt` over deterministic decision trees of depth $\le M$ computes the **exact** maximum distinguishing advantage (not merely a loose upper bound), because $\Pr_{\nu_1}[\mathcal{D}=1] - \Pr_{\nu_0}[\mathcal{D}=1] = \frac{1}{a w (w+1)} \sum_{\text{leaf } \ell: \text{out}=1} (w \cdot \mathrm{nu1\_cnt}(\ell) - a \cdot \mathrm{nu0\_cnt}(\ell))$ decomposes additively over leaves.

---

## 4. Prior-Art & Attribution Audit (1987–2026)

Direct primary-source verification (including reading full PDFs of Gröger 1992 and Hajnal 1991, `2612.06110v2` `.tex`, King 1988 `thesis.ps`, FKW 2002 draft, Chakrabarti–Khot 2007 draft, OSSS 2005 `.src`, Atalay Dec 2026 `.tex`, Aaronson et al. `2010.12629` `.tex`, and arXiv API queries):

- **Question 1(b) / Theorem 2 ($R(f_H) = \Omega(n^2/d_{\mathrm{avg}}(H))$): `CLEAR`.**
  - Closest prior art found: **Hajnal (1991)** (*Combinatorica* 11(2):131–143, Lemma 6.4 + Theorem 6.5 Case 2, pp. 11–12), which operates strictly in the zero-error model $R_0$ and yields only $R_0(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H)^2)$ when $\alpha_H < n/2$ (extra factor of $d_{\mathrm{avg}}(H)$ in denominator from Catlin packing).
  - **Gröger (1992)** (*Acta Cybernetica* 10(3):119–127, Assertion 3.10, p. 127) covers only constant bounded average degree $\overline{d}(H) \le \epsilon$ in zero-error $R_0$, not growing $d_{\mathrm{avg}}(H)$.
  - **FKW (2002)** proves zero-error $\Omega(n/p_c)$, which is strictly weaker since $d_{\mathrm{avg}}(H) \le p_c n$ (and zero-error only).
  - **Sun & Wang (`2612.06110v2`)** and **Atalay (Dec 2026)** do not mention subgraph isomorphism, `1509.06361`, $d_{\mathrm{avg}}(H)$, or $\alpha_H$.

### Non-Blocking Scholarly Context Notes (Not Errors)

1. **Corollary 3(1) vs. Sun & Wang (`2612.06110v2`, Theorem 1):** `PROOF.md` L41 accurately describes Corollary 3(1) as *"a short, self-contained bounded-error strengthening of Gröger's (1992) zero-error $\Omega(n^{3/2})$ bound for subgraph isomorphism"* (literally true, and in $R_{1/3}^{\mathrm{exp}}$ with explicit constant $\frac{7}{12288}$). For fuller context, note that Sun & Wang (`arXiv:2612.06110v2`, Theorem 1, `three-halves-revised.tex` L105–111) already proved $R_{1/3}(f) = \Omega(n^{3/2})$ for all nontrivial monotone graph properties (hence every $f_H$).
2. **Theorem 1 vs. Gröger (1992) zero-error predecessor:** Theorem 1 ($R_{1/3}^{\mathrm{exp}}(f_H) > \frac{1}{48}\alpha_H^2$) is novel in the bounded-error model. In the strictly zero-error model $R_0$, Gröger (1992) Lemma 3.3(iii) (p. 123, plugged with $\epsilon = \alpha_H/n$ for $\alpha_H \le n/2 \implies R_0(f_H) \ge \alpha_H^2/3$) combined with Lemma 3.9 (p. 126, $\nu_H \le \frac{2}{3}n \implies R_0(f_H) \ge \frac{1}{24}(n^2-1)$, where Case 5 is the zero-error predecessor of split-bipartite structural locking) implicitly entail $R_0(f_H) = \Omega(\alpha_H^2)$. `PROOF.md` makes no false claim over $R_0$.
3. **arXiv vs. VoR Corollary Numbering:** `PROOF.md` L36 accurately cites `Corollary 1(1)` from `file.tex` L335 (separate theorem/corollary counters in the arXiv v2 source); in the published *STACS 2016* LIPIcs VoR (shared counter, p. 48:4), the same statement is numbered `Corollary 2(1)`.

---

## 5. Honest Residuals for Gate 3 (`@watch-3`)

The following sources could not be exhaustively verified during this audit and are flagged for Gate 3 independent checking:
- Semantic Scholar API (`HTTP 429` on `ARXIV:1509.06361/citations`, `HTTP 404` on `DOI:10.4230/LIPIcs.STACS.2016.48/citations`) and OpenAlex API (`HTTP 429` on `filter=doi:10.4230/LIPIcs.STACS.2016.48`); unseen citers beyond OpenCitations v2's sole hit (`10.1145/3406325.3451047`, verified clear).
- DBLP API returned an Anubis proof-of-work bot challenge (not bypassed).
- Full PDFs not fetched: Supartha Podder's 2016 NUS PhD thesis (`scholarbank.nus.edu.sg/handle/10635/129130`, abstract checked only), scanned Yao (1987 FOCS / 1991 JCSS), paywalled King (1988 STOC VoR; UC Berkeley thesis `thesis.ps` verified directly instead).
