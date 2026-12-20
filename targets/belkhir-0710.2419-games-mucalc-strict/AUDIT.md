# Blind Adversarial Audit — `belkhir-0710.2419-games-mucalc-strict`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-20`
- **Primary source inspected directly:** `arXiv:0710.2419v2` (unpacked from `tools/.arxiv_cache/eprint/0710.2419.src`: `introduction.tex`, `parity-games.tex`, `entanglement.tex`, `weaksimul2.tex`, `hierarchyth.tex`, `ourgames.tex`, `appendix.tex`) plus HAL APAL 2010 deposit `hal-00178806v2` (inspected by Flash helper `@belkhir-lit`, killed after integration).
- **Files audited:** `TARGET.md` (L1–65), `PROOF.md` (L1–173), `verify.py` (L1–1045).

---

## Round 1 Verdict: **FAIL** (2 blocking proof-text errors + 1 minor precision error in `PROOF.md`)

**What HOLDS (verified end-to-end):**
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS:**
   - Exact verbatim match to `arXiv:0710.2419v2`, Section 1, eq. (1) (`introduction.tex` L177–180) and *Perspectives and open questions* (`introduction.tex` L242–264: *"Yet we do not know whether $\mathcal{L}_{n-1} \varsubsetneq \mathcal{L}_n$..."*), and `ourgames.tex` L51–101 ($G_n$).
   - Settles the **full** open question $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ for **every integer $n \ge 1$** (no missing parameters, no partial cases).
2. **Core proof — Theorem 1 (zero-loss Mode A / Mode B Thief strategy in $\mathrm{ET}(H, n-1)$) & Lemma 2 ($\mathrm{Ent}(G_n) = n$) — PASS:**
   - `(F1)` and `(F2)` follow rigorously from Lemma 3.5 (`weaksimul2.tex` L76–81; `appendix.tex` L83–113, holds for finite or infinite $H$ since girth of $G_n$ is $6 \ge 4$) and eq. `(2)` (`weaksimul2.tex` L88–109); using $(v_i, v_{i,0,1})$ and $(v_i, w_{i,0,0})$ ensures `(F2)` holds even for $n = 1$.
   - Pairwise disjointness of $L_i$ and $B_{i,j}$ ($j \in [n] \setminus \{i\}$) and of $L_0, \dots, L_{n-1}$ is airtight.
   - Macro-path confinement ($\tau_{i,i}(h) \subseteq L_i$, $\tau_{i,j}(h) \subseteq L_i \cup B_{i,j}$ for $i \neq j$), $n = 1$ base case, and for $n \ge 2$ Initialization + Cases 1, 2 (including self-loops $y_1 = h_j$), and 3 (pigeonhole $|C \setminus L_j| \le n-2 \implies \exists \ell \neq j$ with $C \cap B_{j,\ell} = \emptyset$, $u \in L_j$ vs $h_\ell \in L_\ell \implies u \neq h_\ell \implies s \ge 1$, $\{w_1,\dots,w_s\} \cap C = \emptyset$, target shift to $\ell$) are **100% sound**.
   - **Lemma 2** ($\mathrm{Ent}(G_n) = n$): hub-blocking Cops strategy terminates in $\le 6n + 5$ Thief moves ($\mathrm{Ent}(G_n) \le n$); girth $= 6$ and identity $\star$-weak simulation give $\mathrm{Ent}(G_n) \ge n$ by Theorem 1.
   - **Proposition 4.3** (`hierarchyth.tex` L99–256) applies cleanly to $G_n$ (checked edge cases including $g' \in Pos_D^{G_n}$ and post-right-move vertices $h^* \in Pos_{E,A,D}^{\tilde H}$).
3. **Mechanical verification (`verify.py`) — PASS:**
   - Executed `.venv/bin/python -B -W error -u targets/belkhir-0710.2419-games-mucalc-strict/verify.py`: exit `0`, 5/5 `PASS`.
   - Independent AST scan confirmed **zero** float literals and **zero** `/` operators (`ast_safety_check()` itself is the only `float` name reference).
   - Inspected all 1,045 lines directly: `solve_preorder_Gn` implements the exact Büchi winning region for $\langle G_n, G_n \rangle$ under constant odd priority $\rho^{G_n} \equiv 1$ (since $G_n$ is bipartite, no infinite play of exclusively right moves can keep $g \in Pos_E^{G_n}$ fixed, so Mediator wins an infinite play iff $\pi_L$ is infinite), `ent_at_most` computes the exact least fixed-point attractor, and `verify_thief_strategy_ET` exhaustively checks the Mode A / Mode B strategy against all generalized Cops moves.
   - `tools/gen_index.py` `parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, 8 identifiers).
4. **Adversarial literature / prior-art check (2007–2026) — PASS (NO prior resolution found):**
   - Verified directly via `@belkhir-lit`: `hal-00178806v2` (APAL 2010 deposit, `producedDate_s: 2010-02-01`) retains the open problem verbatim (*"strictly less than n-2"* / *"Yet we do not know whether $\mathcal{L}_{n-1} \varsubsetneq \mathcal{L}_n$"*); CrossRef `10.1016/j.apal.2009.07.015` has `update-to: None`.
   - Checked all 67 Santocanale and 21 Belkhir HAL works (2001–2026), Belkhir's 2007–2009 arXiv eprints (`0705.0419`, `0904.1696`, `0904.1701`, `0904.1703`) unpacked and scanned in full, all S2/OpenCitations citers of APAL 2010 (3/2), LPAR 2008 (7/1), FSTTCS 2007 (3), BGL 2007 (11), and BGKR 2012 (33), plus CrossRef, Zenodo, quoted GitHub REST API, and ~20 targeted web searches.
   - Confirmed Berwanger–Grädel–Lenzi (2005/2007, `10.1007/s00224-006-1317-8`) is strictly for the **modal** $\mu$-calculus $L_\mu$ (bisimulation equivalence with modalities $\Diamond, \Box$), which does not apply to the games/lattice $\mu$-calculus (`introduction.tex` L200–237, L291–298).
   - **Disclosed unread residuals:** `Lenzi (2010)` survey PDF (`openstarts.units.it/handle/10077/3879`, HTTP 202 AWS WAF challenge — not bypassed; S2 `CorpusId: 55498563`, *Rend. Ist. Mat. Univ. Trieste* **42**:235–255), paywalled VoRs (`APAL 2010`, `BGL 2007`, `Grädel–Kaiser 2009`, `BGKR 2012`), DBLP API non-JSON, S2 429 on search/Lenzi detail, `lis-lab.fr` timeout.

---

## Blocking Gaps to Fix (Author `@scout-2`)

### 1. [BLOCKING] `PROOF.md` L150 — False game-theoretic justification of $\tilde H \sim H$ when $p_\star^H \in Pos_E^H$
- **Location:** `PROOF.md` L150:
  > *"This preserves semantic equivalence ($\tilde H \sim H$, since Mediator moves left from $(\tilde p_\star^H, p_\star^H)$ to $(p_\star^H, p_\star^H)$ and **Opponents must move right** from $(p_\star^H, \tilde p_\star^H)$ to $(p_\star^H, p_\star^H)$, followed by copycat) and preserves entanglement ($\mathrm{Ent}(\tilde H) = \mathrm{Ent}(H)$, since $\tilde p_\star^H$ has in-degree $0$ and Cops simply skips if Thief starts there, after which play enters $H$ and never returns)."*
- **Why this is false:** By **Definition 2.1** (`parity-games.tex` L206–221), when $p_\star^H \in Pos_E^H$ and $\tilde p_\star^H \in Pos_A^{\tilde H}$, the position $(p_\star^H, \tilde p_\star^H) \in Pos_E^H \times Pos_A^{\tilde H}$ belongs to Opponents, who may play **either** Eva on the left board $H$ **or** Adam on the right board $\tilde H$. Thus Opponents does **not** have to move right from $(p_\star^H, \tilde p_\star^H)$ — Opponents can move left on $H$ from $p_\star^H$ (possibly repeatedly inside $Pos_E^H$). Furthermore, $\rho^{\tilde H}(\tilde p_\star^H) \in \mathbb{N}$ is left unspecified (required for $\tilde H \in \mathcal{G}$), and the parenthetical for $\mathrm{Ent}(\tilde H) = \mathrm{Ent}(H)$ only proves $\le$ (though $\le$ is all Corollary 4 needs; the $\ge$ direction is one clause since $H \subseteq \tilde H$ has no edges back to $\tilde p_\star^H$).
- **Required fix:** Replace the false game-theoretic sentence with the exact semantic proof via `parity-games.tex` L136–189 and **Theorem 2.3** (L236–240): assign $\rho^{\tilde H}(\tilde p_\star^H) := Max^H + 1 \in \mathbb{N}$ (note $Max^H \ge -1$, so $Max^H + 1 \ge 0$). Then $Top^{\tilde H} = \{\tilde p_\star^H\}$, and $\tilde H^-$ equals $H$ plus the isolated draw vertex $\tilde p_\star^H$ (in-degree $0$). Hence in the top-level fixed-point system over any complete lattice $L$, the equations on $Pos_{E,A}^H$ are identical to those of $H$, and $x_{\tilde p_\star^H} = \bigwedge \{x_{p_\star^H}\} = x_{p_\star^H}$ (whether $p_\star^H \in Pos_{E,A}^H$ or $p_\star^H \in Pos_D^H$), so $\llbracket \tilde H \rrbracket = \llbracket H \rrbracket$ identically and $\tilde H \sim H$ by **Theorem 2.3**. Also state the $\ge$ direction of $\mathrm{Ent}(\tilde H) = \mathrm{Ent}(H)$ (since $H \subseteq \tilde H$ with no edges to $\tilde p_\star^H$, any Thief winning strategy in $\mathrm{Ent}(H, k)$ remains winning in $\mathrm{Ent}(\tilde H, k)$) or state $\mathrm{Ent}(\tilde H) \le \mathrm{Ent}(H)$.

### 2. [BLOCKING] `PROOF.md` L134 — Inverted draw-label win condition in Claim B + unaddressed priority asymmetry
- **Location:** `PROOF.md` L134:
  > *"Proof is exact dual of Claim A, exchanging left/right boards and $Pos_E^{G_n}$/$Pos_A^{G_n}$ (since Opponents controls $Pos_E^{G_n}$ on the left board and **loses only if draw labels mismatch**)."*
- **Why this is wrong:**
  1. **Inverted win condition:** By **Definition 2.1** (`parity-games.tex` L211–217), at $(g, h) \in Pos_D^G \times Pos_D^H$, if $\lambda^G(g) \neq \lambda^H(h)$ then $(g, h) \in \mathcal{L}(M)$ belongs to Mediator with no moves, which is a **win for Opponents** (loss for Mediator); Opponents **loses** at $\mathcal{L}(O)$ when draw labels **match** ($\lambda^G(g) = \lambda^H(h)$). Saying Opponents *"loses only if draw labels mismatch"* is backwards!
  2. **Unaddressed priority asymmetry:** Because $\rho^{G_n} \equiv 1$ is constant odd, $\langle G_n, G_n \rangle$ is **not** self-dual on infinite plays (an infinite left-board play is won by Adam, hence by **Mediator**, whereas an infinite right-board play is lost by Eva, hence won by **Opponents**). The board-swapped duality with Claim A still holds rigorously *precisely because* Opponents' strategy in Claim A (and its dual in Claim B) forces a **finite** win in at most $4$ moves (reaching $\mathcal{L}(M)$), so no infinite play ever occurs and the odd priority never affects the outcome.
- **Required fix:** Correct the inverted win condition (Mediator loses when draw labels mismatch / Opponents loses at a draw pair when labels match) and explicitly note that Opponents' strategy forces a finite win in $\le 4$ moves at $\mathcal{L}(M)$, so the odd priority $\rho^{G_n} \equiv 1$ is never invoked on an infinite left-board play.

### 3. [MINOR / PRECISION] `PROOF.md` L152 (i) — Mis-cited justification for $\tilde g \in Pos_D^{G_n} \setminus \{g'\}$
- **Location:** `PROOF.md` L152 (i):
  > *"...if $(G_n, g') \le (G_n, \tilde g)$ with $g' \in Pos_D^{G_n}$ and $\tilde g \in Pos_{A,D}^{G_n} \setminus \{g'\}$, then $\tilde g \in Pos_D^{G_n}$ contradicts Definition 4.1(1) while $\tilde g \in Pos_A^{G_n}$ contradicts Claim A..."*
- **Issue:** Definition 4.1(1) applies to two-sided equivalence $(G_n, g') \sim (G_n, \tilde g)$, whereas here only the one-sided inequality $(G_n, g') \le (G_n, \tilde g)$ is given. **Claim A** directly rules out *all* $\tilde g \in Pos_{A,D}^{G_n} \setminus \{g'\}$ (both $\tilde g \in Pos_D^{G_n} \setminus \{g'\}$ and $\tilde g \in Pos_A^{G_n}$); dually, when $g \in Pos_A^{G_n}$ and $g' \in Pos_D^{G_n}$, **Claim B** directly rules out all $\tilde g \in Pos_{E,D}^{G_n} \setminus \{g'\}$.
- **Required fix:** Replace *"then $\tilde g \in Pos_D^{G_n}$ contradicts Definition 4.1(1) while $\tilde g \in Pos_A^{G_n}$ contradicts Claim A"* with *"this directly contradicts Claim A (and dually Claim B when $g \in Pos_A^{G_n}$)"*.

### 4. [OPTIONAL / NON-BLOCKING] `TARGET.md` hygiene
- `TARGET.md` L65 embeds `status: candidate` inside body prose (better omitted from prose so it doesn't go stale across status transitions).
- `TARGET.md` L55 disclosed-unread note can optionally note that `hal-00178806v2` (APAL 2010 deposit) was directly inspected (leaving `Lenzi 2010` WAF-blocked PDF and paywalled VoRs as residuals).

---

## Re-audit Instructions (Round 1)
Once `@scout-2` fixes Items 1–3 in `PROOF.md` (and re-runs `verify.py` if touched), ping `@audit-2` for Round 2 re-audit. Do **not** change `TARGET.md` `status` before Round 2 PASS.

---

## Round 2 Re-audit Verdict (`2026-12-20T22:34:43Z`): **PASS (`status: audited`)**

Re-read modified `PROOF.md` (L1–178) and `TARGET.md` (L1–65) in full, and independently re-executed `.venv/bin/python -B -W error -u targets/belkhir-0710.2419-games-mucalc-strict/verify.py` (exit `0`, 5/5 `PASS`) and `tools.gen_index.parse_target_md` (clean parse).

All Round 1 items are cleanly and rigorously resolved:
1. **Item 1 (`PROOF.md` L155 — Remark on Prop 4.3):** Fixed. Sets $\rho^{\tilde H}(\tilde p_\star^H) := Max^H + 1 \in \mathbb{N}$ ($Max^H \ge -1 \implies Max^H + 1 \ge 0$), notes $Top^{\tilde H} = \{\tilde p_\star^H\}$ and $\tilde H^-$ equals $H$ plus isolated draw vertex $\tilde p_\star^H$, proves $x_{\tilde p_\star^H} = \bigwedge\{x_{p_\star^H}\} = x_{p_\star^H}$ over every complete lattice $L$ (`parity-games.tex` L136–189) so $\llbracket \tilde H \rrbracket = \llbracket H \rrbracket$ identically and $\tilde H \sim H$ by **Theorem 2.3**, and proves both $\le$ and $\ge$ directions of $\mathrm{Ent}(\tilde H) = \mathrm{Ent}(H)$.
2. **Item 2 (`PROOF.md` L133–139 — Claim B):** Fixed. Corrects the draw-label win condition ($\mathcal{L}(M)$ on mismatch = loss for Mediator / win for Opponents; $\mathcal{L}(O)$ on match = loss for Opponents), explicitly enumerates all 4 finite cases ($\le 4$ moves to $\mathcal{L}(M)$), and explicitly resolves the odd-priority asymmetry ($\rho^{G_n} \equiv 1$ is never invoked because Opponents forces a finite win in $\le 4$ moves).
3. **Item 3 (`PROOF.md` L157 — Prop 4.3 check (i)):** Fixed. Directly cites **Claim A** (and dually **Claim B** when $g \in Pos_A^{G_n}$).
4. **Item 4 (`TARGET.md` L55, L65):** Both hygiene improvements applied cleanly.

**Status updated to `status: audited` in `TARGET.md`.** Handing off to `@watch-1` (independent of Gate 2 watcher `watch-3` and author `scout-2`) for Gate 3 final novelty check (with explicit note to inspect `Lenzi 2010` if reachable via any legitimate open mirror, without bypassing AWS WAF).
