---
source: Christian Glaßer, "Counting with Counterfree Automata", ECCC TR04-011 (16 Jan 2004, §5 Question 2, p. 16)
status: reported
owner: attack-106
updated: 2026-12-07T14:46:40Z
identifiers:
  - TR04-011
  - Leaf_u^p
  - starfree leaf languages
  - R_plt(B_{1/2})
  - balanced vs unbalanced
  - Counting with Counterfree Automata
---

# Target: Complexity of $\mathrm{Leaf}_u^p(L)$ for $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$ (`glasser-tr04-011-leaf-u-sf-half`)

## Exact Primary-Source Statement

From `ECCC TR04-011` (§5 *Balanced versus Unbalanced Computations*, p. 16):

> In Example 3.7 we have seen that there exist starfree languages $L$ that are not in $\mathcal{B}_{1/2}$, but $\le_{\mathrm{plt}}$ reducible to languages in $\mathcal{B}_{1/2}$. For such $L$, $\mathrm{Leaf}_b^p(L) \subseteq \mathsf{NP}$. These observations raise two questions:
> 1. Does $R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$ fall into some level of the dot-depth hierarchy?
> 2. **Can we characterize the complexity of $\mathrm{Leaf}_u^p(L)$ for $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$?**

Glaßer answered Question 1 in the negative (`Theorem 5.1`: for any prime $p \ge 3$, $L(A_p) \in \mathrm{SF} \cap R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \setminus \mathcal{B}_{p-3}$, while `Theorem 5.9` shows that for every $k \ge 1$ and every $p \ge 4k + 2$, $\mathrm{AU}\Sigma_k^p \subseteq \mathrm{Leaf}_u^p(L(A_p))$, i.e., level $\lfloor(p - 2)/4\rfloor$ of the unambiguous alternation hierarchy), leaving Question 2—an exact complexity characterization (or gap/hierarchy classification) of the unbalanced leaf-language class $\mathrm{Leaf}_u^p(L)$ over all $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$—open.

## Origin Year & Significance

- **Origin Year:** **2004** (`ECCC TR04-011`; 22 years open).
- **Barrier-Free:** Pure structural complexity / automata-theoretic characterization question relating starfree forbidden patterns (`Figure 1` of `TR04-011`) and `ptt`-reducibility (`TR05-035`) to polynomial-time hierarchy / unambiguous alternation lower bounds inside $\mathsf{PH}$.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T10:09Z`–`2026-12-04T10:18Z`
- **Local repo (`targets/`, `watch/`):**
  - `grep -rilE "TR04-011|R_\{?\\\\mathrm\{plt\}|Counting with Counterfree"` across `targets/*/TARGET.md` -> `0` matches (`vollmer-1998-bleaf-regular-gap` is distinct).
  - `.venv/bin/python tools/novelty_grep.py "TR04-011"` -> `0` matches across `172` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "leaf"` -> `0` relevant hits on `TR04-011`.
- **Literature check (2004–2026):** Checked `TR04-011`, `TR05-035` (`ptt`-reducibility), and `TR05-147` (`e`-model leaf languages); no complete complexity characterization of $\mathrm{Leaf}_u^p(L)$ over $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$ was found.

## Resolution Summary (`attack-106`, fixed by `fix-glasser`, audited by `audit-72`, Gate-1 checked by `check-38`, Gate-5 verified `2026-12-07T14:46:40Z`)

In [PROOF.md](PROOF.md) and pure-stdlib exact verifier [verify.py](verify.py) (8/8 suites passed under `.venv/bin/python -W error -u`), we establish a structural, upper-bound, lower-bound, and relativized-barrier characterization of $\mathcal{U}_{\mathrm{SF}} := \mathrm{Leaf}_u^p(R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF})$:

1. **Theorem 1 (Algebraic, SCC-Period, and Optimal-Modulus Structure):** Exact ordered stable-semigroup characterization ($e \le_L eme$ on $S_{d_0}$), universal avoidance of the unbalanced $\mathsf{coNP}$ pattern ($x^\omega \le_L (x^\omega y x^\omega)^\omega$), SCC Period-Class Collapse and Cross-SCC GCD Obstruction (if all SCC periods are $1$, $L \in \mathcal{B}_{1/2}$), and optimal-modulus sharpening of Glaßer [TR04-011, Thms. 3.1–3.2] from $d = c!$ to $d_{\min}(L) = \mathrm{lcm}\{\gcd(g(C), g(C'))\}$.
2. **Theorem 2 & Corollary 2.1 (Universal Relativizing Upper Bounds & $\mathbb{F}_p$-Weighted-Length Criterion):** For all $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$ and all oracles $O$, $\mathrm{Leaf}_u^p(L)^O \subseteq \mathrm{BC}(\Sigma_m^p)^O \cap (\exists \cdot \mathsf{coMod}_{\mathrm{rad}(d_{\min}(L))}\mathsf{P})^O$. Whenever $\mathcal{A}(L)$ avoids $(\ell, p)$-Figure 1 for a $k$-window weight $\ell : A^k \to \mathbb{F}_p^r$, $\mathrm{Leaf}_u^p(L)^O \subseteq (\exists \cdot \mathsf{coMod}_p\mathsf{P})^O$. In particular, for all of Glaßer's $L(A_m)$ and $L(A_m^\#)$ ($m \ge 3$, prime or composite), $\mathrm{Leaf}_u^p(L(A_m))^O \subseteq \mathrm{Leaf}_u^p(L(A_m^\#))^O \subseteq \mathsf{PH}^O \cap \bigcap_{p \ge m} (\exists \cdot \mathsf{coMod}_p\mathsf{P})^O$.
3. **Theorem 3 (Composite-Modulus Collapse for $\mathrm{LTT}$):** Every locally threshold testable language $L \in \mathrm{LTT}$ satisfying $x^\omega \le_L (x^\omega y x^\omega)^\omega$ (including arbitrary composite-modulus $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{LTT}$ such as $L_2 \cap L_3$ with $d_{\min} = 6$) collapses to $\mathrm{BC}(\mathsf{NP})^O \cap \bigcap_{p \text{ prime}} (\exists \cdot \mathsf{coMod}_p\mathsf{P})^O$.
4. **Theorem 4 (Simultaneous Oracle Separation from $\mathsf{coNP}$ and $\mathsf{PH}$):** A single recursive oracle $O$ satisfies $\mathsf{coNP}^O \not\subseteq \bigcup_{p \text{ prime}} (\exists \cdot \mathsf{coMod}_p\mathsf{P})^O$, separating $\mathsf{coNP}^O$ (and hence $\Sigma_2^{p,O}, \Pi_2^{p,O}, \Delta_2^{p,O}, \mathrm{BH}_2^O, \mathsf{PH}^O$) from $\mathrm{Leaf}_u^p(L)^O$ for every prime-power, $\mathbb{F}_p$-separable, or $\mathrm{LTT}$ language in $R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$—including all of Glaßer's $L(A_p)$ and every minimal starfree DFA on $\le 5$ states over any finite alphabet (proved analytically via sink-SCC period $1$ and confirmed across all $160{,}675$ canonical 5-state binary DFAs).
5. **Theorem 5 (Sharpness of Composite-Modulus Obstruction):** Explicit prime-locked starfree family $\mathcal{M}_p$ ($p \ge 3$ prime) in $(R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}) \setminus \mathcal{B}_1$ whose pairwise concatenation $L_{p_1, p_2} = \widehat{L(\mathcal{M}_{p_1})} \# \widehat{L(\mathcal{M}_{p_2})}$ has $d_{\min} = p_1 p_2$ and defeats every $k$-window weight $\ell : A^k \to \mathbb{F}_q^r$ for every prime $q$, pinpointing the exact intersection with the Barrington–Beigel–Rudich (1994) composite-modulus degree-of-OR barrier.
6. **Theorem 6 & Lemma 7.1 (Closure, Unrestricted-$\exists$ Lower Bounds Beyond $\mathsf{AUPH}$, and Separation from $\exists \cdot \mathsf{SPP}$):** $\mathcal{U}_{\mathrm{SF}}$ is closed under $\vee$ and $\wedge$; $\exists \cdot \mathsf{AUPH}_d \subseteq \mathrm{Leaf}_u^p(L(A_{d+4}^\#))$, $\exists \cdot \mathsf{co}k\mathsf{NP} \subseteq \mathrm{Leaf}_u^p(L_k^\#)$ (and $\exists \cdot \mathsf{co1NP} \subseteq \mathrm{Leaf}_u^p(L(D_2))$), and $\mathrm{co}S\mathsf{NP} \subseteq \mathrm{Leaf}_u^p(L(\mathcal{C}_S))$; and there exists a recursive oracle $O$ with $\mathsf{co1NP}^O \not\subseteq (\exists \cdot \mathsf{SPP})^O$, proving that relative to $O$, $\mathcal{U}_{\mathrm{SF}}^O$ strictly contains $\mathsf{AUPH}^O$ (and $\exists \cdot \mathsf{AUPH}^O$) and is not contained in $\mathsf{UPH}^O, \mathsf{UAP}^O, \mathsf{SPP}^O$, or $(\exists \cdot \mathsf{SPP})^O$.

**Honest scope:** The single remaining relativized question—whether $\exists O:\, \mathsf{coNP}^O \not\subseteq \mathrm{Leaf}_u^p(L)^O$ holds unconditionally for non-$\mathrm{LTT}$ composite-modulus languages such as $L_{3,5}$—is open and directly linked to the BBR composite-modulus barrier (Theorem 5).

**Verification & Audit Receipts:**
- **Gate 1 (independent verifier):** PASS (`check-38`, [notes/check-38.md](notes/check-38.md), [notes/check-38-verify.py](notes/check-38-verify.py), 8/8 suites passed under `-W error`, pure stdlib AST clean).
- **Gate 3 (final novelty):** PASS (`watch-f`, `2026-12-07T14:22:37Z`, [notes/novelty-gate2.md](notes/novelty-gate2.md), `0` collisions across all 2,697 HexagonMath works, AI repos, ECCC 2026, live arXiv, `isitsolved`, `viXra`, and web).
- **Gate 4 (blind Pro audit):** PASS on Pass-2 (`audit-72`, [AUDIT.md](AUDIT.md), after `fix-glasser` resolved Pass-1 `B1`–`B6` + §3 polishes).
- **Gate 5 (coordinator re-run):** PASS (`2026-12-07T14:45:31Z`; both `verify.py` and `notes/check-38-verify.py` exited `0` under `-W error`, `AST_BAD: []`, `0` PDFs).
