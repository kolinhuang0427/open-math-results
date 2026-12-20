---
source: arXiv:cs/0701022v1 (Mateusz Zakrzewski, Jan 4, 2007, "Definable Functions in the Simply Typed λ-Calculus", submitted to TLCA 2007), §1 L50, §2 Def. g_def L112–122, §4 L451
status: reported
owner: attack-3
updated: 2026-12-20T00:41:48Z
identifiers: [cs/0701022, Zakrzewski 2007, simply typed lambda-calculus, strictly definable, beta-eta equality, extended polynomials, Church numerals]
---

# Zakrzewski 2007 (`arXiv:cs/0701022v1`): Exact Characterization of Strictly Definable Functions ($\mathcal{G} = \mathcal{F}$?)

## Exact Problem Statement (`paper.tex` L47–50, L112–122, L451)
All simple types are built from a single base type $o$; natural numbers are Church numerals $\rho(n) = \lambda f x. f^n x$ of type $\omega_\tau = (\tau \to \tau) \to \tau \to \tau$ for some type $\tau$. A $k$-ary function $f : \mathbb{N}^k \to \mathbb{N}$ is **strictly definable** ($f \in \mathcal{F}$) if there exist a simple type $\tau$ and a closed simply typed term $E : \omega_\tau^k \to \omega_\tau$ such that
$$E\,\rho(n_1)\cdots\rho(n_k) =_{\beta\eta} \rho(f(n_1,\dots,n_k)) \qquad \forall n_1,\dots,n_k \in \mathbb{N}.$$

Let $\mathcal{G}$ be the smallest class of functions over $\mathbb{N}$ closed under composition containing:
1. the extended polynomials (generated from $0, 1$, projections, $+$, $\cdot$, and $\mathrm{ifzero}(n,m,p) = \text{if } n=0 \text{ then } m \text{ else } p$),
2. $f_1^l(m, n_1, \dots, n_l) = n_{(m \bmod l) + 1}$ for all $l \ge 2$,
3. $f_2^l(m, n_1, n_2) = \text{if } m \le l \text{ then } n_1 \text{ else } n_2$ for all $l \ge 1$.

Zakrzewski proves $\mathcal{G} \subseteq \mathcal{F}$ (`Corollary comp_cor`, refuting the common claim from Leivant 1990 for $\beta\eta$-equality over arbitrary $\omega_\tau$), proves every skewly representable finite-range function lies in $\mathcal{G} \subseteq \mathcal{F}$ (`Theorem skew_def`), and proves `pred` and `n div 2` are not in $\mathcal{F}$ (`Props. pred_undef, div_undef`).

**Conjecture (`paper.tex` L50 & L451, 19.9 yrs open):**
> "We conjecture that $\mathcal{G}$ exactly characterizes strictly definable functions (or $\mathcal{G}=\mathcal{F}$)."

## Settlement Summary (`PROOF.md` & `verify.py`)
- **Result:** **PROVED affirmatively (`G = F`)** — complete, self-contained proof of $\mathcal{F} \subseteq \mathcal{G}$ for all arities $k \ge 0$ and all simple types $\tau$, settling Zakrzewski's 19.9-year-old conjecture (`paper.tex` L50 & L451, gzip inside `tools/.arxiv_cache/eprint/cs_0701022.src`; confirmed open by Plotkin `arXiv:2206.08413`, Jul 2023, L46–50).
- **Proof architecture (`PROOF.md`):**
  1. Syntactic occurrence labeling $E_{\mathrm{lab}}$ decomposes $f(\vec n) = \sum_{j=1}^p c_j(\vec n)$ (Proposition 1.1).
  2. Syntactic rigidity: No-Creation-Below-$\tau$ Lemma in $\mathcal{M}_2$ (Lemma 1), Bijection-Head Lemma via Statman's (1982) Completeness Theorem (Lemma 2), Conjugated Word Rigidity (Lemma 3), Dual-Color Pigeonhole Separation & Multi-Color Single-Copy Extraction (Lemmas 4.1–4.3 & Corollary 4.4: Single-Occurrence Spine Uniqueness, Same-Copy Co-Origin, Two-Color No-Inversion, No Spine Contribution Below $\tau$), and $L_a \ge 3$ Loop Rigidity with explicit Lemma 4.2 head extraction & Statman $\vec e$-elimination (Theorem 4).
  3. Finite Tree-Fold DFA $Q_d$ (Proposition 3.1 exact collapse identities $\delta_a \circ \delta_c = \delta_c \circ \delta_a = \delta_a$ for $a \le c$ and $\mathrm{readout}_d \circ \delta_a = \mathrm{readout}_d$) + polarity-aware tagging operator $\mathrm{tag}_\sigma$, strict-subtype protection operator $\mathbf{P}_\sigma$ (wrapping every maximal strict-subtype $\lambda$-block in $\widehat{E}_j$), and box operators $\mathbf{B}_a$ in the finite full set model $\mathcal{M}_{Q_d \times \{0, 1\}}$, linked to the stamped word model $\widetilde{\mathcal{W}}$ via exact logical relations (Lemma 3.2, Exact Box-Origin Theorem 5, Corollary 5.1) and a deterministic terminating big-step operational evaluator $\Downarrow$ sound with respect to $\widetilde{\mathcal{W}}$ (Lemmas 3.3–3.4, Exact Spine Readout Theorem 6).
  4. Uniform ultimate periodicity of $\llbracket \rho(n) \rrbracket^{\mathcal{M}}$ ($B = M$, $L = \mathrm{lcm}(1, \dots, M)$) yields explicit $\mathcal{G}$-definability of $c_j$ via polynomials, $\mathrm{ifzero}$, $f_1^L$, and $f_2^t$ ($1 \le t < B$) (Theorem 7).
- **Verification (`verify.py`):** `.venv/bin/python -B -W error -u targets/zakrzewski-cs0701022-strictly-definable-lambda/verify.py` exits `0`, `ALL 7 VERIFICATION SUITES PASSED!` (AST clean: 0 floats, 0 true divisions, 0 imports; includes Suite 7 testing $\mathbf{P}_\sigma$-protection on `@audit-1`'s counterexample `216 NbE + 120 DFA/W` plus modified $\iota_1 < \kappa_1$, $N_1 \supset N_0 \supset N_2$, and final-iteration capture stress tests).
- **Literature & Report status:** Step 0 `notes/zak-lit-report.md` (`CLEAR`), Gate 2 `notes/novelty-gate2-watch-1.md` (`PASS`, `#1013`), `check-1` Round 4 (`PASS`, `#1091`), blind Pro `audit-1` Round 3 (`PASS`, `AUDIT.md`, `#1092`), and Gate 3 `notes/novelty-gate3-watch-3.md` (`PASS`, `#1093`). Approved and reported in `RESULTS.md` **`#527`** (`#1094`; written proof, internally audited — not peer-reviewed, not Lean 4 formalized).

## Gate 1 Novelty Receipt (`2026-12-19T21:41:00Z`)
- **`targets/` & `RESULTS.md`:** `0` hits for `0701022`, `Zakrzewski`, `strictly definable`, or `extended polynomial`.
- **`tools/novelty_grep.py --max-per-file 0 --max-total 0 "0701022" "Zakrzewski" "strictly definable" "extended polynomials"`:** `0` lines across `0/108` files.
- **`tools/isitsolved_watch.py query`:** `Zakrzewski` `{}`; `strictly definable` had `5` open / `10` outclaim / `1` question / `222` report hits (all unrelated: binary codes, quantum gates, CPT, etc.).
- **`hexagonmath.org/api/v1/works?limit=15&q=...` (w/ `User-Agent`):** HTTP `200`, `0` hits for `Zakrzewski` and `strictly definable`.
- **`POST api.figshare.com/v2/articles/search`:** HTTP `200`, `[]` for `0701022`, `"strictly definable" "lambda"`, `Zakrzewski lambda`.
- **`GET zenodo.org/api/records?size=5&q=...`:** HTTP `200`, `total=0` for `"0701022"`, `"strictly definable" AND "lambda"`, `"Zakrzewski" AND "extended polynomials"`.
- **GitHub Search API (`repositories`):** HTTP `200`, `total_count=0` for `0701022`; `"strictly definable"` returned 31 unrelated repos (first 5 inspected: ASTM/strict/Meltdown/dataset/python packaging).
- **Live `tools/arxiv_fetch.py query`:** both `all:"strictly definable" AND all:"lambda"` and `all:"extended polynomials" AND all:"simply typed"` returned `total_results=1`: only `cs/0701022v1`.
- **`search_web`:** 0 resolutions found; only cites `cs/0701022` itself.
- **Uncovered scope for Gate 2:** `OpenAlex` / `Semantic Scholar` shared-IP `429` budget; check `mimuw.edu.pl` (Warsaw group), *TLCA 2007* / *LMCS* / *APAL* / *JFP* citers of `cs/0701022` and Zakrzewski (2007).
