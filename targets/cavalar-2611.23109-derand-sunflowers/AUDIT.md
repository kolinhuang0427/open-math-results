# Blind Adversarial Pro Audit — `targets/cavalar-2611.23109-derand-sunflowers/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read ONLY `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-2.md`, `notes/check-check-2.py`, and primary arXiv cache `tools/.arxiv_cache/{abs/2611.23109.html,eprint/2611.23109/{writeup.tex,notation.sty,writeup.bbl}}`; `verify.py` was **hashed only** and never read; no non-checker scratch notes were read).
- **Date:** 2026-11-28 UTC
- **Final Verdict (Pass 2):** **PASS**
- **Charter Label:** `written proof, internally audited`
- **Target:** Bruno Cavalar, Théo Borém Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, and Amir Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds*, `arXiv:2611.23109v1` [`cs.CC`, `math.CO`] / `ECCC TR26-220` (submitted `17 Nov 2026`, full version of FOCS 2026 paper), **Section 1.3** (*Conclusions and Open Problems*, `writeup.tex` L656–740), **Question 3** (`L719–724`; Question 1 at `L668–680` honestly scoped open).
- **Resolution:** Complete affirmative resolution of **Question 3** in both aspects:
  1. **Theorem 1:** Explicit uniform $N$-variate ($N = 2n$) monotone multilinear polynomials $P_n = P_{G_n}$ on explicit $(8, 1/28)$-balanced-edge-expanders $G_n$ (Lemma 7, Margulis–Gabber–Galil $H_r$ padded to all $n \ge 400$) computable by uniform depth-3 ($\Sigma\Pi\Sigma$) arithmetic circuits of size $O(N^3)$ with a single negation gate (Lemma 1), yet satisfying $S^+(P_n^k) \ge \frac{1}{2}\exp(\frac{1}{1792}\lfloor \frac{n}{7168}\rfloor) = 2^{\Omega(N)}$ simultaneously for **every** $k \ge 1$ (Lemmas 2–6).
  2. **Theorem 2:** Constant-degree $d \ge d_0 = 25{,}690{,}112$ explicit uniform $m$-variate depth-3 ($\Sigma\Pi\Sigma$, size $O(d^2 m (\log_2(m/d))^2)$, single negation) monotone polynomials $Q_{d, m}$ with $S^+(Q_{d, m}^k) \ge \frac{1}{4}(m/d)^{c_0 d} = (m/d)^{\Omega(d)}$ ($c_0 > 10^{-7}$) for all $k \ge 1$.
  3. **Propositions 1–2 (Genuinely Non-Boolean & Beyond-Polytope):** $f_{P_n}$ has an explicit linear-size monotone Boolean circuit ($\le 2n + 6|E(G_n)| \le 26n = 13N$), and $\mathrm{Newt}(P_n)$ has an explicit quadratic-size LP extended formulation ($\le 20n^2 + 6n = O(N^2)$), proving the Balanced Block-Support + Power-Diagonal $\mathrm{UDISJ}^{\ne 1}$ method strictly transcends both monotone Boolean support reductions and Newton-polytope extension complexity.
  4. **Theorem 3 (Complementary Polyhedral Radical Criterion):** Exact tropical/flow LP duality yields $S^+(P^k) \ge \frac{1}{2}\mathrm{xc}(\mathrm{Newt}(P))$ (more sharply $\mathrm{xc}(\mathrm{Newt}(P)) \le 2s_+ + s_\times$) for every nonzero monotone polynomial $P$ and every $k \ge 1$, giving $2^{\Omega(n)}$ radical lower bounds in $\mathbf{VNP}$ via [GJW18] stable-set polytopes.

---

## 1. Audited Artifact Fingerprints (Pass 2 — Current Passing State)

```text
40bb879bbe28826b0214d335fb96acb4  targets/cavalar-2611.23109-derand-sunflowers/TARGET.md
1d4830ae2c4d1ffe04ea93265ad53605  targets/cavalar-2611.23109-derand-sunflowers/PROOF.md
afb43ddc434440c145f2accc7b7468cd  targets/cavalar-2611.23109-derand-sunflowers/verify.py  # hashed only (unread)
c5cbf209d8c2fdd217922a8f9984b449  targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.md
8262ceb023def3583837841ab80cd5a5  targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py
```

*(Pass-1 baseline fingerprints prior to surgical fixes: `TARGET.md` `68d3ef0dc1989c4cdb13f85e1dd5e8c3`, `PROOF.md` `151c5eccaaa31ae28a11436f0f84a8a5`, `verify.py` `afb43ddc434440c145f2accc7b7468cd`, `check-check-2.md` `1c28f38d4ba58171879af9805cbbc33e`, `check-check-2.py` `275c29fd20510b96ad317c699346b7f0`.)*

---

## 2. Pass-2 Delta Verification (All Pass-1 Items Resolved, Zero Regressions)

1. **Blocking Defect 1 RESOLVED — Compiled Section Numbering (`TARGET.md` L3, `PROOF.md` L3 & L21):** Updated `Section 1.4` $\to$ **`Section 1.3`** (*Conclusions and Open Problems*, `writeup.tex` L656–740) across `TARGET.md` and `PROOF.md`; grep confirms zero remaining `1.4` references.
2. **Minor Polish Item 1 RESOLVED (`PROOF.md` L322):** Added explicit proof that every bucket $I_i$ leaves $\ge \frac{d}{28}n' - 8n' \ge 2$ edges in $G_n[[n] \setminus I_i]$, so every $y_{i, b}$ appears in $\mathrm{supp}(Q_{d, m}^k)$, forcing $\ge m$ $Y$-variable leaves in $C$ and giving $|V(C_{\mathrm{comp}})| \le s - m + 2dn' + d(2^{n'+1} - 4) = s + d(2^{n'} + 2n' - 4) < s + 2m$ strictly under Section 1.1's vertex-size definition.
3. **Minor Polish Item 2 RESOLVED (`PROOF.md` L336):** Replaced raw TeX label with compiled `Remark 3.4` (`obs:radicaltomonotone`).
4. **Core Math Verified Unchanged & Airtight:** Lemmas 1–7, Theorems 1–3, Propositions 1–2, primary metadata (5 authors, `17 Nov 2026`, FOCS 2026 comment), verbatim Question 1 & Question 3 quotes, compiled labels (`Theorem 1.1`, `Theorem 1.2`, `Corollary 1.3`, `Remark 3.4`), and honest Question 1 scope all verified intact.

---

## 3. Synced Gate 1 Independent Checker Verification

- **Synced Suite 0 (`notes/check-check-2.py` L336–349, `1,271` lines):** Verified added assertion checking `\subsection{Conclusions and Open Problems}` is compiled `Section 1.3` in `writeup.tex` and verifying `Section 1.3` in (and `Section 1.4` absent from) both `TARGET.md` and `PROOF.md`.
- **Command:** `.venv/bin/python -u targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py`
- **AST Audit:** `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, `AST_DIVS: []` (pure `int` and `Fraction`).
- **Raw Output (`EXIT_CODE: 0`):**
```text
Suite 0 PASS: primary source metadata, verbatim quotes, compiled labels, Section 1.3, and honest scope verified.
Suite 1 PASS: P_G, Q_{d,G}, Lemma 1 Sigma-Pi-Sigma identity, and Thm 2 substitution verified.
Suite 2 PASS: Lemmas 2-4 on concrete circuits and exhaustive Lemma 5 (s=0..3) verified.
Suite 3 PASS: Margulis-Gabber-Galil H_r spectral bound, G_r cuts, and Thm 1-2 constants verified.
Suite 4 PASS: Prop 1 circuit, Prop 2 exact LP Q_G = K_G, and Thm 3 LP duality verified.
PASS
```
