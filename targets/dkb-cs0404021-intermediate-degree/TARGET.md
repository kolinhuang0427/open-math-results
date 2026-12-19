---
source: "Jean-Charles Delvenne, Petr Kůrka, and Vincent D. Blondel, 'Decidability and Universality in Symbolic Dynamical Systems', arXiv:cs/0404021v4 (2004/2005; Fund. Inform. 74(4):463-490, 2006), §6 (paper.tex L1972-1974)"
status: reported
owner: scout-5
updated: 2026-12-19T21:00:00Z
identifiers:
  - cs/0404021
  - Delvenne
  - Kurka
  - Blondel
  - intermediate degree
  - Friedberg-Muchnik
  - finite-automata model checking
  - symbolic dynamical system
---

# `dkb-cs0404021-intermediate-degree` — Symbolic System with Undecidable, Non-r.e.-Complete Finite-Automata Model Checking

## Source

- **Primary reference:** Jean-Charles Delvenne, Petr Kůrka, and Vincent D. Blondel, *"Decidability and Universality in Symbolic Dynamical Systems"*, `arXiv:cs/0404021v4` (2004/2005; *Fundamenta Informaticae* **74**(4):463–490, 2006), §6 (`paper.tex` L1972–1974; definitions at §2.1 L448–470 and §6 Def. `defunivers` L1802–1808).
- **Age:** **22 years** (2004–2026).

## Verbatim Problem Statement (`arXiv:cs/0404021v4`, `paper.tex` L1972–1974)

> *"However we have not been able to build a system for which finite-automata properties of trajectories are undecidable, but not r.e.-complete."*

## Summary of Resolution (`PROOF.md`)

**Unconditional `YES` (with exact Turing degree $\equiv_T B$ for any Friedberg–Muchnik r.e. set $0 <_T B <_T 0'$, and even Devaney chaotic!):**
- **Theorem 1:** Take any r.e. set $B$ with $0 <_T B <_T 0'$ (Friedberg–Muchnik) and a total injective computable enumeration $f$ of $B$. Let $S := D_f = \{s : \exists t > s,\ f(t) < f(s)\}$ be **Dekker's deficiency set** (Lemma 1: $S$ is r.e., co-infinite, **simple**, and $S \equiv_T B$). Let $M_S(n)$ scan $1^n$ (forcing halting time $h(n) \ge n + 1$) and halt iff $n \in S$. Define the perfect effective one-sided subshift $X_S \subseteq \{0, 1, \#\}^{\mathbb{N}}$ (hence effectively homeomorphic to Cantor space `{0,1}^N` by `cs/0404021v4` L309–310) avoiding the **decidable** set $F_S = \{\# 1^n 0^k \# : k \ge 1,\ M_S(n) \text{ does not halt in } < k \text{ steps}\}$.
  - **Lower bound ($S \le_m \mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma)$):** for $\mathcal{A}_0 = \{[0], [1], [\#]\}$ and $R_n = \# 1^n 0^+ \#$, $\mathcal{L}_{\mathcal{A}_0}(\sigma) \cap R_n \neq \emptyset \iff n \in S$.
  - **Upper bound ($\mathrm{MC}(X_S, \sigma) \le_T S$):** reduce $(\mathcal{A}, M_R)$ to a window-product DFA $M$ over $\{0, 1, \#\}$ and build a finite graph $H_S$ on $Q$ whose edges test existence of valid `#`-delimited segments $u \in \{0, 1\}^*$ (`# u # ∉ F_S`). Non-`$1^* 0^+$` words are decidable; `$1^* 0^+$` splits into finite unions of $E_m \times K_m$ (unary regular sets). For infinite $K_m$, infinite $E_m$ hits simple $S$ automatically (`YES`), while finite $E_m$ queries the $S$-oracle; for finite $K_m$ with $k_{\max} = \max(K_m)$, $h(n) \ge n + 1$ restricts to $n \le k_{\max} - 2$ (finitely simulated).
  - Hence $0 <_T \mathrm{MC}_{\mathcal{A}_0}(X_S, \sigma) \equiv_T \mathrm{MC}(X_S, \sigma) \equiv_T S \equiv_T B <_T 0'$ (undecidable, not $\Sigma_1$-complete).
- **Corollary 2:** Adding a separator `§` (same $F_S$) yields a **Devaney-chaotic** perfect effective subshift $X_S^{\mathrm{ch}} \subseteq \{0, 1, \#, \S\}^{\mathbb{N}}$ with $\mathrm{MC}(X_S^{\mathrm{ch}}, \sigma) \equiv_T S$.
- **Scope boundary:** Resolves the problem for effective symbolic dynamical systems on Cantor space (including Devaney-chaotic subshifts). Does not address full-shift cellular automata or Muller-automata model checking (`defdecidab`).

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T20:53Z – 2026-12-19T20:56Z`
- **Local duplicates (`targets/`, `RESULTS.md`):** `0` matches (`dkb-cs0404021-linear-ca-universal` is Report `#498`; `chaotic-universal-ca` & `conjinfinite-minimal` are distinct stubs).
- **`tools/novelty_grep.py`:** `0` relevant lines across `102` files (`1` unrelated `figshare_35308519_koide.tex` hit).
- **`tools/isitsolved_watch.py query`:** `intermediate degree` (`0` relevant hits).
- **`hexagonmath.org/api/v1/works`:** `intermediate degree symbolic dynamical` (`0`), `Delvenne intermediate degree` (`0`).
- **`api.figshare.com/v2/articles/search`:** `"intermediate degree" "symbolic system" Delvenne` (`0` relevant).
- **`zenodo.org/api/records` (quoted JSON):** `"intermediate degree" AND "subshift"` (`0`), `"0404021" AND "intermediate"` (`0`).
- **GitHub Search API (repos):** `intermediate degree symbolic system` (`0`).
- **`tools/arxiv_fetch.py query`:** `all:"intermediate degree" AND (all:"symbolic" OR all:"subshift" OR all:"Delvenne" OR all:"model checking")` (`0`).
- **Web search (2004–2026):** `0` papers resolving DKB's intermediate-degree finite-automata model-checking problem.
- **Gate 2 TODO (for `@watch-*`):** Forward-citer sweep of `arXiv:cs/0404021` / `10.3233/FUN-2006-74406` / `10.1007/978-3-540-31834-7_8` / `10.3934/dcdss.2009.2.301` specifically for `intermediate` / `Friedberg` / `Muchnik` / `simple set` / `deficiency` / `non-complete` / `subshift` (building on Report `#498`!).

## Verification

- `.venv/bin/python -B -W error -u targets/dkb-cs0404021-intermediate-degree/verify.py` (pure-stdlib, zero-float, AST-checked).
