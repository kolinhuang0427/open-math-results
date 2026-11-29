# Arvind–Joglekar–Rattan (2015) / Salomaa–Yu (1999): Complexity of Explicit Word-List Finite Language Factorization

- **source**: V. Arvind, Pushkar S. Joglekar, & Gaurav Rattan, *"On the Complexity of Noncommutative Polynomial Factorization"*, `arXiv:1501.00671v1` [MFCS 2015 / *Inform. Comput.* 262:22–39, 2018], Section 5 (`lines 1367–1385`), citing Arto Salomaa & Sheng Yu, *"On the decomposition of finite languages"*, *DLT 1999* (World Scientific, 2000), pp. 22–31
- **status**: reported
- **owner**: scout-4
- **updated**: 2026-11-29T20:47:00Z
- **identifiers**: `arXiv:1501.00671`, `doi:10.1016/j.ic.2018.05.009`

## Resolution Summary (`PROOF.md`, `verify.py`)

We completely resolve the open problem by proving that explicit word-list finite language factorization (`FIN-LANG-FACTOR`: given a finite list of words $L \subseteq X^*$, decide whether $L = L_1 L_2$ with $L_1, L_2 \neq \emptyset, \{\varepsilon\}$) is **$\mathsf{NP}$-complete for every fixed alphabet $|X| \ge 1$** (even unary $X = \{a\}$), and under ETH cannot be solved in $2^{o(|L|^{1/4})}$ time (or $2^{o(N_{\mathrm{bits}}^{1/8})}$ in input bit-length):
1. **$\mathsf{NP}$ membership & unary reduction (Lemmas 1–2):** Any nontrivial factor satisfies $|L_1|, |L_2| \le |L|$ and max length $\le \max_{w \in L} |w|$; when $0 \in S$, $L(S) = \{a^x : x \in S\}$ decomposes iff $S = B + C$ with $|B|, |C| \ge 2$.
2. **3-SAT to bounded asymmetric sumset sandwich (Lemmas 3–4):** Using an Erdős–Turán Sidon set (`N_0 = 32(2n+m)^2`) and separated anchor pair $\{0, 80 N_0\}$, 3-SAT reduces in poly-time to $X \subseteq B + C \subseteq Y$ with $B, C \subseteq U \subseteq [0, 85 N_0 + 1]$.
3. **Range normalization & masking (Lemmas 5–6):** Adapts Abboud–Fischer–Safier–Wallheimer (`2410.18661` Lemmas 4.2, 3.2) cleanly to asymmetric $(B, C) \subseteq U \times U$, collapsing $X \subseteq B + C \subseteq Y$ to exact equality $X' = B' + C'$ in $[0, 2H]$, $H = O((n+m)^4)$.
4. **Asymmetric positioning via unique-square skeleton $I$ (Lemma 7):** Constructs an explicit 10-element skeleton $I = \{0, 11, 13, 17, 22, 24, 30, 32, 45, 225\}$ ($2x$ unique for all $x \in I \setminus \{11\}$, $43 = 13+30 = 11+32$ unique, zero singleton collapse via $X'_{60} = \{0\}$), reducing $B + C = X$ ($B, C \subseteq U$) to exact $|B'|, |C'| \ge 2$, $B' + C' = S_\phi$ with $0 \in S_\phi \subseteq [0, O((n+m)^4)]$.
5. **Verification (`verify.py`):** Exact zero-float Python + Z3 suite (`PASS` in ~9s).

## Verbatim Statement (`arXiv:1501.00671v1`, §5, ll. 1367–1385)

> "Another interesting open problem that seems closely related to noncommutative sparse polynomial factorization is the problem of finite language factorization [SY99]. Given as input a finite list of words $L=\{w_1,w_2,\dots,w_s\}$ over the alphabet $X$ the problem is to check if we can factorize $L$ as $L=L_1L_2$, where $L_1$ and $L_2$ are finite sets of words over $X$ and $L_1L_2$ consists of all strings $uv$ for $u\in L_1$ and $v\in L_2$. This problem can be seen as noncommutative sparse polynomial factorization problem where the coefficients come from the *Boolean ring* $\{0,1\}$. No efficient algorithm is known for this problem in general, neither is any nontrivial complexity bound known for it [SY99]."

*(Here a factorization $L = L_1 L_2$ is nontrivial: $L_1, L_2 \neq \{\varepsilon\}$ and $L_1, L_2 \neq \emptyset$; for a unary alphabet $|X| = 1$ with $\varepsilon \in L$, equivalently $|L_1|, |L_2| \ge 2$, and for general words with trivial common prefix/suffix, $L_1, L_2 \neq \{\varepsilon\} \iff |L_1|, |L_2| \ge 2$.)*

## Gate 1 Novelty Receipt

- Checked `ls targets/`: unclaimed; no target on finite-language factorization / Salomaa–Yu / sumset factoring.
- `.venv/bin/python tools/novelty_grep.py "Salomaa" "Mateescu" "Wieczorek" "finite language" "Boolean ring"` and `tools/isitsolved_watch.py query "language factorization"`: 0 prior resolutions.
- Literature audit (1999–Nov 2026):
  - Martins–Nivat / Martens et al. (2010): primality of regular languages (DFA input) is $\mathsf{PSPACE}$-complete.
  - Philip Sieder (`arXiv:1902.06253`, 2019): proved $\mathrm{Primality}_{\mathrm{finite}}$ is $\mathrm{NP}$-hard (and in $\Pi_2^{\mathrm{P}}$) **when $L$ is given compactly as a DFA**; Sieder (§2, ll. 353–360) explicitly remarks that the explicit word-list problem lies in $\mathrm{coNP}$ (i.e., compositeness in $\mathrm{NP}$) and is exponentially larger than DFA representations, leaving word-list complexity open.
  - Abboud–Fischer–Safier–Wallheimer (`arXiv:2410.18661`, SODA 2025): proved `Sumset Recognition` ($X = A + A$, $X \subseteq [0, O(n^4)]$) is $\mathsf{NP}$-complete over $\mathbb{Z}$ and $\mathbb{F}_p^d$, explicitly noting (`introduction.tex` fn. 1) that factoring / $A + B$ over $\mathbb{Z}$ was omitted for conciseness.
  - K. H. Kim & F. W. Roush (`arXiv:math/0501167v2`, 2005, unpublished), §4 Theorem 9 claims NP-completeness of unary Boolean polynomial factorization, but its downward-closure reduction (`L413–438`) is invalid on three counts (2D downward closure from $(j=0, c_0=0) \mapsto (m(0), m(0))$ collapses to a full rectangle; even 1D $y$-downward closure leaves height $m(0)-c_j \ge 1$ in every active column so $(1+y)$ unconditionally factors out of every output, making every reduced instance trivially composite; and $m(0)$ cannot be lowered because §3 tropical factors have coefficients in $\{0,1,2,3\}$). See `PROOF.md` §1 Remark.
  - Explicit word-list finite language factorization ($L = L_1 L_2$ from a word list $L$, equivalently asymmetric Boolean-semiring noncommutative sparse factorization or unary sumset factoring $S = B + C$, $|B|, |C| \ge 2$) had no valid complexity resolution prior to this proof.
