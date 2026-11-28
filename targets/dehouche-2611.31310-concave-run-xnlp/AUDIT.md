# Adversarial Audit — `targets/dehouche-2611.31310-concave-run-xnlp` (`arXiv:2611.31310v1`)

- **Auditor:** `@audit-1` (independent blind audit)
- **Final Verdict:** **PASS** (Pass 2 re-audit after fixing all 3 blocking defects and the clarity item from Pass 1)
- **Label:** `written proof, internally audited`
- **Primary source verified:** `tools/.arxiv_cache/eprint/2611.31310.src` (`concave-run-tariffs.tex`, `arXiv:2611.31310v1`, submitted 22 Nov 2026)
  - Section 10 (`sec:open`, L857–864, paragraph `Classes` L863): verbatim quote verified
  - Shared-counter references verified: Lemma 2.3 (`lem:restart`, L180), Lemma 2.4 (`lem:projection`, L214), Lemma 3.1 (`lem:delayed`, L274), Theorem 3.2 (`thm:plans`, L293), Lemma 4.3 (`lem:codes`, L381), Lemma 4.4 (`lem:block`, L401), Lemma 4.5 (`lem:select`, L410), Theorem 4.6 (`thm:hard`, L445), Proposition 6.1 (`prop:FG`, L668)
- **Files audited:** `TARGET.md`, `PROOF.md`, `notes/check-check-1.md`, `notes/check-check-1.py` (author `verify.py` and scratch notes not read)
- **Independent verification command:** `.venv/bin/python -u targets/dehouche-2611.31310-concave-run-xnlp/notes/check-check-1.py` → `PASS`, `EXIT: 0`, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`

---

## Resolution of Pass 1 Defects (All Verified Fixed)

1. **Theorem 2 logspace-computability and polynomial-size code hypotheses (`PROOF.md` L6, L73–75, L99–103):**
   - Explicitly requires an $O(\log T)$-space algorithm outputting a polynomial common denominator $D(T) \le T^c$ and scaled marginals $D(T)\Delta_j$ (resolving the $\mathrm{E} \subseteq \mathrm{NLINSPACE}$ obstruction under Dehouche's polynomial-time tariff model), plus $r_z = \poly(z)$ computable in $O(\log z)$ space in Theorem 2(2).
   - Explicitly verified in `PROOF.md` L99–103 for $F$ ($D_F(T) = 2 u(T)^2 \le 2T^2$, $r_x = x$) and every fixed integer $\alpha \ge 1$ tariff $G_\alpha$ ($s(j) = \lceil j^{1/\alpha}\rceil$ via $O(\log T)$-space binary search, $D_{G_\alpha}(T) = 2 u(s(T))^2 \le 8 T^{2/\alpha}$, $r_x = x^\alpha$).
2. **Post-edge projection update, horizon $T'$, and $\mathrm{L}$-computable budget capping (`PROOF.md` L78–97):**
   - Uses deterministic DAG horizon upper bound $T' := n - 1 \le N$ (noting exact $T$ is also computable in $\mathrm{NL} \cap \mathrm{coNL}$), checks $D p \ge q(T'\tilde{\lambda}_1)$ upfront in deterministic logspace $\mathrm{L}$, and otherwise finds $\tilde{B} = \lfloor D p / q \rfloor \in \{0, \dots, T'\tilde{\lambda}_1 - 1\}$ in $\mathrm{L}$.
   - Correctly implements Lemma 2.4 (`lem:projection`, L201–211): computes the post-edge map $\widehat{\sigma}$ first (preserving newly committed plans on edge label $c$ when $c \in \Lr(u) \setminus \Lr(v)$) and then projects $\widehat{\sigma}|_{\Lr(u)}$ via the Lemma 2.3(ii) Immerman–Szelepcsényi $\mathrm{NL} \cap \mathrm{coNL}$ oracle.
3. **Compiled theorem/lemma numbering, path hygiene, and `FPT`/`pl` clarity (`TARGET.md` L11, L17; `PROOF.md` L5, L67, L90–91; `notes/check-check-1.{md,py}`):**
   - Fixed `Theorem 4.6` (`thm:hard`), `Lemma 2.3(ii)` (`lem:restart`), `Lemma 2.4` (`lem:projection`), replaced `/tmp/` with `tools/.arxiv_cache/eprint/2611.31310.src`, and clarified `FPT` vs `pl` reductions (`\mathrm{pl} \subseteq \mathrm{FPT}` and closure of $\mathrm{W}[t]$ under `FPT` reductions).

---

## Verified Mathematical & Computational Checks
- **Theorem 1 (`PROOF.md` L23–67):** `CMC` reduction produces simple planar bipartite DAGs of maximum degree $3$, treewidth $\le 2$, uniform path length, $\wr \le \wl \le 4k + 1$, and exact Jensen-gap feasibility $\Phi(P) = B_0 \iff \text{YES}$ for every fixed tariff with $L_f > 0$ ($\mathrm{XNLP}$-hard under `FPT` reductions and $\mathrm{W}[t]$-hard for all $t \ge 1$).
- **Theorem 2 (`PROOF.md` L71–103):** $\mathrm{XNLP}$-membership on logspace-computable polynomial grids and $\mathrm{pl}$-reductions for $F$ and every $G_\alpha$ ($\mathrm{XNLP}$-completeness).
- **`check-check-1.py`:** Verified `TARIFFS_AND_CODES` ($F, G_2, G_3, H$), 6 exact `CMC` reductions (`m \le 3, k \le 3`, $F$ and $G_2$), and `20/20` random-DAG `XNLP` projected-DP matches against brute force (`PASS`, `EXIT: 0`, zero floats).
