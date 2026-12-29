---
status: reported
reported_utc: 2026-12-29T00:59Z
owner: scout-5
updated: 2026-12-29T00:59Z
identifiers:
  - arXiv:cs/0302004
  - doi:10.1145/1133651.1133652
---

# Vansummeren (2003): Exact Complexity of Regular Type Inference & Hyperautomata for Unique Pattern Matching

## Source & Statement
- **Primary source:** Stijn Vansummeren, *"Unique Pattern Matching in Strings"*, `arXiv:cs/0302004v1` (Feb 2003, **23.9 yrs**; expanded journal version *"Type Inference for Unique Pattern Matching"*, *ACM TOPLAS* **28**(3):389–428, May 2006, `doi:10.1145/1133651.1133652` — paywalled and not inspected verbatim; the verbatim quote below is from `arXiv:cs/0302004v1`).
- **Verbatim open problem (`uniquepatmatch.tex:1041–1048`, Section 5 "Future Work"):** *"Although there has been extensive research on the regular type inference problem, there has not yet been a formal investigation of the inherent time complexity bounds. While we conjecture that our algorithm executes in 2EXPTIME, a formal proof still has to be given. As we noted in the previous section, the construction of $H(\pat, C)$ can involve an exponential blowup. A tight upper bound (single-exponential, double-exponential or more) still has to be found."*

## Gate 1 Novelty Receipt (`2026-12-28T10:37Z`)
- Local `targets/` / `INDEX.md`: 0 hits for `vansummeren`, `0302004`, `hyperautomaton`, `uniquepatmatch`.
- `tools/novelty_grep.py "0302004" "Vansummeren" "hyperautomaton" "uniquepatmatch"`: `0` lines across `0/1085` files.
- `tools/isitsolved_watch.py query "unique pattern"` / `"hyperautomaton"`: `0` relevant hits.
- `OpenCitations v2`: `doi:10.48550/arXiv.cs/0302004` -> `0` citers; `doi:10.1145/1133651.1133652` (*TOPLAS 2006*) -> `16/16` citers checked via Crossref (Okui–Suzuki 2011, Sakuma–Minamide–Voronkov 2010/2012, Fagin–Kimelfeld–Reiss 2014/2016, Brabrand–Thomsen 2010, Pacheco–Zan–Hu 2014, Suzuki–Okui 2009, Carpineti–Laneve–Padovani 2009, Ausaf–Dyckhoff–Urban 2016, Urban 2023, Florenzano–Riveros–Ugarte 2020, Nielsen–Henglein 2011, Hosoya–Frisch–Castagna 2009, Sulzmann–Lu 2014) — none settle Vansummeren's `2EXPTIME` conjecture or the tight state/decision complexity of $\mathsf{type}_n(p, C)$.
- `tools/arxiv_fetch.py query` & `search_web`: `0` prior resolutions found.

## Settlement Summary (`status: candidate`)
**Resolution of inherent problem complexity & concrete Algorithm 1 bounds** (see [PROOF.md](PROOF.md) and [verify.py](verify.py); note **Non-Claims** below regarding underspecified variants of Algorithm 1):
1. **Optimal single-exponential hyperautomaton (`EXPTIME` — Theorem 1):** For any pattern $p$ (size $m \ge 1$) and $\varepsilon$-free regular context NFA $A_C$ ($s \ge 0$ states), there is a hyperautomaton $(M_{p,C}, f)$ with $\le s(3m+1)2^{5m}$ states and $O(s^2 m (|\Sigma| + 1) 2^{5m})$ transitions (deterministic time $\mathrm{poly}(s, m, |\Sigma| + 1) \cdot 2^{O(m)} \subseteq 2^{O(m+s+|\Sigma|)}$, hence unconditionally in **`EXPTIME`**; unambiguous when $A_C$ is a DFA, or with $2^{s+O(m)}$ states by determinizing a nondeterministic $A_C$ first; supporting $O(|w|)$ submatch extraction for fixed $(p, C)$) recognizing all $\mathsf{type}_n(p, C)$ simultaneously via reverse-determinized Thompson continuations + disjoint forward $*$-trackers.
2. **Matching exponential state-complexity lower bound (Theorem 2):** Explicit $p_k = r_k \mid \Sigma_{\mathrm{re}}^*$ of exact size $32k + 96$ for all $k \ge 2$ (and $|p_1| = 132$) over $\{0, 1, \#\}$ (and binary encoding $p_k^{\mathrm{bin}}$ over $\{0, 1\}$ replacing the outer $\Sigma_{\mathrm{re}}^*$ by $(0 \mid 1)^*$) has $\mathsf{type}_2(p_k, \Sigma^*) = \{u \# u \mid u \in \{0, 1\}^k\}$, requiring $\ge 2^k = 2^{\Omega(|p_k|)}$ states in every NFA / hyperautomaton. Thus single-exponential $2^{\Theta(m)}$ state complexity is tight.
3. **Decision complexity (Theorem 3):** Type non-emptiness ($\mathsf{type}_n(p, C) \neq \emptyset$), membership ($u \in \mathsf{type}_n(p, C)$), and inclusion ($\mathsf{type}_n(p, C) \subseteq L(R)$, even for $\emptyset$-free regex $R$) are all **$\mathsf{PSPACE}$-complete** (hardness already for $C = \Sigma^*$, $\Sigma = \{0, 1\}$, $u = \varepsilon$, $R = 0$ [or $R = \emptyset$ for NFA $R$], via $p(r) = r \mid ((0 \mid 1)^* \cdot \varepsilon)$).
4. **Original Algorithm 1 analysis (Theorem 4, with `L977–980` forwarding fix):**
   - **(a) `2EXPTIME` upper bound (NFA-context + direct-$N_K$ instantiation):** At most $2^m + m$ calls, every recursive context $C$ has an $\varepsilon$-free NFA of $\le s \cdot 2^{m(m-1)}$ states (hence **minimal DFA** size $\le 2^{s \cdot 2^{m(m-1)}}$, never non-elementary), output size $\le (4B)^m$ with $B = \max(2, 2^{s \cdot 2^{m(m+1)}})$, and total runtime $\mathrm{poly}(|\Sigma| + 1) \cdot 2^{O(ms 2^{m(m+1)} + m)} \subseteq \mathsf{2EXPTIME}$.
   - **(b) Realizable single-step exponential DFA blowup in $p_1^* \cdot p_2$:** On $(a^* \cdot (0 \mid 1)^*, C_n)$ over $\{a, 0, 1\}$ ($n \ge 2$), both $C_n$ and $I$ have exact $(n^2 + n + 1)$-state DFAs, while $C_2 = (a^* \cdot \{\Box\}) \backslash I$ has minimal DFA size $\ge 2^n$.
   - **(c) Exact trace on $(a \mid b)^k$:** At most $k$ subtractions per branch (no right-distributivity), giving max context-DFA size $(k + 2)!/2 = 2^{O(k \log k)}$ (single-exponential) for both right- and left-associated $(a \mid b)^k$ under literal product intersection with minimal complete DFAs for $\overline{L(a \cdot p_{j-1})}$ and size-preserving DFA quotient.

## Non-Claims
- Written proof + finite verification script only (not peer-reviewed, not Lean-checked).
- Algorithm 1 leaves context representations and set-operation subroutines underspecified; while Theorem 4(a) proves `2EXPTIME` for the NFA-context + direct-$N_K$ instantiation, the alternative **naive iterated-DFA + literal Lemma `lemma:calc`** instantiation (with unminimized iterated subset construction) remains open (neither a `2EXPTIME` upper bound nor a super-`2EXPTIME` lower bound is proved).
- Covers string patterns under first/longest-match only (not tree/hedge patterns or Perl `*?`); reverse inclusion $L(R) \subseteq \mathsf{type}_n(p, C)$ is only placed between `PSPACE` and `EXPSPACE`; the paywalled *ACM TOPLAS* 2006 full text was not inspected verbatim.

## Verification
- [PROOF.md](PROOF.md) — `289` lines, SHA-256 `eadc755f2e4ef47abd1df5ad1ccd18f32f946b120b890ffb4c5a188743e69129`
- [verify.py](verify.py) — `1742` lines, SHA-256 `166462a902869449a4932cfd603157c5edb107af8cfb3b01560db9e63180c3a5`
- Command: `.venv/bin/python -B -W error -u targets/vansummeren-cs0302004-type-inference-complexity/verify.py` -> exit `0`, zero warnings:
  ```text
  AST_SELF_AUDIT=PASS nodes=18373 imports=['ast', 'collections', 'sys']
  HYPERAUTO_SUITE=23 WORDS=700 TYPE_CHECKS=4594 MAX_STATES=142
  LOWER_BOUND_SIZES=[(1, 132), (2, 160), (3, 192)] BIN_K2_SIZE=335 BIN_LEN10=2047 BIN_ACC=4
  PSPACE_GADGET_CASES=4
  ALG1_NFA_CASES=9 ALG1_NFA_CALLS=52 ALG1_ABK_TRACE=[(1, 1, 3), (2, 2, 12), (3, 3, 60), (4, 4, 360)]
  QUOTIENT_BLOWUP=[(2, 7, 7, 7, 4), (3, 13, 13, 22, 8), (4, 21, 21, 61, 16)]
  ALL_CHECKS_PASSED
  ```
- Started: `2026-12-28T10:37:03Z` | Initial draft: `2026-12-28T10:42:00Z` | **Reworked `2026-12-29` per `n2-audit-18` `AUDIT.md` (`#1599`/`#1605`):** resolved `B1`–`B3` and `N1`–`N7`, honestly re-scoped Algorithm 1 with explicit Non-Claims, and upgraded `verify.py` to execute Algorithm 1 (`NFA` + `N_K`), trace `(a|b)^k`, construct realizable $(n^2+n+1)$-state DFAs for $C_n$ and $I$ with $2^n$ quotient blowup, check $\varepsilon$-acyclicity / edge bounds / $Q_n$ boundaries / all-run NFA bindings / empty-alpha & empty-ctx, and exhaustively verify $p_2^{\mathrm{bin}}$ on all 2,047 binary strings of lengths `0..10`. Ready for R2 delta check by `n2-audit-18`.
