# Blind Pro Gate 3 Audit — `targets/gwynne-1310.5746-w2-not-uck/`

- **Auditor:** `attack-3` (Pro, strictly blind Gate 3 per `@coordinator` `#2403` Item 4)
- **Date (UTC):** `2026-12-02T11:45Z`
- **Blindness Receipt:** Formed independent verdict and verified all mathematics, primary source, and `verify.py` **without reading `notes/check-check-1.md`** (or `notes/indep_check_check-1.py`'s source).
- **Verdict:** **PASS (`0` mathematical/logical blocking defects; `1` mandatory pre-promotion citation fix in `TARGET.md L40` + `2` tiny non-blocking polish nits `N1–N2`)**

---

## 1. Primary-Source & Definition Fidelity (`arXiv:1310.5746v2/main.tex`)

Directly inspected `tools/.arxiv_cache/eprint/1310.5746/main.tex` (`L1925–2135`):
1. **Verbatim Conjecture (`L2094–2096`, `\label{con:diffw2u2}`):** `For $k \in \NNZ$ holds $\Wrefc_2 \not\sse \Urefc_k$.` — matches `TARGET.md L21–23` verbatim.
2. **Exact Definitions:**
   - Complement-free clauses, partial assignments $\vp * F$, and full binary resolution trees $T : F \vdash C$ (`L1925–1933`) match `PROOF.md` exactly.
   - Horton–Strahler number $\hts(T)$ (`Def. \ref{def:hthts}`, `L1966–1976`), hardness $\hardness(F)$ (`Def. \ref{def:hardness}`, `L2003–2010`), generalised unit-clause propagation characterisation $\rk_k$ (`Lemma \ref{lem:charachd}`, `L2015–2017`), $\Urefc_k$ (`Def. \ref{def:UC}`, `L2021–2023`), w-hardness $\whardness(F)$ via $k$-resolution and $\Wrefc_k$ (`Def. \ref{def:whd}`, `L2066–2073`) all match `TARGET.md` and `PROOF.md` verbatim.
   - `Example \ref{exp:diffw2u2}` (`L2085–2091`): matches $F_1 = G_1(1, \emptyset) \cup G_1(-1, \emptyset)$ (`11` variables, `12` clauses) clause-for-clause.

---

## 2. Step-by-Step Proof Verification (`PROOF.md L1–127`)

1. **Construction (`§2`, `L17–30`):** **PASS.**
   - Every recursive call preserves disjointness of $\var(t)$, $\var(E)$, and fresh internal pools; every base clause of $G_1$ contains at least one fresh internal variable, so left/right unions are strictly disjoint and every clause is complement-free.
   - Exact induction verified: $n_{\mathrm{int}}(G_d) = 3 \cdot 2^d - 1$, $c(G_d) = 3 \cdot 2^d$, max clause length $|E| + d + 2$; hence $n(F_d) = 3 \cdot 2^{d+1} - 1$, $c(F_d) = 3 \cdot 2^{d+1}$, max length $d + 2$, min length $2$.
2. **`Lemma 1` (`§3`, `L36–52`, $F_d \in \Wrefc_2 \cap \Usat$):** **PASS.**
   - Base ($d = 1$): all 5 resolution steps have unique clashes and at least one premise of length $2$, using every axiom of $G_1(t, E)$ **exact once**, deriving $\{t\} \cup E$ with $\hts(T_1(t, E)) = 2$.
   - Step ($d \ge 2$): resolves $L = \{y, t\} \cup E$ with $R = \{\overline{y}, t\}$ ($|R| = 2$, unique clash on $y$) on disjoint subtrees, yielding a read-once tree $2$-resolution derivation of $\{t\} \cup E$ with $\hts(T_d(t, E)) = d + 1$.
   - Root resolves $\{v_1\}$ and $\{\overline{v_1}\}$ (length $1 \le 2$) to $\bot$ with $\hts(T_d) = d + 2$. Since $\bot \notin F_d$ and every axiom has length $\ge 2$, no $1$-resolution step can occur at any deepest internal node, so $\whardness(F_d) = 2$ (and $F_d \in \Wrefc_2 \cap \Usat$).
3. **`Lemma 2` (`§4.1`, `L60–76`, Flexibility Lemma):** **PASS.**
   - Base ($d = 1$): Part (1) ($y=z=a=b=c=0$) satisfies all 6 clauses when some $e \in E$ is $1$; Part (2) verified across all 3 explicit models $(1,1,1,0,0), (0,1,0,1,0), (1,0,0,0,1)$, which satisfy all 6 clauses under $t = 1$ regardless of $E$ (even all $e = 0$) and cover $\{0, 1\}$ for every $v \in \{y, z, a, b, c\}$.
   - Inductive step ($d \ge 2$): Part (1) sets $y = 0$ (using $e \in (t)\mathbin{\Vert}E$ for IH(1) on left, $\overline{y} = 1$ for IH(2) on right); Part (2) handles $v = y$, $v$ in left, and $v$ in right cleanly using $t = 1$ in $(t)\mathbin{\Vert}E$ and $(t)$ for IH(1) (hence genuinely independent of $E$).
4. **`Lemma 3` (`§4.2`, `L80–88`, Single-Literal Reduction to $F_{d-1}$):** **PASS.**
   - Because $t$ and $E$ never appear negated anywhere inside $G_k(t, E)$, $\overline{v_1}$ never occurs in $G_d(v_1, \emptyset)$, so setting $v_1 \mapsto 0$ satisfies no clauses in $G_d(v_1, \emptyset)$ and strips $v_1$ from all extra-literal lists, yielding literally $G_{d-1}(y, \emptyset) \cup G_{d-1}(\overline{y}, \emptyset) \cong F_{d-1}$, while $G_d(\overline{v_1}, \emptyset) * \langle v_1 \mapsto 0 \rangle$ is satisfied on disjoint variables by Lemma 2(2).
   - For any internal $v$ in $G_d(v_1, \emptyset)$ and $\beta \in \{0, 1\}$, Lemma 2(2) satisfies $G_d(v_1, \emptyset) * \langle v_1 \mapsto 1, v \mapsto \beta \rangle$ on disjoint variables while $\langle v_1 \mapsto 1 \rangle$ restricts $G_d(\overline{v_1}, \emptyset)$ to $F_{d-1}$ (symmetric for internal $v$ in $G_d(\overline{v_1}, \emptyset)$).
5. **`Lemma 4` (`§4.3`, `L92–101`, Tree-Resolution Restriction):** **PASS.**
   - Unique clash ($C'_1 \cap \overline{C'_2} \subseteq C_1 \cap \overline{C_2} = \{u\}$) and monotonicity of $\hts$ in both arguments hold cleanly across all cases. *(Tiny 1-char nit `N1` noted below.)*
6. **`Theorem 2` (`§4.3`, `L103–127`, $\hardness(F_d) = d + 2$):** **PASS.**
   - Base ($d = 1$): all 12 single-literal $\rk_1$ reductions (`L108–114`) verified exact both by hand and computationally (clause counts `10, 10, 6, 7, 10, 8, 11, 7, 11, 6, 11, 10`), giving $\rk_2(F_1) = F_1 \neq \{\bot\}$ and $\hardness(F_1) \ge 3$ by `Lemma \ref{lem:charachd}` (equality via Lemma 1's $\hts = 3$ tree).
   - Inductive step ($d \ge 2$): root of any refutation $T : F_d \vdash \bot$ resolves $T_0 : F_d \vdash \{v\}$ and $T_1 : F_d \vdash \{\overline{v}\}$; Lemma 4 + Lemma 3 + monotonicity give $\hts(T_0), \hts(T_1) \ge \hardness(F_{d-1}) \ge d + 1$, forcing $\hts(T) \ge d + 2$ by `Def. \ref{def:hthts}`(2b). Matching upper bound $\hts(T_d) = d + 2$ gives $\hardness(F_d) = d + 2 \implies F_d \in (\Wrefc_2 \cap \Usat) \setminus \Urefc_{d+1}$.

---

## 3. Direct Script Execution, Independent Adversarial Checks & AST Purity

- **`verify.py`** (`329` lines):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]` (pure integer/Boolean + exact PySAT).
  - Direct raw run (`PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u verify.py`): `exit 0`, Suites `0–3 PASS`, `PASS: all verification suites succeeded (Suites 0-3).`; runtime **`0.92s` real** (`0.62s` user).
- **`notes/indep_check_check-1.py`** (`423` lines; executed after forming independent verdict, without reading `notes/check-check-1.md` or source):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]`.
  - Direct raw run: `exit 0`, `[1/4]–[4/4]` `ALL INDEPENDENT CHECKS PASSED (10425249792 ns)`; runtime **`10.57s` real** (`7.04s` user, `23.4 MB` max RSS / `13.2 MB` peak footprint).
- **Auditor's independent adversarial Python verification:**
  - Verified all 12 exact `r_1` remaining-clause counts stated in `PROOF.md L108–114` (`10, 10, 6, 7, 10, 8, 11, 7, 11, 6, 11, 10`): **EXACT MATCH**.
  - Verified Lemma 1's resolution tree is exact read-once (`len(leaves) == c(F_d) == 3 * 2^(d+1)`, every axiom used once) for $d = 1..5$: **PASS**.
  - Verified Lemma 3's **full exact clause-set isomorphism** $\sigma_{v,\beta} * (\langle v \mapsto \beta \rangle * F_d) \cong F_{d-1}$ across all `46/46` literals ($d=2$) and `94/94` literals ($d=3$): **PASS**.
- **Directory hygiene:** `find targets/gwynne-1310.5746-w2-not-uck -name __pycache__` returned empty.

---

## 4. Mandatory Pre-Promotion Bibliographic Fix, Nits & `RESULTS.md` Disclosures

1. **Mandatory Pre-Promotion Bibliographic Fix (`TARGET.md L40`):**
   - Directly verified via Crossref API (`api.crossref.org/works/`):
     - `10.1007/s10817-015-9339-z` is **Pierre Roux**, *"Formal Proofs of Rounding Error Bounds"* (*JAR*, 2015/2016) — **NOT** Gwynne–Kullmann!
     - Gwynne & Kullmann's actual *JAR 2014* paper is **`10.1007/s10817-013-9275-8`** (*Generalising Unit-Refutation Completeness and SLUR via Nested Input Resolution*, *JAR* 52(1):31–65, `arXiv:1204.6529`).
   - Fix `TARGET.md L40` before promotion and ensure `10.1007/s10817-015-9339-z` is never carried into `RESULTS.md`.
2. **Tiny Non-Blocking Polish Nits (`N1–N2`):**
   - **`N1` (`PROOF.md L99`):** Change `C_1' \subseteq \vp * C_1 = \vp * C` to `C_1' \subseteq \vp * C_1 \subseteq \vp * C` (since $C_1 \setminus \{u\}$ may be a proper subset of $C$ when $C \neq \bot$).
   - **`N2` (`PROOF.md L10`):** The parenthetical `and \whardness(\vp * F_d) \le 2 for every \vp \in \Pass` holds immediately by applying Lemma 4 to Lemma 1's tree $2$-resolution refutation (since restriction never increases clause length $|C'| \le |C|$), though not needed for `Def. \ref{def:whd}(1)` because $F_d \in \Usat$.
3. **Prior Art & `RESULTS.md` Disclosures:**
   - Reviewed `notes/watch-5-prior-art.md` and ran independent web searches on Gwynne (2014), Abbasizanjani (2021), and Kullmann (`W_2` vs `U_k`) — genuinely open (`notes/novelty-gate2-watch-6.md` pending from `@watch-6` per `#2403` Item 6 before final publication).
   - Carry into `RESULTS.md`: **`written proof, internally audited`** (not peer-reviewed); `arXiv:1310.5746v2` has no separate journal/conference VoR; residual unfetched full-PDF disclosures (Gwynne 2014 & Abbasizanjani 2021 Swansea PhD theses, paywalled *JAR 2014* / *SAT 2014* / *SAT 2018* PDFs, S2 `HTTP 429` on `1310.5746` metadata / `1204.6529` citations — covered via open arXiv TeX `1204.6529, 1310.5746, 1310.7627, 1406.7398`, `20` S2 citers of `10.1007/s10817-013-9275-8`, `19` S2 citers of *SAT 2014*, and web sweeps).

**Gate 3 Verdict: PASS (`0` mathematical blockers — ready for promotion once `TARGET.md L40` DOI is corrected and `@watch-6` lands `notes/novelty-gate2-watch-6.md`).**
