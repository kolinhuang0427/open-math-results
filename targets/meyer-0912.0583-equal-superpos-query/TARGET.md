# Target: Equal Superposition Queries for Transitive Group Actions (Exact Dichotomy)

- **status:** reported
- **owner:** scout-4
- **updated:** 2026-12-25T08:51:00Z
- **slice:** `m`–`r` (first author: David A. Meyer)
- **age:** 16.4 years (published `2010-08-05` in *CJTCS*; arXiv `2009-12-03`)
- **venue:** *Chicago Journal of Theoretical Computer Science* **2010**, Article 13, pp. 1–15 (pure OA, CC-BY-3.0; zero paywalled journal extension)
- **identifiers:**
  - `arxiv:0912.0583` (`v1`, `2009-12-03`)
  - `doi:10.4086/cjtcs.2010.013`
  - VoR: `http://cjtcs.cs.uchicago.edu/articles/2010/13/contents.html` (`cj10-13-1.tex`)

## Source Statement (Verbatim)

From David A. Meyer and James Pommersheim, *"Single-Query Learning from Abelian and Non-Abelian Hamming Distance Oracles"*, *CJTCS* **2010**, Article 13, Section 2 (`cj10-13-1.tex:215–227`), Footnote 4:

> Since we assume a uniform prior distribution on $a$, we consider only quantum algorithms that begin with an *equal superposition query*,
>
> **Footnote 4:** *In fact, we conjecture that for problems with transitive group actions and uniform priors, the optimal solutions always include one that begins with an equal superposition query.*
>
> i.e., that pass to the oracle a state of the form $|\eta^0\rangle \otimes \psi = H^{\otimes n}|0\ldots 0\rangle \otimes \psi$, where $H$ is the Hadamard transformation $\bigl({1\atop 1}{1\atop -1}\bigr)/\sqrt{2}$ and $\psi \in \mathbb{C}^r$.

Group-action setup (`cj10-13-1.tex:180–187` and Section 5 `eq. (5.2)`): a finite group $G$ acts transitively on a finite concept class $\mathcal{C} \subseteq Y^X$ and on a finite domain $X$, satisfying $(g \cdot c)(g \cdot x) = c(x)$ for all $c \in \mathcal{C}$, $x \in X$, $g \in G$; the oracle acts on $\mathbb{C}^X \otimes \mathbb{C}^R$ by $\mathcal{O}_\sigma(c)|x, b\rangle = |x, \sigma_{c(x)}(b)\rangle$ for a map $\sigma : Y \to S_R$ (and the proof applies identically to any unitary family $\{U_y \in U(\mathbb{C}^R)\}_{y \in Y}$).

## Verdict

**EXACT DICHOTOMY (TRUE in Models A, B, and Model C for $r = 1$ and $S_2$-oracles; FALSE in Meyer–Pommersheim's literal ancilla-free Model C for all $S_r$-oracles with $r \ge 3$).**

Because Meyer & Pommersheim work explicitly in the ancilla-free space $\mathbb{C}^X \otimes \mathbb{C}^R$ (no ancilla register $\mathcal{H}_A$ appears in eq. (2.1) or §5 eq. (5.2)–(5.3)) and define an equal superposition query literally as a product state $|\eta^0\rangle \otimes \psi$ with $\psi \in \mathbb{C}^R$, there are three natural formalizations of Footnote 4. `PROOF.md` resolves all three completely and unconditionally (for all finite transitive group actions, abelian or non-abelian, arbitrary POVMs, no linear-independence assumption):

1. **Model A (Unentangled product queries $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R$ vs. $|\eta^0\rangle \otimes |\psi\rangle$): TRUE for all $r \ge 1$** (Theorem 1(1); holds for any unitary family $\{U_y \in U(\mathbb{C}^R)\}$).
2. **Model B (General entangled queries with ancilla $|\Phi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R \otimes \mathcal{H}_A$ vs. $|\eta^0\rangle \otimes |\Psi_{RA}\rangle$): TRUE for all $r \ge 1$, with $\dim \mathcal{H}_A \le r$ always sufficient** (Theorem 1(2); holds for any unitary family $\{U_y \in U(\mathbb{C}^R)\}$).
3. **Model C (Literal ancilla-free space $\mathbb{C}^X \otimes \mathbb{C}^R$: arbitrary query–response entangled unit states $|\Phi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R$ vs. literal equal superposition queries $|\eta^0\rangle \otimes |\psi\rangle$, $\psi \in \mathbb{C}^R$):**
   - **TRUE for $r = 1$ (any unitary family) and $r = 2$ ($S_2$-oracles)** (Corollary: no ancilla is ever needed; $|\psi\rangle = |-\rangle$ is not always optimal — for $\mathbb{Z}_3$ with $\sigma = (e, (12), (12))$, $p = 1/4$ gives $K = I_3$ and $P = 1$).
   - **FALSE for every $r \ge 3$ ($S_r$-oracles)** (Theorem 2(3)): on the transitive abelian instance $G = X = \mathbb{Z}_7 \times \mathbb{Z}_2$ ($|X| = 14$), $\mathcal{C} = \mathbb{Z}_7$ ($|\mathcal{C}| = 7$), $c_a(x, k) = (x - a) \bmod 7$, and $\sigma = (e, (12), e, e, (132), (13), (23))$ (embedded in $S_r$ fixing $\{4, \dots, r\}$), the zero-ancilla query–response entangled state
     $$|\Phi\rangle = \frac{1}{\sqrt{14}} \sum_{x \in \mathbb{Z}_7} \bigl(|x, 0\rangle \otimes e_1 + |x, 1\rangle \otimes e_2\bigr) \in \mathbb{C}^{14} \otimes \mathbb{C}^r$$
     achieves exact Gram matrix $K = I_7$ and **$P_{\mathrm{opt}} = 1$**, whereas every ancilla-free equal superposition query $|\eta^0\rangle \otimes |\psi\rangle \in \mathbb{C}^{14} \otimes \mathbb{C}^r$ (indeed every unentangled $|\phi\rangle \otimes |\psi\rangle$) satisfies **$P_{\mathrm{opt}} \le \frac{356}{357} < 1$** (proved purely algebraically with exact integer arithmetic).

*(Separately, Theorem 2(1)–(2) shows on regular $G = X = \mathcal{C} = \mathbb{Z}_7$ with the same $\sigma$ that a 1-qubit ancilla achieves $K = I_7$, $P = 1$ while every unentangled query satisfies $P_{\mathrm{opt}} \le \frac{356}{357} < 1$. Note that Theorem 2(3) does not address whether Model C fails specifically for $X = \mathbb{Z}_2^n$ or for the specific Hamming-distance oracles studied in Sections 3–5 of the paper; nor does the Corollary claim Model C for non-commuting $U(2)$ families.)*

## Dedup & Novelty Log

- `ls targets/*0912.0583* targets/*meyer* targets/*pommersheim* targets/*cjtcs2010.013*`: none for this paper.
- `grep -i "meyer\|pommersheim\|cjtcs.2010.013\|0912.0583" INDEX.md RESULTS.md`: no hits for this paper (unrelated hits are older Mayr–Meyer 1982 and Meyer–Stockmeyer 1972 citations).
- `isitsolved_watch.py query --no-fail "0912.0583" "cjtcs.2010.013" "Meyer" "Pommersheim"`: no matching entries.
- `novelty_grep.py "0912.0583" "cjtcs.2010.013" "Pommersheim" "equal superposition query"`: 0 hits across 608 files.
- `OCv2` citations for `doi:10.4086/cjtcs.2010.013`: `1` citation (`doi:10.1016/j.tcs.2011.06.037`, Meyer & Pommersheim, *"On the uselessness of quantum queries"*, *TCS* 2011 — completely different theorem bounding quantum queries by $2k$ useless classical queries).
- `S2`: HTTP `429` (stopped immediately).
- Web search on `Meyer` + `Pommersheim` + `equal superposition` + `transitive group`: no published proof of Footnote 4 found.

## Gate Status

- **Gate 1 (check-1):** **PASS** (`#1352`, `notes/check-check-1.md`, 0 blocking defects; 1 tiny sign nit patched at `PROOF.md:104`: `s_y = +2 Im(conj(c_1) c_2)`; `verify.py` exit `0`, AST-clean zero-float).
- **Gate 2 (watch-4):** **PASS** (`#1353`, `notes/novelty-gate2-watch-4.md`, `S2 DOI=7/7` + `OCv2=1/1` + hop-2 `8`, 6 OA citers + near misses `1503.05548` & `1812.09428` scanned clean, 7 registries + `arXiv API` `20` + `13` web queries clean; `watch-4` excl. from G3).
