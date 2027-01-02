# Independent Blind Audit — Pass 2

- **Target:** `targets/brutsch-thomas-eptcs2016-baire-games/`
- **Verdict:** **PASS** (`0` blockers, `1` minor optional deferred nit)
- **Prior Pass:** Pass 1 `NEEDS_REVISION` (prior `AUDIT.md` SHA8 `680d9f04`)
- **OpenAlex credits used:** `0`

## 1. Audited Artifacts & Exact Digests

| File | SHA-256 (first 8) | Full SHA-256 | Size / Lines | Notes |
| --- | --- | --- | --- | --- |
| `TARGET.md` | `50955822` | `50955822500fe23ce1be203986418c667e0501e3af2f4f9a59e473e2c75bea39` | `3,286` B / `42` lines | Updated from Pass 1 (`*EPTCS* **220**` citation on line 42) |
| `PROOF.md` | `dbdb581a` | `dbdb581af6c4349e7a4d67a3d93eaa2710bf8bac1ec58426073dd8f8080b7ee2` | `45,772` B / `242` lines | Patched Section 3 (`L_0^*`, Witness Realizability Lemma, `Refresh*`, Theorem 2), N1, N2 |
| `verify.py` | `144f950b` | `144f950b94119892f12d3a45745f51d9071651bf150ad9e161e69648af710c2` | `29,209` B / `774` lines | Unchanged from Pass 1; `5,509` AST nodes; `1` exact `ast.FloorDiv` (`//`) at line `116` |

## 2. Primary Source & Problem Fidelity (Confirmed from Pass 1)

- **Conference Version of Record:** Benedikt Brütsch and Wolfgang Thomas, *"Playing Games in the Baire Space"*, *Cassting'16/SynCoP'16*, *EPTCS* **220**, pp. 13–25 (2016), `doi:10.4204/EPTCS.220.2`, `arXiv:1608.00653` (13 pp., PDF SHA-256 `d9eab03654703d0bc0a75b4ee4213a41bd8df8c951e605168dc360daaa7bf289`, CC-BY license on p. 1 footer; Open Items 1 and 2 verified verbatim on p. 23).
- **Journal Version:** Benedikt Brütsch and Wolfgang Thomas, *"Solving Infinite Games in the Baire Space"*, *Fundamenta Informaticae* **186**(1–4), pp. 63–88 (2022), `doi:10.3233/FI-222119`, `doi:10.46298/fi.8743`, `arXiv:2111.10881` (26 pp., PDF SHA-256 `9a275ab44f97a494f7d9ef8effe0b02c64c1b99a93e2afebbf3243c65e676db1`), confirming that the complexity bounds and MSO-free construction for finite-memory strategies over $\mathbb{N}^\omega$ remain open.
- Both `TARGET.md` and `PROOF.md` faithfully match the formal setup and open items of the VoR and journal article.

## 3. Pass-2 Verification of Pass-1 Findings

### B1 (Pass-1 Blocker) — RESOLVED COMPLETELY

Pass 1 identified a genuine soundness gap in Section 3 of `PROOF.md`: tracking the memory-token height only up to status threshold $L_0$ allowed witness triples $(r_i, r_m, r_{\mathrm{diff}})$ with $r_i > L_0$ and $\mathrm{cmp} = \text{`>'}$ to be unrealizable by any actual height $i$ when $i = L_0 + 1$ (or when $i'' = 2L_0 + L$ with $r_m = L_0 + 1, r_{\mathrm{diff}} = L_0 + 1$), breaking the backward direction of Theorem 2.

In Pass 2 (`PROOF.md` lines 136–204), this gap is repaired cleanly and completely:

1. **Raised status threshold, projection, and Witness Realizability Lemma (`PROOF.md` lines 136–154):** Defines $L_0^* := 2L_0 + L$, $S^* := \{0, \dots, L_0^* + L\}$, and $\mathrm{st}^*(x) \in S^*$, together with the canonical projection $\pi : S^* \to S$ satisfying $\pi(\mathrm{st}^*(x)) = \mathrm{st}(x)$ for all $x \in \mathbb{N}$. The witness relation $R^* \subseteq Q \times S^* \times S^2 \times \{<, =, >\} \times E'$ uses $\mathrm{st}^*(i)$ for the memory-token height and $\mathrm{st}(m), \mathrm{st}(|i - m|)$ for the current height and gap. Every case of the Witness Realizability Lemma was verified line by line:
   - $r_i^* \le L_0^*$ forces exact $i = i'$, so any witness $(i', m')$ already has the exact height $i$.
   - $\mathrm{cmp} = \text{`='}$ forces $m' = i'$ and both in the same status class, directly realizable at $m = i$.
   - $\mathrm{cmp} = \text{`<'}$ allows shifting above $L_0$ preserving $m - i = m' - i'$ (or congruence modulo $L$), preserving both $\mathrm{st}(m)$ and $\mathrm{st}(m - i)$.
   - $\mathrm{cmp} = \text{`>'}$ with $r_i^* > L_0^* = 2L_0 + L$:
     - First proves the case $r_m \le L_0$ and $r_{\mathrm{diff}} \le L_0$ is impossible, since $i' = m' + (i' - m') \le 2L_0 < L_0^*$ contradicts $r_i^* > L_0^*$.
     - Subcase $(r_m \le L_0, r_{\mathrm{diff}} > L_0)$: fixes exact $m = r_m$ and gets $i - m \ge (L_0^* + 1) - L_0 = L_0 + L + 1 > L_0$ with $(i - m) \equiv i' - m' \pmod L$, matching $\mathrm{st}(i - m) = r_{\mathrm{diff}}$.
     - Subcase $(r_m > L_0, r_{\mathrm{diff}} \le L_0)$: fixes exact gap $i - m = r_{\mathrm{diff}}$ and gets $m = i - r_{\mathrm{diff}} \ge (L_0^* + 1) - L_0 = L_0 + L + 1 > L_0$ with $m \equiv i' - (i' - m') = m' \pmod L$, matching $\mathrm{st}(m) = r_m$.
     - Subcase $(r_m > L_0, r_{\mathrm{diff}} > L_0)$: picks $m \in \{L_0 + 1, \dots, L_0 + L\}$ congruent to $m' \pmod L$; then $i - m \ge (L_0^* + 1) - (L_0 + L) = L_0 + 1 > L_0$ and $(i - m) \equiv i' - m' \pmod L$, simultaneously matching both $\mathrm{st}(m) = r_m$ and $\mathrm{st}(i - m) = r_{\mathrm{diff}}$.
   - **Independent computational check:** Exhaustively verified the Witness Realizability Lemma in Python across all $(r_i^*, r_m, r_{\mathrm{diff}}, \mathrm{cmp})$ and all $i$ with $\mathrm{st}^*(i) = r_i^*$ for $(L_0, L) \in \{(3, 2), (5, 3), (5, 4), (7, 6)\}$ (`WITNESS_REALIZABILITY_EXHAUSTIVE=PASS`), including explicit checks blocking both Pass-1 counterexamples.
2. **`Refresh*(h_mod)`, macro-transitions, and priority assignment (`PROOF.md` lines 155–189):**
   - `Refresh*(h_mod)` pops up to $L_0^* + 1$ times to recover exact height $\le L_0^*$ or the pair $(> L_0^*, h_{\mathrm{mod}})$ in $O(L_0^* L)$ control states.
   - `Case "0"` and `Case "I"` properly check transitions against $R^*$ and update the pushdown stack cleanly.
   - `Case "M"` properly handles all three comparison branches: `cmp =` (height unchanged, apply $+k$, run `Refresh*`), `cmp <` (initializes $s_h := \pi(r_i^*)$ and increments upward, then applies $+k$ and runs `Refresh*`), and `cmp >` (when $r_m \le L_0$, pops $r_m$ times to verify $h = 0$, pushes $r_m + k$, and sets exact $r_{\mathrm{new}}^* := r_m + k \le L_0 + B < 2L_0 < L_0^*$; when $r_m > L_0$, pops $L_0 + 1$ times without hitting zero, pushes $(L_0 + 1) + k > 0$, and runs `Refresh*` with $(r_m + k) \bmod L$).
3. **Theorem 2 proof and complexity bounds (`PROOF.md` lines 191–204):**
   - Theorem 2 explicitly invokes the Witness Realizability Lemma for `t in {"0", "I"}` and for divergence outcomes `e in {diverge_win, diverge_lose}`.
   - Control-state bound is updated accurately: $|S^*| = 2L_0 + 2L + 1 = O(L_0 + L)$ and $|Q_{\mathcal{P}}| = O(n(L_0 + L)^7 L_0^*) = 2^{2^{O(n \log n)}}$, preserving the `2EXPSPACE` (Serre 2006) and `3EXPTIME` (Walukiewicz 2001) upper bounds without regression.
   - Sections 1, 2, 4, and 5 were re-checked for any downstream dependence on $L_0$ vs. $L_0^*$; no regressions or mismatches exist.

### N1 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- Updated *Fundamenta Informaticae* volume from `185` to **186**(1–4), pp. 63–88 (2022) / *FI* **186** at `PROOF.md` lines 14, 16, and 240. Zero occurrences of `185` remain.

### N2 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- `PROOF.md` line 130 now accurately bounds the boundary zones and short blocks (*"across the boundary zones and any short blocks (at most $3(2\hat\ell_0 + 1) + 2L_0 = O(B)$ rows total)"*).
- `PROOF.md` line 224 now explicitly handles the $m_j = 0$ boundary in Theorem 3 (*"Step $\downarrow$ once from row $m_j + 1$ to row $m_j$ (landing at `#` if $m_j = 0$, since row $1$ is the first $\bot$)"*).

### N3 (Pass-1 Minor Nit) — PARTIALLY RESOLVED (`1` Optional Deferred Nit)

- **Resolved:** `TARGET.md` line 42 updated the informal label `BT16` to `*EPTCS* **220**`.
- **Optional Deferred Nit (non-blocking):** `verify.py` (`144f950b`) was left unchanged without adding an automated Suite 3 test for the new Witness Realizability Lemma in Section 3. Because the lemma's proof in `PROOF.md` is elementary, complete, and was independently verified exhaustively across multiple $(L_0, L)$ pairs during this audit, omitting an extra test suite in `verify.py` is purely optional and non-blocking.

## 4. Verification Script Re-Execution & Determinism

Re-executed `verify.py` (`144f950b`) under `.venv/bin/python -u -B -W error` across two distinct hash seeds:

- `PYTHONHASHSEED=1`: `RC=0`, empty stderr.
- `PYTHONHASHSEED=2`: `RC=0`, empty stderr, stdout byte-identical to `PYTHONHASHSEED=1`.
- AST inspection confirms `5,509` AST nodes and `1` exact `ast.FloorDiv` (`//`) operation at line `116` (`return (a // igcd(a, b)) * b`, computing exact integer LCM), matching the disclosures in `TARGET.md` line `42` and `PROOF.md` line `4`.
- Zero `__pycache__` directories created.

## 5. Hygiene & Formatting Check

- **Internal/process leakage:** Clean across `TARGET.md` (exempt YAML frontmatter only), `PROOF.md`, and `verify.py`.
- **Paths & links:** Zero local filesystem paths, zero file-URI links, zero at-mentions.
- **Math delimiters:** Balanced across all files (`TARGET.md`: `$$=0`, `$=14`; `PROOF.md`: `$$=28`, `$=2,056`).
- **Workspace cleanliness:** Zero `__pycache__` directories and zero stray temporary files in the target directory.

## 6. Final Verdict

**PASS** (`0` blockers, `1` minor optional deferred nit). All mathematical claims (Theorems 1–4 and the Section 3 Witness Realizability Lemma), source citations, complexity bounds, and computational checks are airtight and ready to accept.
