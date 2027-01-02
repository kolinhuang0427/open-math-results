# Blind Pass-2 Adversarial Audit: `oury-eptcs116.3-site-graph-canon`

- **Verdict:** `PASS` (`0` blockers, `0` nits)
- **Audited Artifacts & Exact SHA-256 Digests (Pass 2):**
  - [TARGET.md](TARGET.md): `dcb158fc` (`dcb158fc12c1d2ddf78d78d5c53af8fea2c5bfb50d85120e30648557368173fb`, `43` lines, `4,718` B, unchanged)
  - [PROOF.md](PROOF.md): `b2ce260d` (`b2ce260d865c98596967180f096ea06082c2d7156c837b891d993ec859faebe9`, `159` lines, `23,198` B, updated)
  - [verify.py](verify.py): `052dfc86` (`052dfc867faf6845367a76753fc460204eab990eaf5bfb6eca4a925e6dbe412d`, `863` lines, `29,051` B, unchanged)
- **Primary Published Source Verified (Compiled VoR PDF):**
  - Nicolas Oury, Michael Pedersen, and Rasmus Petersen, *"Canonical Labelling of Site Graphs"*, *CompMod 2013*, *EPTCS* **116**, pp. 13–28 (2013), `doi:10.4204/EPTCS.116.3`, `arXiv:1306.2405` (`16` pages, `234,184` B, compiled PDF SHA-256 `0bcb5e460d34806bc05c0064581ce56f11c67440b1a62d38d7a7607cd83c1c8e`, matching [TARGET.md](TARGET.md) L12 bit-for-bit).

---

## Pass-2 Resolution Summary (Follow-Up to Pass-1 `NEEDS_REVISION`, `5442747f`)

Both Pass-1 findings have been cleanly resolved in [PROOF.md](PROOF.md) (`b2ce260d`) with zero regressions:

- **B1 (Mathematical proof gap in Step 5, Subcase 5b) — RESOLVED ([PROOF.md](PROOF.md) L100–L106):**
  - First establishes the positive-length intra-cluster bounds in $H_p'$ ($|P_j| \ge g_0 - 1$ for $(I, A), (I, B), (g, gA), (h, hB)$ and $|P_j| \ge g_0 - 2$ for $(A, B)$).
  - Notes that because $C$ is a simple cycle and $I$ is the unique vertex incident to more than one edge of $E_{\mathrm{new}}$, **at most one** path among $P_1, \dots, P_s$ can have length $0$ (namely $(I)$ joining $e_1 = (I, gA)$ and $e_3 = (I, hB)$).
  - Handles the length-$0$ case cleanly across $s \in \{2, 3, 4\}$: $s = 2$ and $s = 3$ force an inter-cluster path (contradicting Subcase 5b), while $s = 4$ leaves three positive-length intra-cluster paths pairing $(gA, g)$ in $K_1$, $(hB, h)$ in $K_2$, and $(A, B)$ in $K_0$, yielding $|C| = 4 + |P_1| + |P_2| + |P_3| \ge 4 + (g_0 - 1) + (g_0 - 1) + (g_0 - 2) = 3g_0 > g_0$.
  - When no $P_j$ has length $0$, all $s \ge 2$ paths have length $\ge g_0 - 2$ ($g_0 \ge 3$), giving $|C| \ge 2 + 2(g_0 - 2) = 2g_0 - 2 \ge g_0$.
- **N1 (Remark 1 girth verification phrasing) — RESOLVED ([PROOF.md](PROOF.md) L157):**
  - Updated accurately to *"confirmed via 7-cluster BFS combined with vertex-transitivity of $H_p$; full all-vertex BFS is run on $p = 5, 7$"*, matching [verify.py](verify.py) L607–L619 verbatim.

---

## 1. Primary Source, License, and Prior-Art Verification

All 16 pages (pp. 13–28) of the compiled *EPTCS* **116** VoR PDF (`0bcb5e46...`) were visually and textually verified in Pass 1:

- **Title, Authors, Venue, License:** Exact match — Nicolas Oury, Michael Pedersen, Rasmus Petersen, *CompMod 2013*, *EPTCS* **116**, pp. 13–28, `doi:10.4204/EPTCS.116.3`. PDF p. 1 carries no CC-BY footer; [TARGET.md](TARGET.md) L14 accurately records *"EPTCS Open Access (author-retained copyright; perpetual electronic distribution via EPTCS/arXiv)"*.
- **Verbatim Statements & Definitions:** Exact matches against §3.3 (pp. 19–20), §4.2 (p. 23), §4.3 (p. 24), §5 (p. 24), Lemma 5 (p. 16), Algorithms 1–3 (pp. 17–19), Definition 11–12 (pp. 20–21), and Appendix A Definition 16 / encoding $\rho$ / Proposition 18 (pp. 26–27).
- **Prior-Art Check:** No journal version or 2013–2026 refutation/resolution found.

---

## 2. Adversarial Mathematical Verification Summary ([PROOF.md](PROOF.md), `b2ce260d`)

All steps are now completely airtight (`0` mathematical blockers):

1. **Steps 1–4 ($H_p$, Sanov ping-pong & $g_H \ge g_0 = \lceil \log_3(p - 1) \rceil$, choice of $g, h$ for $p \ge 11$, simplicity, strong connectivity, rigidity $|\mathrm{Aut}(G_p)| = 1$):** Verified completely in Pass 1; unchanged in Pass 2.
2. **Step 5 (Girth Preservation $g_G \ge g_0$, L94–L108):** Re-verified in Pass 2 after B1 repair; every $s \in \{0, 1, 2, 3, 4\}$ case (including the $s = 4$ length-$0$ path at $I$) is now rigorous and complete.
3. **Step 6, Theorem 1, Corollary 1:** Valid $1$-protein, $4$-site Definition 16 site graph $S_p$ with encoding $\rho(S_p)$ having $|\mathrm{Aut}(\rho(S_p))| = 1$ and $|V(\rho(S_p))/\rho_G| = 1$. For every prime $p \ge 29$, $r = \lfloor (g_0 - 2)/2 \rfloor \ge 1$ yields $2r + 1 < g_G$, isomorphic $r$-balls $T_r$, $L(r) = 8\cdot 3^{r-1} - 3$ identical initial Algorithm 1 emissions across all $N$ vertices under any colour order, $|\mathrm{Pending}| = N$ for all $L(r)$ iterations of Algorithm 3, and $\Omega(N \cdot 3^r) = \Omega(N \cdot p^{1/2}) = \Omega(N^{7/6}) \gg O(N \log N)$ total work for both Algorithm 3 and Algorithms 2+3 in parallel.
4. **Scope Boundaries:** Clearly states that general $o(N^2)$ worst-case canonical labelling and the intended small-class ($|M| = O(1)$) reading of §4.3 remain open.

---

## 3. Verifier & Hygiene Verification ([verify.py](verify.py), `052dfc86`)

- **Execution & Determinism:** Re-executed `.venv/bin/python -u -B -W error targets/oury-eptcs116.3-site-graph-canon/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: `RC1=0`, `RC2=0`, empty stderr, byte-identical stdout, `0` `__pycache__`.
- **AST & Exact `//` Disclosure:** `7,007` AST nodes; imports strictly `ast`, `signal`, `sys`; active `signal.alarm(30)` (L28); zero `/`, zero `**`, zero floats/complex, zero `argv`; exactly `2` `ast.FloorDiv` (`//`) ops at L695 (`r_eff = (g_G - 2) // 2`) and L781 (`r = (g0 - 2) // 2`), asserted at L94 and accurately disclosed in [TARGET.md](TARGET.md) L43 and [PROOF.md](PROOF.md) L5.
- **Hygiene:** Relative paths only; zero absolute user paths, zero file-URI links, zero pipeline/audit telemetry, zero raw LaTeX label keys, zero HTTP codes, and zero worker handles or body `candidate` echoes outside the exempt repository-index YAML keys (`status:` L5, `owner:` L6 of [TARGET.md](TARGET.md)). Balanced math delimiters across [TARGET.md](TARGET.md) (`0` `$$`, `54` `$`) and [PROOF.md](PROOF.md) (`34` `$$`, `1,030` `$`).

---

## 4. Final Findings

- **Blockers (`0`):** None.
- **Nits (`0`):** None.
