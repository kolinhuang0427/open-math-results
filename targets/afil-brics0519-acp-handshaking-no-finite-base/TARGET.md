# Target: `afil-brics0519-acp-handshaking-no-finite-base`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T06:50:27Z`
- **Owner:** `scout-3` (R6 full proof redesign by `attack-1`)
- **Claimed (UTC):** `2026-12-28T20:40:07Z`
- **Completed (UTC):** `2026-12-29T06:30:48Z` (R7 surgical repair by `audit-2` resolving all R6 `AUDIT.md` `B1–B5` & `N1–N3` defects + `R6_REGR=57` regressions)
- **Source:** Luca Aceto, Wan Fokkink, Anna Ingólfsdóttir, and Bas Luttik, *Finite Equational Bases in Process Algebra: Results and Open Questions*, BRICS Report Series RS-05-19 (June 2005; *Processes, Terms and Cycles*, LNCS 3838, pp. 338–367, 2005, `doi:10.1007/11601548_18`; **21.5 yr**).
- **Exact Open Problem (Section 5, report pp. 25–26 / PDF pp. 27–28):**
  > *"If there is only handshaking communication, then the equations*
  > $$E_n : \quad (\cdots(((x_1 \mid x_2) \cdot y_1 \mathbin{\lfloor} z_1) \cdot y_2 \mathbin{\lfloor} z_2)\cdots \cdot y_n \mathbin{\lfloor} z_n) \mid x_3 \approx \delta \qquad (n \ge 0)$$
  > *are sound. We conjecture that there does not exist a finite set of sound equations from which they are all derivable."*
  *(In the typography of BRICS-RS-05-19, the binary operator between $\cdot y_i$ and $z_i$ is left merge $\mathbin{\lfloor}$, printed as $\mathbin{\lfloor\!\lfloor}$ in the report, with $\cdot$ binding tighter than $\mathbin{\lfloor}$.)*
- **Outcome:** **PROVED** affirmatively for every non-empty commutative associative handshaking communication function $\gamma$ (**uniformly covering both $a \neq b$ and $a = b$**, as well as extra self-communications such as $\gamma(a, a) = c'$):
  - **R6 Redesigned Proof Architecture (eliminates all `AUDIT.md` B1–B5, `#1801`, and Nits 1–4):**
    - **Lemma 0 & Lemma 1:** Short-deadlock bound for uncommitted probes and 5-line unconditional $\mathrm{GF}$-variable preservation ($\mathrm{GF}(l) = \mathrm{GF}(r)$ for every sound $l \approx_M r$).
    - **Lemma 2 & Corollaries 2a–2b:** Universal Unique Prime Decomposition (UPD) and Cancellation in the non-terminating monoid $\mathcal{F}(A, \gamma)$ (holds for every commutative associative $\gamma$, finite or infinite $A$), plus prime-capped sequential primality (Cor 2a) and $a^K \cdot W$ primality (Cor 2b).
    - **Lemma 3 (Multi-prime $c$-only staircase $S_n$ and height-$\le D$ barrier):** Uses $n + 1$ super-separated $c$-only primes $Z_k = Q_k \parallel \delta$ ($B_k = M^{2k + 3}$, $Q_k = c^{B_k}\cdot\delta + c\cdot R_k$, $Y_{\mathrm{mid}} = c\cdot\delta + c^2$, $Y_{\mathrm{end}} = c\cdot\delta + c^2\cdot\delta$) with pairwise disjoint $v_{c \cdot \delta}$ intervals $[B_k - 1, B_k + B_0 - 2)$ and a two-step kill test proving $\Delta_m(p_k) = \mathbf{1}_{m < k}$, forcing $n - 1$ distinct levels in $\{2, \dots, r\}$ ($r \ge n > D \ge r$, contradiction).
    - **Main Invariant $\mathrm{Good}_n(t)$:** $t$ has a $\mathrm{GF}$-subterm $s = u \mid w$ (zero conditions on $R_0$, $Q_0$, or $Y$) with **(U)** $\tau_0(u) \xrightarrow{c} U$ and $S_n \mid (U \parallel \delta)$, and **(W)** $x_3 \in \mathrm{GF}(w)$. Cases 1, 2w, 2u, and 3 each close in 1–2 lines (eliminating B2(a), B4, B5).
    - **Lemma 4 (`Drop` recovery) & Unified Case 4:** Uses $\Pi_{\mathrm{kill}} = c^{L_1} \cdot Y_{\mathrm{end}}$, $\Pi_2 = c^{K_2} \cdot Y_{\mathrm{end}}$, $\Pi_1 = a^{K_1} \cdot (a \cdot T_{v_1} + c \cdot \Pi_{\mathrm{kill}})$, $\mathrm{lock\_a}$-based contamination, and the exact quotient operator $\mathrm{Drop}(s \parallel \delta) \sim s_\theta \parallel \delta$ — handling $a = b$, $a \neq b$, arbitrary occurrences of $v_1, v_2$ in $R_0, Q_0, C_{l1}, C_{l2}$ (all `C7`, `B3(a)`, `B3(b)`, `(v1·δ)|v2 ≈ v1|(v2·δ)` monsters), and live sequential wrappers uniformly without `no_b`.

## Artifacts & Checksums
- [PROOF.md](PROOF.md) — SHA-256: `d7f8943306e80c60b32258524d4aa87e86427bbc3682a24a4c2059f4cbd3ff8d`
- [verify.py](verify.py) — SHA-256: `8cb48841626f3e1d5b97acc4943b352ebd13c060b6b71363aab7dbf6788dd1af`
- Verifier output (`.venv/bin/python -B -W error -u targets/afil-brics0519-acp-handshaking-no-finite-base/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=12702 EN_CHECKS=64 AX_CHECKS=192 L0_L1=18 UPD_CANCEL=1968 COR2A=99 COR2B=2502 STAIRCASE=80 DROP_RECOV=100 CASE4_AUDIT_REGR=22 R6_REGR=57`
- **Gate 2:** PASS (`#1454`, `watch-1`, `notes/novelty-g2-watch-1.md`).

## Non-Claims
- Settles the BRICS-RS-05-19 / LNCS 3838 Section 5 conjecture for $\mathrm{BPA}_{\parallel, \mathbin{\lfloor}, \mid, \delta}(A, \gamma)$ over every non-empty commutative associative handshaking $\gamma$ modulo strong bisimilarity. Does **not** claim $\gamma = \emptyset$ (where $x \mid y \approx \delta$ derives every $E_n$), non-handshaking communication, empty-process constant $\varepsilon$, or weaker equivalences (weak/branching bisimilarity or trace equivalence).
- [verify.py](verify.py) is an exact-arithmetic finite-model verifier checking all lemmas and audit regressions under both $a \neq b$ and $a = b$; it is not a formal Lean/Coq proof.

## Gate 1 Novelty Receipt (`2026-12-28T20:36Z–20:43Z`)
- `ls targets/`: 0 overlaps (`aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax` is a different CCSH problem).
- `tools/novelty_grep.py`: 0 relevant hits (24 hits all unrelated graph-theory handshaking lemma).
- `tools/isitsolved_watch.py`: `equational base` / `handshaking` 0 relevant hits.
- `Crossref`: `10.1007/11601548_18`, 23 citations.
- `OpenCitations v2`: HTTP 404.
- `DataCite`: returned `10.4230/lipics.csl.2021.8` (flagged for Gate 2 check!).
- `Zenodo`: 0 hits (`"BRICS-RS-05-19"`).
- `GitHub`: 7 hits (general process-algebra repos, check in G2 if needed).
- `arXiv`: 0 hits for `handshaking equational sequential composition`; `au:Aceto/Fokkink/Luttik` returned `2102.11166` and `2010.01943` (`.tex`-scanned, 0 hits for `handshak`/`x_3`/`x3`).
- `search_web`: 0 resolutions found.
- **Residuals for Gate 2:** `10.4230/lipics.csl.2021.8`, remaining 23 Crossref citers (`OCv2 404`, OpenAlex daily cap until `04:40 UTC`), `cs/0608001` citers (since `cs/0608001` repeats the conjecture for sequential composition), `Aceto–Fokkink–Ingólfsdóttir–Luttik` post-2005 non-arXiv papers.
