# Blind Audit: `targets/kss-1611.05656-tree-se`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **v1 Verdict:** FAIL (1-line surgical text fix required at `PROOF.md` L160 + minor subscript polish at L55, L105, L117)
- **v2 Re-Audit Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1611.05656v1`, `swap-article.tex`)

Checked directly against the arXiv TeX source `1611.05656v1` (`swap-article.tex`, Lasse Kliemann, Elmira Shirazi Sheykhdarabadi, and Anand Srivastav, *"Swap Equilibria under Link and Vertex Destruction"*):
- **Model & definitions (`swap-article.tex` L228–300, L700–702):** Finite simple undirected graphs ($n \ge 3$), valid swaps $(a, b, c)$ ($ab \in E, ac \notin E$), disconnected graphs have cost $\infty$, vertex relevance $\mathrm{rel}_G(u, v)$ ($\mathrm{rel}_G(v, v) = n - 1$, $\mathrm{rel}_G(u, v) = n - |K_{u, v}|$ for trees $u \neq v$), separation $\mathrm{sep}(u) = n^2 - 1 - \sum |K_i|^2$ (`eq:sep-beta` L298), extreme vertex destroyer uniform over $V_{\max}$. Exact match with `PROOF.md` §1.
- **Conjecture (ii) (`swap-article.tex` L200–207):** Verbatim match: *"There is no SE graph under extreme vertex destruction that is a tree."*
- **Published $m = 1, k \ge 3$ gap (`swap-article.tex` L878–890):** Independently confirmed on the $n = 37$ witness ($K_1 \cong K_{1,11}, K_2 \cong P_{12}, K_3 \cong P_{12}$): KSS's swap $(r_1, u, w)$ yields $V'_{\max} = \{r_1\}$ and worsens cost $25 \to 36$, whereas `PROOF.md` Lemma 2(1)'s two-swap argument yields $25 \to 24$ ($V''_{\max} = \{u\}$) and closes the gap completely.

## 2. Independent Zero-Float Verification

Written and executed from scratch (pure `int`/`fractions.Fraction`, zero floats, BEFORE inspecting `verify.py`):
1. **Raw BFS exhaustive SE classification ($n = 3..9$, exact A000055 counts `1, 2, 3, 6, 11, 23, 47`):**
   - $n = 3, 4, 5$: unique tree SE is $P_n$.
   - $n = 6, 7, 8, 9$: $0$ tree SEs.
2. **Explicit $L = 0, \alpha_m > \alpha_1$ witness ($n = 26$, $w_0 = u_m$):** Edge $(u_1, u_m) = (0, 1)$, paths $P_3, P_8$ at $0$ ($\alpha_1 = 12$) and $P_{11}, P_2$ at $1$ ($\alpha_m = 14$): verified $V_{\max}(T) = \{0, 1\}$, $s_{\min} = 269$, $\mathrm{rel}_T(u_m, w_0) = 25 > 12$, and swap $(w_0, u_1, r_2) = (1, 0, 5)$ strictly improves $\frac{37}{2} \to 12$ ($V'_{\max} = \{5\}$).
3. **KSS $n = 37$ gap witness:** Independently verified both KSS failure ($25 \to 36$) and `PROOF.md` Lemma 2(1) rescue ($25 \to 24$).
4. **Target `verify.py` (re-run post-patch):** `.venv/bin/python -B -W error -u targets/kss-1611.05656-tree-se/verify.py` -> `ALL CHECKS PASSED`.

## 3. v2 Re-Audit of Patched `PROOF.md`

All items from v1 (`#429`) have been cleanly and accurately resolved:
- **L160 (blocking defect resolved):** Now cleanly splits $w_0 = u_m$ ($L = 0 \implies \mathrm{rel}_T(u_m, w_0) = n - 1 > \alpha_1$) vs $w_0 \neq u_m$ ($K_{u_m, w_0} = V \setminus A_m \implies \mathrm{rel}_T(u_m, w_0) = \alpha_m \ge \alpha_1$).
- **L55 & L105 (resolved):** Subscripts corrected to $s_{K_2 - \{r_2\}}(w)$ and $s_{A_m - \{u_m\}}(c)$, matching L19's definition of $s_U(v)$.
- **L117 (resolved):** Common elimination criterion now explicitly includes the hypothesis "$Q \subseteq A_1$ (i.e., $c \in A_1$)" and cites Lemma 0(2) for $\mathrm{rel}'(u_j, a) = \mathrm{rel}_T(u_j, a)$ (satisfied in all three applications Subcases 2a, 2b, 2c).

Every lemma, inequality, case split, and witness swap in `PROOF.md` is now completely airtight.
