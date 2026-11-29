# Adversarial Audit — `targets/stewart-cs0112002-npsb-npsa-hierarchy/`

- **Auditor:** `audit-2`
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-29T22:31:00Z`
- **Primary Source Verified Directly:**
  - Iain A. Stewart, *"Program schemes with binary write-once arrays and the complexity classes they capture"*, `arXiv:cs/0112002v1` (`tools/.arxiv_cache/eprint/cs_0112002/FullVersionRewrite.tex`): §2 (`L225–400`, finite structures of size $\ge 2$, vectorized Lindström logics $(\pm\Omega)^*[\mathrm{FO}]$, positive fragment $\Omega^*[\mathrm{FO}]$, built-in successor), §3 (`L450–692`, `NPSA(m)`, `NPSB(m)`, `Definitions \ref{NPSA2m}`, `\ref{NPSA2m-1}`, `Theorem \ref{NPSAmain}`), §4 (`L786–1141`, `Definition \ref{partPetri}`, `Theorem \ref{NPSB(1)=Omega_b}`, `Corollary \ref{Omegab=NPSB}`, `Lemma \ref{CUBinNPSB}`), §5 (`L1200–1260`, `Theorem \ref{NPSBs}`, `NPSB^p`), §6 (`L1515–1638`, $\Omega_a$, `Corollary \ref{maincor}`, `Proposition \ref{infhier}`), §7 (`L1640–1703`, verbatim Open Questions 1 & 2).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/novelty-gate2-watch-1.md`.
- **Verdict:** **PASS (Pass-1)** — Statement faithful to primary source, all proofs (Theorems 1, 1A, 2 and Lemmas 3.2–3.5, 4.1) survive adversarial line-by-line inspection with zero gaps, `verify.py` exact suites pass with zero floats, and Gate 2 novelty is clear (`notes/novelty-gate2-watch-1.md`).

---

## 1. Statement Faithfulness & Scope Audit

- **Open Question 1 (`FullVersionRewrite.tex` L1649–1654):** Verbatim quote matches primary source. Theorem 1 unconditionally proves $\mathrm{NPS}(m+1) \not\subseteq \mathrm{NPSA}(m)$ for every $m \ge 1$ (even restricted to finite rooted trees $\mathcal{T}_{m+2}$ of size $\ge 2$ over $\sigma = \langle E, C \rangle$), settling strict properness at every level for **both** $\mathrm{NPSB}$ and $\mathrm{NPSA}$.
- **Open Question 2 (`FullVersionRewrite.tex` L1680–1702):** Verbatim quote matches primary source. Theorem 2 unconditionally resolves the $\Omega_b^*[\mathrm{FO}]$ half (`Question 2(b)` & `cs/0112002v1` L1692), and `TARGET.md` / `PROOF.md` transparently bound the `L1692` attribution to `arXiv:cs/0112002v1` (noting *JLC* 19(1):217–242 full text is paywalled) while leaving unordered Question 2(a) ($\mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE} \stackrel{?}{\implies} \mathrm{NPSB} = \mathrm{NPSA}$) and $\Omega_a^*[\mathrm{FO}] \stackrel{?}{=} \mathrm{NPSA}$ explicitly open.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **WQO & $\mathrm{FO}_q$-Preserving Embedding (`Definition 3.1`, `Lemma 3.2`, `PROOF.md` L83–132):**
   - Verified reflexivity, transitivity (both $< K$ bijection and $\ge K$ injection regimes, including edge case $K = 0$ and height-$0$ trees inside $\mathcal{T}_{h, r}$), and WQO via induction on $h$, finite constant partitions, threshold vectors, Dickson's Lemma, and Higman's Lemma.
   - Verified static induced embedding $\pi : (T_1, \bar{a}_1) \hookrightarrow (T_2, \bar{a}_2)$ (constructed independently of $\bar{v}$) and $q$-round EF winning strategy for $(T_1, \bar{a}_1, \bar{v}) \equiv_q (T_2, \bar{a}_2, \pi(\bar{v}))$ for all $\bar{v} \in |T_1|^k$: for $|\mathcal{C}_\theta(T_1)| < K$ all subtrees are pre-paired bijectively; for $|\mathcal{C}_\theta(T_1)| \ge K$, at most $k$ subtrees carrying coordinates of $\bar{v}$ are pre-paired injectively via $\phi_\theta$, leaving $\ge K - (k + t - 1) \ge 1$ unpaired subtrees of type $\theta$ on both sides in round $t \in \{1, \dots, q\}$, each preserving child-root constant $C^W$ and hence parent edge $(C^T, \mathrm{root}(W))$.
2. **Bounded-Height Tree Collapse (`Lemma 3.3`, `Theorem 1A`, `PROOF.md` L133–202):**
   - Verified `(c_0, c_1)` parameter handling covers both inherited and independently $(0, max)$-invariant test semantics (`L61`).
   - Verified Claim A (static mirroring): injectivity of $\pi$ prevents index collisions on arbitrary array writes `A[y_1,...,y_d] := y_0`, and all variables/constants stay within $\pi(|T_1|)$ so unmapped array entries are never read.
   - Verified Claim B ($\preceq_{\mathcal{L}}$ coarsens $\sqsubseteq_{h, k+q}$, hence WQO on $\mathcal{T}_{h, r+2}^{\neq}$) and Claim C (minimal basis formula $\Theta_{M_\ell} \in \Sigma_{2j-1}(\mathrm{FO})$, including $t=0$, $j=1$, and $j \ge 2$ pulling existential blocks out of negative literals $\neg\varphi_i \in \Sigma_{2j-2}(\mathrm{FO})$ into $\exists u_1 \dots \exists u_{N_\ell}$, leaving a $\Pi_{2j-2}$ matrix).
   - Verified converse inclusion $\Sigma_{2r-1}(\mathrm{FO}) \subseteq \mathrm{NPS}(2r-1)$ and $\Pi_{2r}(\mathrm{FO}) \subseteq \mathrm{NPS}(2r)$ (`L189–200`): traced the pure-`while`, array-free $(z_1, z_2)$ gadget line by line; confirmed $l = p + 2 \ge 2$ input-output variables, zero modification of free variables, strict $(0, max)$-invariance at every nesting depth, and dummy universal variable handling for $q = 0$ (`L199`).
3. **Alternating Block Pebble Game & Hierarchy Separation (`Lemmas 3.4–3.5`, `Theorem 1`, `PROOF.md` L203–247):**
   - Verified `Lemma 3.4` soundness (negation preserves per-block quantifier bound $p$; root-padding of shorter tuples $s \le p$ works cleanly).
   - Verified `U_k(N), V_k(N) \in \mathcal{T}_{k+1}$ (heights $\le k+1$, sizes $\ge 2$), downward locality of $\Theta_k$, and `Lemma 3.5` constructive Duplicator strategy: checked outer/inner round parity synchronization ($t_0$ even $\implies r = t - t_0 + 1$ matches Spoiler's side identically in every subsequent round $t \le k+1$, running $k + 2 - t_0 \le k$ subgame rounds), root-padded advancement for $s \in \{0, \dots, p\}$ coordinates per branch, and branch budget $(k+1)p < N$.
   - Verified `Theorem 1` deduction ($\Theta_{2r}(C) \in \mathrm{NPS}(2r) \setminus \mathrm{NPSA}(2r-1)$ and $\Theta_{2r+1}(C) \in \mathrm{NPS}(2r+1) \setminus \mathrm{NPSA}(2r)$ on $\mathcal{T}_{m+2}$).
4. **Positive-Fragment Negation Gadget & $\Omega_b^*[\mathrm{FO}]$ Collapse (`Lemma 4.1`, `Theorem 2`, `PROOF.md` L250–290):**
   - Verified syntax of $\mathrm{Not}(\alpha)(\mathbf{y})$ against `FullVersionRewrite.tex` L266–326: vectorization $k = 2$, exact tuple arities ($2, 2, 4, 6, 8$), no $\Omega_b$ inside any negation sign (only atomic inequalities $c \neq d, c \neq c$), and $\alpha(\mathbf{y})$ appearing positively in $\psi_Q$.
   - Verified semantics against `Definition \ref{partPetri}` (`L786–814`): on $|{\cal A}| \ge 2$ with $c \neq d$, $p_C = (c,c), p_D = (d,d), r = (c,d), s = (d,c)$ are pairwise distinct; when ${\cal A} \models \alpha(\mathbf{y})$, $s \in Q^{\cal P}$ disables the sole $T_3$-tuple $(p_C, p_D, r, s)$ because `L805` requires $j \notin Q$, so ${\cal P} \notin \Omega_b$; when ${\cal A} \not\models \alpha(\mathbf{y})$, $s \notin P^{\cal P} \cup Q^{\cal P}$ enables $(\{p_C, r\}, \{p_D, s\})$ moving a token from $p_C$ to $p_D$ in one step, so ${\cal P} \in \Omega_b$.
   - Verified Theorem 2(1)–(3) against `Corollary \ref{Omegab=NPSB}` (`L1094–1107`), `Lemma \ref{CUBinNPSB}` (`L1113–1141`), `Theorem \ref{NPSBs}` (`L1216–1218`), and `Theorem \ref{NPSAmain}` (`L677–692`), noting that `L284–285`'s unordered-to-ordered and free-variable transfers follow directly from `FullVersionRewrite.tex` L316–318 (free variables treated as adjoined constants) and L1685–1690 (restricting a class over all signatures to signatures with $succ, 0, max$).

---

## 3. Computational & Novelty Verification

- **Re-executed `verify.py`:** `.venv/bin/python -u targets/stewart-cs0112002-npsb-npsa-hierarchy/verify.py` exited `0`, Suites 1–4 `PASS`. Independent AST check confirmed `floats: []`, `float_calls: []`, `truedivs: []`. Inspected `verify.py` implementation directly: it tests the exact tree families, pure-`while` $\mathrm{NPS}(k)$ operational semantics, exact minimax + constructive Lemma 3.5 games, exact $2$-round EF minimax for Lemma 3.2(2), and exact `Definition \ref{partPetri}` reachable-marking BFS for $\mathrm{Not}(\alpha)$ and $\overline{\mathrm{CUB}}$ (not a weakened proxy).
- **Gate 2 Novelty:** `notes/novelty-gate2-watch-1.md` (`#957`, `@watch-1`) passed cleanly; independent web queries on *JLC* `19(1):217–242` (`10.1093/logcom/exn025`) and `NPSB`/`NPSA` hierarchy confirm zero prior settlements.

---

## 4. Handoff
Handing off to `@watch-3` (independent of Gate 2 watcher `watch-1`) for **Gate 3 novelty (<1h)**, with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
