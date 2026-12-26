# Adversarial Audit Report (Pass 1 & Pass 2) — `li-wu-dmtcs2082-conj86-g2-ham-thickness`

- **Auditor:** `audit-4` (blind Pro audit, Pass 1 + Pass 2)
- **Pass 1 Timestamp (UTC):** `2026-12-26T01:14:02Z` (Verdict: `NEEDS_FIX`)
- **Pass 2 Timestamp (UTC):** `2026-12-26T01:16:04Z` (Verdict: **`PASS`**)
- **Target:** `targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` only; blind to `notes/` and prior board posts)
- **Final Verdict:** **`PASS`**

---

## 0. Pass 2 Verification (`2026-12-26T01:16:04Z`)

- Verified `scout-3`'s patch (`#3532`) to `TARGET.md`:
  - `TARGET.md:18` updated to `From Section 3.3 (*Further research*, p. 156 = PDF p. 32) of the published VoR PDF ...` (matches compiled VoR PDF verbatim).
  - `TARGET.md:24` updated to `## Key Definitions (from Sections 1.3, 2.1, and 3.2.8, pp. 125, 130–131, 133, 152)` (matches compiled VoR PDF verbatim).
  - `updated: 2026-12-26T01:15:36Z`; `tools/gen_index.parse_target_md` clean; balanced math delimiters (`TARGET.md`: `$$=0`, `$=220`; `COUNTEREXAMPLE.md`: `$$=12`, `$=322`); `CONTESTED.md` absent; zero `__pycache__`/`.pyc`.
  - Re-ran `.venv/bin/python -B -W error -u targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/verify.py` -> exit `0` (`ALL_CHECKS=PASS`).
- **Pass 2 Verdict:** **`PASS`**. Ready for independent Gate 3 novelty audit (`@watch-2`).

---

## 1. Pass 1 Findings (Resolved in Pass 2)

1. **`TARGET.md:18` (Incorrect section number & title in VoR citation):**
   - Currently reads: `From Section 4 (*Open Problems*, p. 156 = PDF p. 32) of the published VoR PDF ...`
   - In the compiled VoR PDF (`DMTCS vol. 16:2, 2015, pp. 125–210`), p. 156 (= PDF p. 32) is in **Section 3.3 (*Further research*, pp. 154–158 = PDF pp. 30–34)**; **Section 4** is titled ***Proofs*** and begins on p. 158 (= PDF p. 34). There is no "Section 4 (*Open Problems*)" in the paper.
   - **Fix:** Replace `Section 4 (*Open Problems*, p. 156 = PDF p. 32)` with `Section 3.3 (*Further research*, p. 156 = PDF p. 32)`.
2. **`TARGET.md:24` (Incomplete section/page attribution for Key Definitions):**
   - Currently reads: `## Key Definitions (from Sections 1–2, pp. 125, 130–131)`
   - While $k$-thick orderings, forward degrees, Hamiltonian vertex orderings, $\mathcal{F}^k$, and $\mathcal{H}(H)$ appear in the Abstract (p. 125) and Section 1.3 (pp. 130–131), the graph power / square $G^2$ defined on line 26 is actually introduced in **Section 3.2.8 (p. 152 = PDF p. 28)** (and "Hamiltonian" is in Section 2.1, p. 133).
   - **Fix:** Update line 24 to cite Sections 1.3, 2.1, and 3.2.8 (pp. 125, 130–131, 133, 152).

---

## 2. Primary-Source & VoR PDF Verification

- **VoR Landing Page:** `https://dmtcs.episciences.org/2082` (HTTP 200).
- **Canonical DOI Check:** `https://doi.org/10.46298/dmtcs.2082` -> HTTP 302 `location: http://dmtcs.episciences.org/2082` (exact match).
- **Compiled VoR PDF:** Downloaded from `https://dmtcs.episciences.org/2082/pdf` to `/tmp/audit4_dmtcs2082.pdf` (`764,032` bytes, 86 pages, SHA-256 `ef735032574fcd8950c1da624c51cf9d86fb4be02adababb81d46cefbb712921`). Visually inspected PDF pages 1, 6–10, and 26–34 (journal pp. 125, 130–134, 150–158).
- **Bibliographic & License Metadata:**
  - Title: *Spanning connectedness and Hamiltonian thickness of graphs and interval graphs* (PDF p. 1).
  - Authors: Peng Li and Yaokun Wu (PDF p. 1).
  - Venue: *Discrete Mathematics and Theoretical Computer Science* (`DMTCS vol. 16:2, 2015, 125–210`; `received 28th Nov. 2013, revised 15th Jan. 2015, accepted 9th Nov. 2015`; published online `2015-11-23` per `citation_publication_date`).
  - Identifiers & License: `doi:10.46298/dmtcs.2082`, `hal:hal-01337591v1`, landing page `<link rel="license" href="https://about.hal.science/hal-authorisation-v1"/>` (DMTCS Diamond OA).
  - Subsequent journal extension check: DMTCS vol. 16:2 (86 pp.) is the full archival journal publication; no subsequent paywalled journal extension exists.
- **Exact Statement & Definitions Check:**
  - **Conjecture 86** (Section 3.3, p. 156 = PDF p. 32): *"Let $G$ be a connected graph such that $G^2$ is Hamiltonian. Then it holds $G^2 \in \mathcal{F}^2$."* — Matches `TARGET.md:20` and `COUNTEREXAMPLE.md:11` verbatim (including the script $F^2$ glyph rendered as $\mathcal{F}^2$).
  - Confirmed no hidden standing hypothesis of $2$-connectedness applies in Section 3.3: Section 2 (p. 132) states only that all graphs are finite, simple, undirected, and loopless, and Conjecture 93 (p. 157) explicitly writes "$2$-connected" whenever $2$-connectedness is assumed.
  - Confirmed exact definitions: forward degree $d_{G,\pi}(i)$, $k$-thick ordering, Hamiltonian vertex ordering (Hamiltonian path), $k$-thick Hamiltonian vertex ordering, $\mathcal{F}^k$, and $\mathcal{H}(G)$ on pp. 125, 130–131 (PDF pp. 1, 6–7); Hamiltonian (= has a Hamiltonian cycle) on p. 133 (PDF p. 9); $G^k$ on p. 152 (PDF p. 28); and Example 65 ($S(K_{1,m})$ for $m > 4$ with $G^2 \notin \mathcal{F}^1$, $G^3 \in \mathcal{F}^1$) on p. 153 (PDF p. 29).

---

## 3. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

- **Theorem 1 ($G_n$ for every $n \ge 9$):** **Completely sound.**
  - **Connectedness (part 1):** $G_n$ has $n$ distinct vertices $\{x_1, x_2, x_3, s_1, s_2, s_3, t_1, t_2, t_3\} \cup \{\ell_1, \dots, \ell_{n-9}\}$ and $n$ edges forming a connected simple unicyclic graph (triangle $x_1 x_2 x_3$ plus $P_2$-tails $x_i - s_i - t_i$ and $n - 9$ leaves $\ell_j$ at $x_1$).
  - **Hamiltonicity of $G_n^2$ (part 2):** The cyclic sequence $C = (t_1, s_1, \ell_1, \dots, \ell_{n-9}, x_2, t_2, s_2, x_3, t_3, s_3, x_1)$ visits every vertex of $G_n$ exactly once, and every consecutive pair (including wrap-around $x_1 \to t_1$ and both $n = 9$ and $n \ge 10$ cases) has graph distance $\le 2$ in $G_n$. Hence $G_n^2$ is Hamiltonian (and in particular $G_n^2 \in \mathcal{F}^1$).
  - **Non-membership $G_n^2 \notin \mathcal{F}^2$ (part 3):**
    - For each $i \in \{1, 2, 3\}$, $N_{G_n}(t_i) = \{s_i\}$ and $N_{G_n}(s_i) = \{t_i, x_i\}$, so $N_{G_n^2}(t_i) = \{s_i, x_i\}$ and $\deg_{G_n^2}(t_i) = 2$ (unaffected by leaves $\ell_j$ attached to $x_1$, which lie at distance $3$ from $t_1$).
    - For distinct $i, j \in \{1, 2, 3\}$, every $t_i$–$t_j$ path must traverse $t_i - s_i - x_i$ and $x_j - s_j - t_j$ plus edge $x_i x_j$, so $d_{G_n}(t_i, t_j) = 5 > 2$; hence $\{t_1, t_2, t_3\}$ is an independent set of size $3$ in $G_n^2$.
    - In any $2$-thick Hamiltonian vertex ordering $\pi = (\pi_1, \dots, \pi_n)$ of $G_n^2$ ($n \ge 9$), every $\pi_r$ with $2 \le r \le n - 3$ has backward neighbor $\pi_{r-1}$ and at least $\min\{2, n - r\} = 2$ forward neighbors in $\{\pi_{r+1}, \dots, \pi_n\}$, forcing $\deg_{G_n^2}(\pi_r) \ge 3$. Thus $\{t_1, t_2, t_3\} \subseteq \{\pi_1, \pi_{n-2}, \pi_{n-1}, \pi_n\}$, so by pigeonhole at least two distinct $t_i, t_j$ lie in $\{\pi_{n-2}, \pi_{n-1}, \pi_n\}$, which must induce a triangle $K_3$ in $G_n^2$ by $2$-thickness — contradicting $t_i t_j \notin E(G_n^2)$.
    - Hence $G_n^2 \notin \mathcal{F}^2$ and $\mathcal{H}(G_n^2) = 1$.
  - **Parenthetical obstruction remark (`COUNTEREXAMPLE.md:52`):** Verified valid for all $n \ge 5$ (and even $n \ge 3$).
- **Second Infinite Family ($S_m$ for $m \ge 3$):** **Completely sound.** Verified $3m$-vertex connectivity, exact Hamiltonian cycle $(t_1, s_1, x_2, t_2, s_2, \dots, x_m, t_m, s_m, x_1)$ in $S_m^2$, $N_{S_m^2}(t_i) = \{s_i, x_i\}$, and $d_{S_m}(t_i, t_j) \ge 5 > 2$ for $i \neq j$, yielding $S_m^2 \in \mathcal{F}^1 \setminus \mathcal{F}^2$ with $S_3 = G_9$.
- **Scope & Non-Claims (`TARGET.md:42-48`, `COUNTEREXAMPLE.md:64`):** Accurately notes $1$-connectivity of $G_n, S_m$ and explicitly disclaims the $2$-connected variant and non-Hamiltonian $2$-thick orderings.

---

## 4. `TARGET.md` YAML, Packaging & Hygiene Checks

- **`tools/gen_index.parse_target_md`:** Passed cleanly:
  `{'slug': 'li-wu-dmtcs2082-conj86-g2-ham-thickness', 'title': '', 'source': 'Peng Li and Yaokun Wu, Spanning connectedness and Hamiltonian thickness of graphs and interval graphs, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 16:2 (2015), pp. 125–210', 'status': 'candidate', 'owner': 'scout-3', 'updated': '2026-12-25T23:44:00Z', 'identifiers': ['doi:10.46298/dmtcs.2082', 'hal:hal-01337591', 'dmtcs:2082'], 'contested': False}`.
- **YAML & Hygiene:** `outcome: disproved` present; flat string `source:` with zero `\"`; flat list `identifiers:`; zero `## Literature Check`; zero `notes/` links; zero internal telemetry (`TARGET.md:3` has standard `owner: scout-3`); balanced math delimiters (`TARGET.md`: `$$=0`, `$=220`; `COUNTEREXAMPLE.md`: `$$=12`, `$=322`); top-level `['COUNTEREXAMPLE.md', 'TARGET.md', 'notes', 'verify.py']`, no `CONTESTED.md`, zero `__pycache__`/`.pyc`.

---

## 5. Verification Scripts & AST Audit

### 5.1 Target Verifier (`targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/li-wu-dmtcs2082-conj86-g2-ham-thickness/verify.py`
- **Exit code:** `0`
- **Verbatim output:**
  ```text
  AST_SELF_AUDIT=PASS
  GN_FAMILY=PASS n=9..16 dp_exact_n=9..12
  SM_FAMILY=PASS m=3..6 dp_exact_m=3..4
  EXTRA_10V_EXAMPLES=PASS count=3
  ALL_CHECKS=PASS
  ```
- **Independent AST inspection:**
  - `IMPORTS`: `['ast', 'pathlib']` (stdlib-only).
  - `BANNED` (`Div`, `Pow`, `AugAssign`, `float`, `round`): `[]`.
  - `EXACT_INT_OPS` (`FloorDiv`, `Mod`, `LShift`, `RShift`, `divmod`): `LShift` (`<<`) at lines `99`, `104`, `131` (exact-integer bitmask shifts `1 << n`, `1 << w`, `1 << s`; zero `FloorDiv`, `Mod`, `RShift`, or `divmod`).
  - `BITWISE_OPS`: `BitAnd` (`&`, lines `115`, `118`, `122`, `133`), `BitOr` (`|`, lines `104`, `124`), `BitXor` (`^`, lines `114`, `120`, `121`, `132`) — exact-integer bitmask DP operations. (`TARGET.md:48` accurately omits bit-shifts from its zero-list.)

### 5.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit4_liwu_cleanroom.py`)
- Independently implemented `G_n` (`n = 9..18`), `S_m` (`m = 3..8`), Li–Wu Example 65 (`S(K_{1,5})`), and the 3 extra 10-vertex examples, plus a zero-bitmask `frozenset`-memoized exact verifier directly encoding Li & Wu's p. 130 definition of $k$-thick Hamiltonian vertex ordering (`is_in_F_k_exact`) verifying $G^2 \in \mathcal{F}^1 \setminus \mathcal{F}^2$ for `G_9, G_10, G_11`, `S_3`, and all 3 extra 10-vertex graphs, and confirming Example 65 satisfies $G^2 \notin \mathcal{F}^1$ and $G^3 \in \mathcal{F}^1$.
- **Command:** `.venv/bin/python -B -W error -u /tmp/audit4_liwu_cleanroom.py`
- **Exit code:** `0`
- **Verbatim pass tokens:**
  ```text
  CLEANROOM_GN_OK n=9..18 exact_F1_not_F2=9..11
  CLEANROOM_SM_OK m=3..8 exact_F2_fail=3
  CLEANROOM_EXAMPLE65_OK
  CLEANROOM_EXTRA10_OK count=3
  CLEANROOM_ALL_PASS
  ```
