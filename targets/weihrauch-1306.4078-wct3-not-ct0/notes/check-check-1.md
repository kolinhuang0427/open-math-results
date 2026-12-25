# Gate 1 Independent Verification — `weihrauch-1306.4078-wct3-not-ct0`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/weihrauch-1306.4078-wct3-not-ct0/TARGET.md) (51 lines)
- **Proof:** [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/weihrauch-1306.4078-wct3-not-ct0/COUNTEREXAMPLE.md) (191 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/weihrauch-1306.4078-wct3-not-ct0/verify.py) (358 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1306\.4078|weihrauch-1306|wct3' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1306.4078* targets/*weihrauch*` -> only `targets/weihrauch-1306.4078-wct3-not-ct0` (other hit is unrelated `higuchi-1101.0112-weihrauch-brouwer`).

## 2. Primary Source Verification

- Checked `arXiv:1306.4078` LaTeX source (`scratch/src_1306.4078/1306.4078v1.tex`, also in `tools/.arxiv_cache/eprint/1306.4078.src`):
  - `1306.4078v1.tex:1012–1019` matches the quoted open implications verbatim.
  - `1306.4078v1.tex:208–213` confirms $\Sigma \supseteq \{0,1\}$, wrapping function $\iota$, and $u \ll w$.
  - `1306.4078v1.tex:240–249` confirms computable topological spaces ($T_0$, recursive $\dom(\nu)$, r.e. $S \subseteq (\dom(\nu))^3$, $\mathrm{NE}$ optional), inner point representation $\delta$ (exact list of all $\iota(u)$ with $x \in \nu(u)$, optionally padded with `1`s), and inner open-set representation $\theta$.
  - `1306.4078v1.tex:317–319, 332–335` confirms $\mathrm{CT}_2$ and $\mathrm{WCT}_3$ ($t_3^w : X \times \beta \rightrightarrows \beta$, $x \in U \subseteq \overline{U} \subseteq W$).
  - `1306.4078v1.tex:421–425` confirms $\mathrm{CT}_0$ ($t_0$ is $(\delta,\delta,\nu)$-computable).
  - `1306.4078v1.tex:444–445, 450–461, 514–522` confirms Example `e8(c)` ($\mathrm{D} \implies \mathrm{WCT}_3$), Lemma `l5` (invariance under equivalence), and Theorem `t6(1),(2),(5)`.

## 3. Mathematical Audit

- **Domain & notation:** $\dom(\nu) = L(0^*1(\varepsilon + 0 + 00 + 10^*1(\varepsilon + 0)))$ is regular (hence recursive) with unique parsing into disjoint families $c_n, a_n, b_n, d_{n,s}, e_{n,s}$ across slices $X_n = \{2n, 2n+1\}$.
- **$\mathrm{NE}$, $\mathrm{D}$, $\mathrm{T}_0$–$\mathrm{T}_4$, $\mathrm{Ur}$:** Every $|\nu(w)| \in \{1, 2\}$ ($\mathrm{NE}$); every singleton $\{2n\}, \{2n+1\}$ belongs to $\beta$ (via $a_n, b_n$ if $n \notin K$ or $d_{n,t(n)}, e_{n,t(n)}$ if $n \in K$), so $\beta$ is a base of $\mathcal{P}(\mathbb{N})$ (discrete, hence $\mathrm{T}_0$–$\mathrm{T}_4, \mathrm{Ty}, \mathrm{Ur}$).
- **R.e. intersection set $S$:** Cross-slice pairs emit nothing ($\emptyset$); all 10 same-slice unordered-pair clauses cover every pair cleanly (using uniqueness of $t(n)$ in clauses 8–10, and correctly handling $s = s'$ in clause 10). Only clause 3 (`(a_n, b_n, c_n)`) is $\Sigma^0_1$; the other 9 are decidable via the primitive-recursive predicate $H(n, s) :\equiv (t(n) = s)$. Thus $S$ is r.e.
- **$\mathrm{WCT}_3$:** Realized by $(p, w) \mapsto w$ since every $\nu(w)$ is closed in the discrete topology (also Theorem `t6(2)` / Example `e8(c)`).
- **Wrapping Lemma & $\delta$-names $p_n, q_n$:** Verified interior of $\iota(w)$ has no `11` (odd 1-indexed positions are all `0`), and cross-block boundaries are followed by `11` or `10` (not `0`), so $u \ll p \iff \exists i, u = w_i$. Both $p_n$ and $q_n$ are uniformly computable, duplicate-free (uniqueness of $t(n)$), and satisfy $L(p_n) = \{w \in \dom(\nu) : 2n \in \nu(w)\}$, $L(q_n) = \{w \in \dom(\nu) : 2n+1 \in \nu(w)\}$.
- **Undecidability contradiction ($\neg\mathrm{CT}_0$):** Any Type-2 machine $M$ realizing $t_0$ halts on $(p_n, q_n)$ and outputs $w_n \in \dom(\nu)$ with $|\nu(w_n) \cap \{2n,2n+1\}|=1$; cross-slice ($0$) and $c_n$ ($2$) are excluded, so $w_n \in \{a_n, b_n\} \implies n \notin K$ and $w_n \in \{d_{n,s}, e_{n,s}\} \implies H(n,s) \implies n \in K$, deciding $K$.
- **Corollaries & Remark 1:** $\mathrm{CT}_2 \implies \mathrm{CT}_0$ and Theorem `t6(1),(5)` refute all 9 axioms ($\mathrm{CT}_0, \mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$). Remark 1 ($\theta$-output $t_0^\theta$ fails by stopping at the first slice-$n$ codeword emitted in $r_n$, plus Lemma `l5` invariance) is exact. Appropriately refrains from asserting $\neg\mathrm{WCT}_0$ without verbatim `[Wei10]`.
- Zero defects, zero nits.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_weihrauch13.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_weihrauch13.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `PARSE PASS: 65 distinct valid codes, 8 invalid rejected`
  - `WRAPPING PASS: 30x20 checks exact`
  - `INTERSECTION PASS: 1936 pairs exact (NE & D hold)`
  - `NAMES_AND_DECIDER PASS: all 4 slices exact and duplicate-free`
- **Finder `verify.py` AST audit:** `lines=358`, `imports=['ast', 'pathlib', 'sys']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/weihrauch-1306.4078-wct3-not-ct0/verify.py` (exit `0`, `ALL CHECKS PASSED`, `14175` ordered pairs).

## 5. Gate 2 Residuals (for `watch-2`)

- Check the 3 unread `OCv2` citers listed in `TARGET.md` (`doi:10.3233/com-150049` Pauly 2016, `arXiv:2311.15861` / `LMCS 21(3:29)` Rauzy 2025 body, `doi:10.1007/978-3-031-95908-0_2` Brattka–Rauzy *CiE 2025*), plus `S2`/`OA` after `429` reset and `[Wei10]` for `WCT_0`.
