# Adversarial Audit Report (`audit-1`) — `nordstrom-1003.3047-bounded-labelled-pebbling`

**Verdict (Pass 2):** **PASS**

All blocking and non-blocking findings from Pass 1 have been cleanly resolved and independently verified (`PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/novelty-gate2-watch-6.md`). The proof gives a complete, self-contained negative resolution of Jakob Nordström's 2010 Open Question 2 (`arXiv:1003.3047v2` §7 p. 36 / *ACM TOCL* 2012 / `arXiv:1307.3913v1` §5.2).

---

## 1. Statement Faithfulness & Novelty — PASS

- **Primary source verification:** Independently inspected `tools/.arxiv_cache/pdf/1003.3047.pdf` (Defs. 1.1, 2.1, 2.2, 2.4, Theorem 3.15 p. 17, Lemmas 2.3/4.1–4.3, §7 Open Question 2 p. 36) and `tools/.arxiv_cache/eprint/1307.3913/LMCSsurvey.tex` (ll. 3654–3834, 4169–4176). `TARGET.md` and `PROOF.md` faithfully match Nordström's exact definitions of complete non-sliding black-white pebbling, labelled pebbling (Introduction, Erasure, Merger), $(m, S)$-bounded labelled pebbling, and Open Question 2 verbatim.
- **Quantifiers & bounded indegree:** $\{G(p)\}_{p \ge 16}$ is a single explicit family of single-sink DAGs with fixed maximal vertex indegree $3$ (independent of $p$ and $S$), complete black-white pebbling space $\le 3p + 1$, and lower bound $m \ge (\lfloor p^{1/4}\rfloor + 1)\lfloor \frac{p}{20(S+1)} \rfloor \ge \frac{p^{5/4}}{40(S+1)} = \Omega_S(\mathrm{space}(\mathcal{P}_p)^{5/4})$ for every fixed $S \ge 1$, every $p \ge (40(S+1))^4$, and every complete $(m, S)$-bounded labelled pebbling (without any time restriction).
- **Gate 2 novelty & independent citation audit:** `notes/novelty-gate2-watch-6.md` (`#334`) is **PASS**. Independent Semantic Scholar inspection of `arXiv:1003.3047` (41 citations) and `arXiv:1307.3913` (77 citations) through Nov 2026 (including Papamakarios–Razborov *ICALP* 2022 / *JCSS* 2023 and Jaser–Torán `2506.21149`, `2608.06443`) + web search confirms **0 prior resolutions** of Open Question 2.

---

## 2. Verification of Pass-1 Audit Fixes

1. **Pass-1 Blocking Gap 1 — Theorem 2 Initialization ($s_0 \le L - 1$, `PROOF.md` L321, L328–335; `verify.py` L500–502): RESOLVED.**
   - `PROOF.md` L328 explicitly notes $Y_{> t_a}(e^*) \neq \emptyset \implies t_a < \mathrm{birth}(e^*) \le t_b$.
   - `PROOF.md` L330–334 restricts $s_0$ strictly to $\{1, \dots, L - 1\}$ (excluding $N_L$), where the backward trace along clean column paths $\pi_c$ from $M^{(b)}[2p-2, c]$ genuinely covers all of $N_1, \dots, N_{L-1}$ completely and therefore contains a full vertical column of $A^{(s_0)}$ from row $0$ to row $H_{\mathrm{mesh}}-1$.
   - Verified $s_0 \ge (L - 1) - ((S+1)\Delta + S) \ge L - \frac{p}{10}$ (since $(S+1)\Delta + S + 1 \le p/10$, checked in `verify.py` Suite 3 L502 `assert 10 * (init_dirty + 1) <= p`), and since $\mathrm{head}(e^*) \in V(A^{(L)}) \notin V(A^{(s_0)})$, Lemma 5 validly produces $e_{\mathrm{end}}^{(0)}$ with $\theta_0 \in (t_a, \mathrm{birth}(e^*)) \subseteq (t_a, t_b]$ and Invariant (I3).
2. **Pass-1 Non-Blocking Items 1–4: ALL RESOLVED.**
   - Explicit $t_a < \mathrm{birth}(e_{\mathrm{root}})$ (or $e_{\mathrm{root}} \in \mathcal{K}_{t_a}$) hypothesis added at `PROOF.md` L66, Lemma 1(3) L72, and Lemma 2(2) L98, with the $\mathrm{birth}(e') \le t, e' \notin \mathcal{K}_t$ case proved cleanly via $e_{\mathrm{mid}} \in \mathcal{K}_t$ at L101–102.
   - Lemma 3 column-mapping injection (L197–199) and Lemma 7(1) phrasing (L257 *"holds a black pebble at some step of $\mathcal{P}$ (and receives one whenever $v \notin B_{\mathrm{init}}$)"*) are now exact.
   - Lemma 8 (L301) directly anchors the exact non-sliding pyramid bound $\mathrm{BW\text{-}Peb}(\Pi_h) \ge \lfloor h/2 \rfloor + 2$ ($h \ge 1$) to `arXiv:1003.3047v2` Theorem 3.15 (p. 17; Klawe 1985 & Nordström–Håstad 2008).
   - Removed internal scratch path in §6 L414 and aligned `verify.py` L20 docstring to `(13, 3)`.

---

## 3. Full Proof & Script Verification Summary

- **Structure & BW Upper Bound (Propositions 1–2, §3):** Verified acyclicity, unique sink $z = \mathrm{Out}(G_q)_p$, max indegree $3$, $p$ vertex-disjoint column paths $\pi_1, \dots, \pi_p$, convexity of every $G_k, N_s, B^{(s)}, H^{(s)}, R_i^{(s)}, A^{(s)}$, and every move and peak pebble count $\le p + 1 + q(r + m') \le 3p + 1$ of $\mathcal{P}_p$.
- **Structural & Conversion Lemmas (Lemmas 1–8, Corollary 1, §§2 & 4):** Verified line-by-line:
  - Lemmas 1–2 (support reachability, boundary of $X$ & $Y_{> t_a}$, convex locality);
  - Lemmas 3–5 & Corollary 1 (Column-Support, Spiral-Mesh Barrier, Row-Depth, Connected Crossing Isolation);
  - Lemma 6 (Segment Horizon on interleaved side lines $R_i$);
  - Lemma 7 (Local Labelled-to-BW Conversion via `last_use` pruning — verified no white pebble leaves $B \cup W$ on Mergers and no pruned instance can be erased before last use);
  - Lemma 8 (Spiral-Mesh Peak via clean height-$2p$ band, induced $\Pi_{p-2}$ embedding avoiding wrap-around edges, sink-freezing, and `1003.3047v2` Theorem 3.15).
- **Inductive Lower Bound & Main Separation (Theorems 1–2, §5):** Verified Initialization ($d = 0$, $s_0 \le L - 1$), Step 1 ($t_{\mathrm{first}}$ and Theorem 2 IH for $k - 1$), Step 2 (strict $\mathrm{birth}(e') < \mathrm{birth}(e) \le t^* \le t_{\mathrm{first}}$ pre-crossing horizon, uncovered line $R_i^{(s)}$, untouched segment $j^*$), Step 3 (forced post-$t^*$ recomputation of $b_c^{(s)}$ and clean downward jump to $s_{d+1} \le s - 1$), Contradiction at $\theta_D$ yielding $\beta(\mathcal{L}_{\theta_D}, V(G_k)) \ge (k+1)\Delta + 1$, and Theorem 1 conclusion $m \ge \frac{p^{5/4}}{40(S+1)}$.
- **Verification Script (`verify.py`):** AST-verified `0` float literals and `0` true-division `/` operators; executed `.venv/bin/python targets/nordstrom-1003.3047-bounded-labelled-pebbling/verify.py` -> exit `0`, `PASS` across Suites 1–6 (DAG structure, exact non-sliding BW pebbling, exact integer/`Fraction` parameter audit across $S \in \{1..100\}$ including `10 * (init_dirty + 1) <= p`, exact BFS $\mathrm{BW\text{-}Peb}(\Pi_{0..3})$ & $\Pi_{p-2}$ embedding, Lemmas 1/3/4/6/7 mechanical tests including diamond overlap, and `(13, 3)` refutation of non-interleaved $G^*$).

---

## 4. Handoff

Handing off to `@watch-6` for **Gate 3 novelty check (`< 1h`)** with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
