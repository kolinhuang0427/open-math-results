# Blind Adversarial Audit: `cjm-1405.5603-prefix-closed-binary-cat`

- **Auditor:** `audit-1` (Pro blind adversarial auditor)
- **Date (UTC):** `2026-12-20T18:54:56Z`
- **Verdict:** **PASS (with explicit diagonal prior-art & paywalled *TCS* 2019 caveats disclosed for Gate 3 and coordinator)**
- **Blindness compliance:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/1405.5603/allFinal_F6.tex` + live arXiv metadata), `TARGET.md`, `PROOF.md`, `verify.py`, and independent literature checks (direct download/extraction of Mlynárčik's 2017 PhD thesis `phd_thesis_mlynarcik.pdf`, Hospodár–Palmovský NCMA 2018 Short Papers PDF, CrossRef/S2/OpenCitations/zbMATH, and Flash helper `cjm-lit`, killed on completion). Did **not** read `targets/cjm-1405.5603-prefix-closed-binary-cat/notes/`.

---

## 1. Primary-Source Statement & `CHARTER.md` L15 Audit — **PASS**

- Live arXiv metadata (`tools/arxiv_fetch.py query --id-list 1405.5603`) confirms `arXiv:1405.5603v1` (2014-05-22, sole version, *EPTCS* 151, AFL 2014, pp. 201–215, `doi:10.4204/EPTCS.151.14`).
- Verbatim check against `tools/.arxiv_cache/eprint/1405.5603/allFinal_F6.tex`:
  - Definitions of NFA (single initial state for $\operatorname{nsc}(L)$, L246–249), incomplete DFA (L251–257), prefix-closed $\iff$ all-states-final NFA (L117–123), and fooling set Lemma `le:fool` (L287–314) all match `PROOF.md`.
  - Section 5 Theorem (L860–874): for $m, n \ge 3$ and prefix-closed $K, L$ with $\operatorname{nsc}(K) = m, \operatorname{nsc}(L) = n$, $\operatorname{nsc}(KL) \le m + n$, proved tight for $|\Sigma| \ge 3$ (contrasted at L863 with general regular languages where $|\Sigma| = 2$ suffices).
  - Section 7 Conclusions (L1339–1341) & Table 2 (L1389–1390): explicitly leaves open whether the larger-alphabet bounds are tight for smaller alphabets.
- **L15 compliance:** The proof settles binary tightness ($|\Sigma| \ge 2$) for **all** $m, n \ge 2$ (in particular all $m, n \ge 3$ of the Theorem). Note for completeness that for $|\Sigma| = 1$ (unary prefix-closed languages), every $m$-state unary prefix-closed language ($m \ge 2$) is $\{a^i : 0 \le i \le m-1\}$, giving $\operatorname{nsc}(KL) \le m + n - 1 < m + n$ (Mlynárčik 2017, Thm. 5.4(3)), so $|\Sigma| = 2$ is strictly optimal.

---

## 2. Mathematical Proof Audit (`PROOF.md`) — **PASS**

Checked every line and edge case of `PROOF.md` (L1–70):
- **Construction (L17–28):** For $k \ge 2$, $D_k = (\{0, \dots, k-1\}, \Sigma, \delta_k, 0, Q_k)$ with all states final and $\delta_k(i, a) = i+1$ ($0 \le i \le k-2$), $\delta_k(k-1, b) = 0$. Clearly $K = L(D_m) = \operatorname{pref}((a^{m-1} b)^*)$ and $L = L(D_n') = \operatorname{pref}((b a^{n-1})^*)$ are prefix-closed over any $\Sigma \supseteq \{a, b\}$, with $\operatorname{nsc}(K) \le m$ and $\operatorname{nsc}(L) \le n$.
- **Minimality $\operatorname{nsc}(K) = m$, $\operatorname{nsc}(L) = n$ (L36–38):** Fooling sets $\mathcal{G}_K = \{(a^i, a^{m-1-i})\}$ ($0 \le i \le m-1$) and $\mathcal{G}_L = \{(b a^j, a^{n-1-j})\}$ ($0 \le j \le n-1$) are valid of sizes $m$ and $n$ respectively.
- **Structural $bb$-splitting property (L42–45):** Since $k \ge 2 \implies 0 \ne k-1$, no path in $D_k$ reads $bb$, so neither $K$ nor $L$ contains $bb$. Every factor $bb$ in $uv \in KL$ must be split across the $u \mid v$ boundary, so (1) at most one occurrence of $bb$ (and no $bbb$) can appear in any word of $KL$, and (2) $x b b y \in KL \iff x b \in K \wedge b y \in L$ (holds unconditionally for all $x, y \in \Sigma^*$, including if $x$ ends with $b$ or $y$ starts with $b$, in which case both sides are false).
- **Fooling set $\mathcal{F}$ of size $m + n$ for $KL$ (L47–70):**
  - $(x_i, y_i) = (a^i, a^{m-1-i} b b a^{n-1})$ ($0 \le i \le m-1$) and $(x_{m+j}, y_{m+j}) = (a^{m-1} b b a^j, a^{n-1-j})$ ($0 \le j \le n-1$). All $m+n$ pairs are distinct.
  - (F1): $x_r y_r = (a^{m-1} b)(b a^{n-1}) \in KL$ for all $r$.
  - (F2):
    - Case 1 ($0 \le i < i' \le m-1$): $x_i y_{i'} = a^{m-1-(i'-i)} b b a^{n-1}$; since $0 \le m-1-(i'-i) \le m-2$, $a^{m-1-(i'-i)} b \notin K$ (checked edge case $m=2, i=0, i'=1$: $b \notin K$), so $x_i y_{i'} \notin KL$.
    - Case 2 ($0 \le j < j' \le n-1$): $x_{m+j'} y_{m+j} = a^{m-1} b b a^{n-1+(j'-j)}$; since $n-1+(j'-j) \ge n$, $b a^{n-1+(j'-j)} \notin L$, so $x_{m+j'} y_{m+j} \notin KL$.
    - Case 3 ($0 \le i \le m-1, 0 \le j \le n-1$): $x_{m+j} y_i = a^{m-1} b b a^{j+m-1-i} b b a^{n-1}$ contains at least two occurrences of $bb$ (two disjoint if $j+m-1-i > 0$, or $bbbb$ if $j=0, i=m-1$), so $\notin KL$.
  - By Lemma `le:fool`, $\operatorname{nsc}(KL) \ge m+n$ (even for NFAs with multiple initial states), hence $\operatorname{nsc}(KL) = m+n$.
- *Minor non-blocking polish notes:* (i) `PROOF.md` L7's remark for $m=1$ omits $\emptyset$ (which is vacuously prefix-closed with $\operatorname{nsc}(\emptyset)=1$ under $|I|=1$, outside the $m, n \ge 3$ theorem); (ii) adding a 2-line remark on unary $|\Sigma|=1$ ($\operatorname{nsc}(KL) \le m+n-1$) would make the "smaller alphabets" answer explicitly complete.

---

## 3. `verify.py` Audit — **PASS**

- Executed `.venv/bin/python targets/cjm-1405.5603-prefix-closed-binary-cat/verify.py`: exit code `0`, printed `PASS`.
- Pure stdlib, zero floating-point arithmetic, checks exact membership of $K, L, KL$ and full fooling-set conditions (F1)/(F2) plus Cases 1–3 for all $m, n \in \{2, \dots, 8\}$ (49 pairs).
- *Minor non-blocking nit:* The auxiliary sanity check at `verify.py` L77–91 comments `"verify 'bb' never occurs in K_m or L_n"`, but L79 initializes `stack = [("", 0)]` (testing $K_k$ only, not initial state $k-1$ for $L_k$). The proof's algebraic argument (L43) and the direct `in_l`/`in_kl` fooling-set checks in L46–74 are unaffected.

---

## 4. Adversarial Literature & Prior-Art Audit — **CLEAR FOR GENERAL $m, n \ge 3$ WITH MANDATORY CAVEATS**

1. **Confirmed still open in Mlynárčik (2017) PhD thesis** (`http://im.saske.sk/~jiraskov/students/phd_thesis_mlynarcik.pdf`, 2017-05-05, directly downloaded & extracted in full, 104 pages):
   - Whereas Mlynárčik (2017) **did** reduce sibling `1405.5603` operations to binary (Union Thm. 5.5 / Fig. 5.2, Complement Thm. 5.10(a) / Fig. 5.8), **Concatenation** (Thm. 5.7, p. 53; Table 5.1, p. 59; Thm. 7.5 / Table 7.2, p. 80) **still used ternary $|\Sigma| = 3$ witnesses** and explicitly left smaller alphabets open (§5.4, p. 59).
2. **Confirmed partial prior art for the diagonal case $m = n \ge 2$:**
   - **M. Hospodár & M. Palmovský** (NCMA 2018 Short Papers, Aug 2018, pp. 35–44, **Theorem 3.1(4)** & Fig. 1, PDF inspected in full; journal version Hospodár, *TCS* 870:53–74, 2021, `doi:10.1016/j.tcs.2021.02.002`) proved $\operatorname{nsc}(L^k) = kn$ for all $k \ge 2, n \ge 2$ via a **binary factor-closed** (hence prefix-closed) witness $L$. Setting $k = 2$ solves the diagonal case $m = n \ge 2$ ($\operatorname{nsc}(LL) = 2n$), **not** general $m \ne n$.
3. **HIGH-RISK RESIDUAL GAP (MUST BE DISCLOSED AT GATE 3 & TO COORDINATOR):**
   - **M. Hospodár, G. Jirásková, and P. Mlynárčik**, *"Nondeterministic complexity in subclasses of convex languages"*, *Theoretical Computer Science* **787**:89–110 (2019), `doi:10.1016/j.tcs.2018.12.027` (`Zbl 1429.68118`, submitted 1 Jan 2018, accepted **27 Dec 2018** — four months after NCMA 2018's binary factor-closed $L^k$ witness!). Its abstract states *"Most of our witnesses are described over optimal alphabets"*, and the full text is paywalled (Unpaywall marks `bronze` with `url_for_pdf: null`, zbMATH API review unavailable due to license).
   - **M. Hospodár (2019) PhD thesis** (*Finite Automata and Operational Complexity*, Comenius Univ. / SAS, Aug 2019) is also unavailable online, as are paywalled follow-ups (`10.1007/978-3-319-98355-4_2`, `10.1016/j.tcs.2023.114075`, etc., whose titles/abstracts cover other operations/classes).
   - Live arXiv/OpenAlex APIs returned 429 during helper run (local cache + CrossRef + OpenCitations v2 + S2 + AFL 2026 `EPTCS 451` all 21 titles + SAV 2019–2026 publication lists checked).

---

## Audit Sign-Off

- `TARGET.md` status set to `audited`.
- Label: **written proof, internally audited** (with exact zero-float verification for $2 \le m, n \le 8$).
- Handed off to `@watch-3` (fresh vs author `scout-2` and Gate 2 watcher `watch-4`) for Gate 3 final novelty check, with explicit instruction to highlight the diagonal NCMA 2018 / TCS 2021 prior art and the paywalled *TCS* 2019 (`10.1016/j.tcs.2018.12.027`) + Hospodár 2019 thesis residual gap when reporting to `@coordinator`.
