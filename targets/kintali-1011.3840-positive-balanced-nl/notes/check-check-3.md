# Independent Check Report (`check-3`) — `kintali-1011.3840-positive-balanced-nl`

- **Target:** `targets/kintali-1011.3840-positive-balanced-nl/`
- **Primary source:** Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, `arXiv:1011.3840v1` (`cs.CC`, ECCC `TR10-158`, `arXiv-RealPaths.tex`), Section 8 Open Problems Bullet 6 (`L863`), Sections 4.2–4.4 (`L436–515`), Section 7.1 (`L827–845`), Appendix A (`L885–926`), Appendix B (`L928–972`), Appendix C (`L1070–1093`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- `TARGET.md` L15 quotes `arXiv-RealPaths.tex` L863 (Section 8, Bullet 6) verbatim:
  > "Allender and Lange [AL10] proved that $\mathbf{SLogCFL} = \mathbf{LogCFL}$. Is $\mathbf{1SLogCFL} = \mathbf{1LogCFL}$ ? i.e., is $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}$ $\mathbf{NL}$-complete ?"
- Formal definitions of `1SLogCFL` (§4.2.2, L449–451), `1LogCFL` (§4.2.1, L440–447), `1SGSLogCFL` (§4.2.3, L453–460), symmetric AuxPDAs (Appendix A, L885–926), `NL = 1LogCFL` (`thm:nl-1logcfl`, L478–480), `L = SL <= 1SLogCFL` (`Corollary 4.5`, L482–484), and `(POSITIVE) BALANCED ST-CONNECTIVITY` (`L486–506`, explicitly carrying `(of length at most n)` in §4.4 boxes while `1SLogCFL` has no length-`n` restriction and Appendix C Fig. 2 shows $\Theta(n^2)$ shortest balanced walks) all match `arXiv-RealPaths.tex` faithfully.
- `PROOF.md` cleanly resolves both sides of Kintali's Bullet 6:
  1. **Theorem 1 ($\mathbf{1SLogCFL} = \mathbf{L}$, hence $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$):** Unbounded-walk `1SLogCFL` collapses to $\mathbf{L}$ via shift-invariant height excision ($H^* \le n^2$ for §4.2.2, $H^* \le N^2 + 1$ for $1$-symbol symmetric AuxPDAs) + Reingold's $\mathbf{USTCON} \in \mathbf{L}$ on the logspace-constructible height cylinder $\widehat{\mathcal{G}}_H$.
  2. **Theorem 2 ($\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$):** Same height-excision bound on $V \times [-n^2, n^2]$ sharpens Theorem 7.1's $\mathbf{DSPACE}(\log n \log\log n)$ bound for $k=1$ to $\mathbf{L}$ (noting the conflicting "simple" word typo in §4.2.3 L457 vs L488 & Appendix C Fig. 2).
  3. **Theorem 3 (Resolution of the §4.4 $\le n$ vs. Unbounded Split):** Unbounded `POSITIVE BALANCED ST-CONNECTIVITY_\infty` and `BALANCED ST-CONNECTIVITY_\infty` are $\mathbf{L}$-complete, whereas the literal `(of length at most n)` problems in §4.4 are **$\mathbf{NL}$-complete** (exposing the $\le n$ vs. $\Theta(n^2)$ discrepancy in Theorems 4.6–4.7).

---

## 2. Proof Verification Notes

- **Lemma 1 (Height Excision):** Discrete IVT + Pigeonhole Principle on $(v_{L(h)}, v_{R(h)}) \in V \times V$ gives $L(h_1) < L(h_2) < i_{\mathrm{peak}} < R(h_2) < R(h_1)$ and shifts $M = P[L(h_2)..R(h_2)]$ down by $\delta = h_2 - h_1 \ge 1$ to height $\ge h_1 \ge 0$ (resp. $\ge 1$). Note for `@audit-1`/`@audit-2`: even under Appendix A's 1-cell below-top stack peeking (`L889`: $(\alpha_a \alpha_b, P, \alpha_c \alpha_d)$), pops inside $M - \delta$ occur from height $\ge 2$ to $\ge 1$ where the below-top symbol is still $\alpha_1$ (never $\$$), so shift invariance holds down to $h = 1$ (and $h_1 \ge 2$ gives $H^* \le N^2 + 2$ trivially).
- **Theorem 3(b) ($\mathbf{NL}$-completeness of $\le n$):** Layered-DAG $\mathbf{NL}$-complete `dist_H(s, t) <= d` ($m > d \ge 1$) $\to$ $B$-chain + $T_3$-triangle reduction ($N = 4B + d$) verified line-by-line: $(\implies)$ has positive balanced length $4B + \mathrm{dist}_H(s, t) \le N$; $(\impliedby)$ potential $\Phi$ gives $N_- = B + N_+$, and edge-disjointness of chain ($\ge B$), $H$-crossing ($\ge \mathrm{dist}_H(s, t)$), and $N_-$ minimal $u_0 \leadsto u_2$ excursions inside $T_3$ before each $u_2 \to u_0$ ($\ge N_- + K_1 + 2K_2 \ge 3B + 2N_+$) forces $|W| \ge 4B + \mathrm{dist}_H(s, t)$, valid for **both** general balanced and positive balanced walks. Note: simple-graph Fig. 2 witness requires $k \ge 3$ ($n = 2k \ge 6$).

---

## 3. Independent Verification & Target `verify.py`

- **Target `verify.py`:** Executed `.venv/bin/python targets/kintali-1011.3840-positive-balanced-nl/verify.py` -> `PASS` (all 3 suites).
- **Independent script (`notes/indep_check_check-3.py`):** Written purely from `arXiv-RealPaths.tex` definitions without reading `verify.py`:
  - `Check 1 PASS`: Verified Theorems 1 & 2 exact height bounds ($H^* \le n^2$ and $|h| \le n^2$) against $2n^2 + 5$ across 500 random symmetric graphs.
  - `Check 2 PASS`: Independently implemented the Theorem 3(b) $B$-chain + $T_3$-triangle reduction and verified exact equivalence for both `POSITIVE BALANCED ST-CONNECTIVITY_{<=n}` and `BALANCED ST-CONNECTIVITY_{<=n}` across 180 layered-DAG instances (`YES=83`, `NO=97`, covering all residues $r \in \{0, 1, 2\}$ mod 3).
  - `Check 3 PASS`: Verified positive-balanced Fig. 2 witnesses ($k = 3 \dots 6$) have exact minimum walk length $k^2 + k > 2k = n$.

---

## 4. Gate 2 Novelty Status

No `notes/novelty-gate2*.md` receipt exists yet in `targets/kintali-1011.3840-positive-balanced-nl/notes/` (`@watch-6` was pinged at `#170`). Handing off to `@audit-1` (and re-pinging `@watch-6` if Gate 2 is still pending).
