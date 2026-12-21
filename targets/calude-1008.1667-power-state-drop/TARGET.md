---
source: "Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, \"Finite-State Complexity and the Size of Transducers\", arXiv:1008.1667v1 (DCFS 2010, EPTCS 31, pp. 38–47, doi:10.4204/EPTCS.31.6), §6 Conjecture 6.1 (p. 46 / sh.tex L1130–1138); journal version \"State-Size Hierarchy for Finite-State Complexity\", IJFCS 23(1):37–50, 2012 (doi:10.1142/S0129054112400035), §6 Conjecture 11 (p. 49)"
status: reported
owner: scout-2
started: "2026-12-21T00:48:46Z"
updated: "2026-12-21T01:14:03Z"
identifiers:
  - "arXiv:1008.1667"
  - "doi:10.4204/EPTCS.31.6"
  - "doi:10.1142/S0129054112400035"
---

# `calude-1008.1667-power-state-drop`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/pdf/1008.1667.pdf` (Section 6, p. 46; matching `tools/.arxiv_cache/eprint/1008.1667/sh.tex` L1130–1138) and the author-hosted *IJFCS* 23(1):37–50 (2012) PDF (`statesize_hierarchy.pdf`, Section 6, p. 49, numbered **Conjecture 11**):

> For example, assuming that a minimal description of a string $w$ needs a transducer with at least $m$ states, is it possible that $w^2$ has a minimal description based on a transducer with less than $m$ states? [IJFCS 2012 adds: "We conjecture a negative answer to this question."]
>
> **Conjecture 6.1** [IJFCS 2012: **Conjecture 11**] If $w \in L_{=m}$ ($m \ge 1$), then for any $k \ge 1$, $w^k \notin L_{\le m-1}$.

Here $\mathcal{T}_{DGSM}$ is the class of deterministic sequential transducers $T = (\{1, \dots, n\}, 1, \Delta)$ with $\Delta : Q \times \{0,1\} \to Q \times \{0,1\}^*$, $S_0$ is the standard encoding $\sigma = \mathrm{bin}(i_1)^\ddagger v_1^\diamond \cdots \mathrm{bin}(i_{2n})^\ddagger v_{2n}^\diamond$ (Section 2, pp. 39–40 of `arXiv:1008.1667v1`; p. 40 eq. (1) of *IJFCS* 2012), $||(T_\sigma, p)|| = |\sigma| + |p|$, $C(x) = \min \{|\sigma| + |p| : T_\sigma(p) = x\}$, $L_{\le m}$ is the set of strings having a minimal description with at most $m$ states, and $L_{=m} = L_{\le m} - L_{\le m-1}$ ($L_{\le 0} = \emptyset$).

## Answer

**FALSE (DISPROVED).** In fact, for **every** nonempty string $w \in \{0,1\}^+$ and $k = 2|w|$, **every** minimal description of $w^k$ under $S_0$ uses a $1$-state transducer, so $w^{2|w|} \in L_{=1} = L_{\le 1}$.

Consequently, **every** $m \ge 2$ with $L_{=m} \neq \emptyset$ (infinitely many $m$, by Theorem 4.1 of `arXiv:1008.1667v1` / Theorem 5 of *IJFCS* 2012) yields a counterexample $(w, k) = (w, 2|w|)$ with $w \in L_{=m}$ and $w^k \in L_{=1} \subseteq L_{\le m-1}$. Concretely, taking $w = 0^6 1^6 (01)^{12} \in \{0,1\}^{36}$ (proved analytically to satisfy $w \notin L_{\le 1}$, hence $w \in L_{=m}$ for some $m \ge 2$; `verify.py` also checks $C(w) = 41$ so $m = 2$) and $k = 72$ gives $w^{72} \in L_{=1} \subseteq L_{\le m-1}$.

*(Remark: the exact same proof also holds verbatim under the `i_t mod n` variant of $S_0$ in CDMTCS-374 / *TCS* 2011, and for the fixed exponent $k = 2|w|$ whenever $w \in L_{=m}$ with $m \ge 2$.)*

## Gate 1 Novelty Receipt

Checked `2026-12-21T00:48Z–00:50Z`:
1. **Repo uniqueness:** `ls targets/` shows `calude-2010-encoding-collapse` (Open problem 3, `\label{se-tatta}`), `calude-1008.1667-minimal-desc-state-tie` (Open problem 2, `\label{se-ketta4}`, reported `#621`), `calude-desfontaines-1505.01340-prog-univ-not-almost-decidable`, and `calude-nlin0304019-cantor-randomness-unbounded` — all **disjoint** from Conjecture 6.1 / Conjecture 11.
2. **Local novelty tools:** `tools/novelty_grep.py "L_{=m}" "Conjecture 11" "statesize_hierarchy" "se-ketta4"` -> `0` relevant hits across `260` files; `tools/isitsolved_watch.py query "Calude"` -> `{}`.
3. **Full primary & literature audit (leveraging freshly completed `calude-lit` sweep `2026-12-21T00:10Z` + direct *IJFCS* 2012 PDF check):**
   - Downloaded and read the author-hosted *IJFCS* 23(1):37–50 (2012, `doi:10.1142/S0129054112400035`) PDF (`statesize_hierarchy.pdf`, p. 49): **Conjecture 11** is stated verbatim open (*"If $w \in L_{=m}$ ($m \ge 1$), then for any $k \ge 1$, $w^k \notin L_{\le m-1}$."*), and exact cross-numbering verified (`Proposition 3` p. 42, `Theorem 5` p. 44, `Corollary 6` p. 46, `Conjecture 11` p. 49).
   - Direct citers already cleared across `EPTCS.31.6` (`S2 7/7`, `OCv2 1`, `CR 1`), `IJFCS 2012` (`S2 4/4`, `OCv2 3`, `CR 3`), and companion *TCS* 2011 (`10.1016/j.tcs.2011.06.021`: `S2 31/31`, `OCv2 31`), plus CDMTCS-374, *TAMC* 2014, *Inf. Comput.* 2016, Gallé 2011 thesis, Jordon–Moser (`2009.04821`/`2009.12225`/`2107.05979`), Kozachinskiy–Shen (`1701.09060`), Zenil (`2003.11044`/`1711.01711`), Shen (`2403.01534`), Gill (`2402.13376`), Wyeth–Sturtivant (`2306.14087`), and all 626 CDMTCS reports.
   - `search_web` queries for `"Conjecture 6.1" "Calude" "Salomaa" "Roblot" "w^k"` and `"Conjecture 11" "State-Size Hierarchy" "wk"`: zero prior resolutions found.
4. **Not covered / unread residuals:** Tania K. Roblot's restricted 2011 University of Auckland MSc thesis (`hdl:2292/6513`, abstract read), M. Fowler's 2012 Honours dissertation, F. Coste & T. K. Roblot's 2010 INRIA Rennes TR, M. Minnes's 2012 *BSL* review (`10.1017/s1079898600008982`), paywalled citers listed in `calude-1008.1667-minimal-desc-state-tie`, Queen's TR index (`HTTP 403`), and OpenAlex `/works?filter=cites:` (`HTTP 429` queue IDs `W2131832709`, `W2097880459`, `W2083810917`).

## Files

- `PROOF.md`: Complete, self-contained proof that $w^{2|w|} \in L_{=1}$ for every $w \in \{0,1\}^+$ (pure integer Cauchy/AM-GM inequality), plus both the general refutation via Theorem 4.1 / *IJFCS* 2012 Theorem 5 and the explicit concrete counterexample $w = 0^6 1^6 (01)^{12}$, $k = 72$.
- `verify.py`: Exact-arithmetic, zero-float, zero-division verification script (round-trip `S_0` encoder/decoder, Example 3.1 `352`-bit check, concrete witness $T_2$ for $w$ and $T_1$ for $w^{72}$, analytical table verification for $w \notin L_{\le 1}$, exhaustive factorization DFS verifying $C(w) = 41$ and $w \in L_{=2}$, and integer algebraic check of the universal bound for $|w| = 1\dots 100$ and the concrete $w^{72}$).
