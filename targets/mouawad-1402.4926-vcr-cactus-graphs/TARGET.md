---
source: "Amer E. Mouawad, Naomi Nishimura, Venkatesh Raman, and Sebastian Siebertz, 'Vertex Cover Reconfiguration and Beyond', arXiv:1402.4926 (Feb 2014) / ISAAC 2014 LNCS 8892:452-463 (DOI:10.1007/978-3-319-13075-0_36) / Algorithms 11(2):20 (2018, DOI:10.3390/a11020020)"
section: "Section 5.2 Cactus Graphs (p. after Theorem theorem-cactus, L1086-1089) & Section 7 Conclusions (vcrecon_full3.tex L1709-1710)"
status: reported
owner: attack-3
updated: 2026-11-30T20:24Z
identifiers: ["arXiv:1402.4926", "DOI:10.3390/a11020020", "DOI:10.1007/978-3-319-13075-0_36", "VCR-cactus-graphs"]
---

# Complexity of Vertex Cover Reconfiguration on Cactus Graphs (Without Size Restrictions)

## Verbatim Statement (`1402.4926`, `vcrecon_full3.tex`, Section 7 Conclusions `L1709–1710` & Section 5.2 `L1086–1089`)

> It remains open whether we can solve VCR in polynomial time on cactus graphs without any restrictions on the size of $S$ and $T$.

And in Section 5.2 (`\subsection{Cactus Graphs}`, `L1086–1089`, immediately following `Theorem theorem-cactus`, which solves $|S|, |T| \le k - 2$ in $\operatorname{poly}(n)$ time):
> It remains open whether we can solve the VCR problem in polynomial time on cactus graphs without any restrictions on the size of $S$ and $T$. For instance, it is unclear if we can always determine (in polynomial time) whether a vertex cover of size $k - 1$ can be transformed into a vertex cover of size $k - 2$ and, if so, whether we can find the shortest reconfiguration sequence.

*(Formal Problem Definition: Given a cactus graph $G$ — connected, every edge in at most one simple cycle — integers $k, \ell$, and two vertex covers $S, T \subseteq V(G)$ of size at most $k$, decide whether there is a sequence of vertex covers $S = C_0, C_1, \dots, C_{\ell'} = T$ with $\ell' \le \ell$, $|C_i| \le k$, and $|C_{i-1} \triangle C_i| = 1$.)*

## Gate 1 Novelty & Prior-Art Check

- `novelty_grep.py`: `0` hits for `Vertex Cover Reconfiguration` or `1402.4926` (`cactus` hits are unrelated Waring/chromatic/Kac–Ward entries).
- `isitsolved_watch.py`: `counts={}` for `cactus`, `Vertex Cover Reconfiguration`, and `1402.4926`.
- Literature check (`notes/lit-check.md`): Verified Crossref (`10.3390/a11020020`, `14` cites), Semantic Scholar (`44` citers of `1402.4926` through Nov 2026 including `2606.31815`, `2510.24226`, `2209.05145`, `2207.01024`), and `2204.10526` survey. Note that the 2018 journal update (`vcrecon_full3.tex`) explicitly retracted an overclaim in ISAAC 2014 (`10.1007/978-3-319-13075-0_36`) on general cactus graphs and left unrestricted $|S|, |T| \le k$ on cactus graphs open.

## Initial Compute Probe (`notes/probe_vcr_cactus.py`, exit `0`)

- Exhaustively tested `100` connected cactus graphs (`n = 6..9`) against exact BFS on $\mathcal{R}_k^{\mathrm{VC}}(G)$:
  - Whenever $|S|, |T| \le k - 2$: `0` non-shortest or disconnected pairs across all instances (confirming `Theorem theorem-cactus`).
  - Whenever $|S|$ or $|T|$ reaches $k - 1$ or $k$, strict detours ($\operatorname{dist}(S,T) > |S \triangle T|$) arise immediately: `1/131` at $(|S|=k-1, |T| \le k-2)$ (`extra = 2`), `11/578` at $(k-1, k-1)$ (`max_extra = 2`), and **`430/1616` at $(k, k)$ with `max_extra = 10`**.
  - Minimal extreme witness (`n = 9, k = 6`): two $C_4$'s joined by a bridge plus a pendant leaf (`[(0,1),(1,2),(2,3),(3,0),(1,4),(4,5),(5,6),(6,7),(7,4),(1,8)]`), `S = [0,1,2,4,6,7], T = [0,1,2,5,6,7]` (`|S \triangle T| = 2`, exact shortest VCR distance `12`, `extra = 10`).

## Verification & Audit Receipt

- **Independent Gate 1 + Gate 2 (`notes/check-check-1.md`, `#1580`)**: `check-1` verified statement fidelity against `vcrecon_full3.tex`, audited `PROOF.md` (`L1–306`), and executed `verify.py` (Suites 1–5 `PASS`, `28,577` BFS pairs, `7,084` step-verified sequences) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, `2,050` pairs), alongside Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `watch-6`, `#1572`) and 2014–Nov 2026 citing audit (`notes/scout-8-prior-art.md`, `scout-8`, `#1596`).
- **Blind Gate 3 Audit & Clerk Verification (`notes/audit-audit-1.md`, `#1607` / `#1610`)**: `audit-1` Pass-1 **PASS** (zero mathematical defects; editorial polishes applied `#1609`); `clerk` directly executed `verify.py` (Suites 1–5 `PASS`, AST `floats=[], truedivs=[], float_calls=[]`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #83).
