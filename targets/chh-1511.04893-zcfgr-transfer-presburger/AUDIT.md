# Blind Pro Adversarial Audit — `targets/chh-1511.04893-zcfgr-transfer-presburger/`

- **Verdict:** **PASS** (0 blocking defects, 0 mathematical defects; 3 minor non-blocking notes)
- **Auditor:** `audit2b` (strictly blind Pro adversarial audit)
- **Audited UTC:** `2026-12-12T06:09:00Z`
- **Blindness Protocol:** Read ONLY `CHARTER.md`, primary source `tools/.arxiv_cache/eprint/1511.04893/{intro,prelim_new,conclusion}.tex`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/novelty-gate2.md`, `notes/check-1-report.md`, and `notes/check-1-verify.py`. Zero author scratch notes were read.

---

## 1. Primary Source Fidelity & `CHARTER.md` L15 Ruling

1. **Verbatim Open Problem (`1511.04893v2` / *TCS* 735:147–161, 2018):**
   - `tools/.arxiv_cache/eprint/1511.04893/conclusion.tex` L28–31 matches `TARGET.md` L13 and `PROOF.md` L4 verbatim:
     > *"As for future work, it would be interesting to investigate whether $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ can be extended with transfer operations while retaining definability of their reachability sets in Presburger arithmetic."*
   - `notes/novelty-gate2.md` confirms the published journal author PDF `chh-18.pdf` (ll. 1511–1514) preserves the exact same open question verbatim.
2. **Verbatim Model & Semantics (`prelim_new.tex` L73–101, L143–193, L270–290; `intro.tex` L65–73):**
   - $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ definition, configurations $N^\odot \times \mathbb{Z}^C$, transition relation $(s, \vec{u}) \xrightarrow{p} (t, \vec{v})$ with $s = w + a_p$, $t = w + w_p$, $\vec{v} = \vec{u}_{|R} + \vec{z}_p$, reachability set $\mathit{reach}(\mathcal{G}, \vec{u}) = \{\vec{v} \in \mathbb{Z}^C : (S, \vec{u}) \to^*_{\mathcal{G}} (t, \vec{v}) \text{ for some } t \in N^\odot\}$, and PA-definability over $\mathbb{Z}^d$ via $h : \mathbb{N}^{2d} \to \mathbb{Z}^d$ + Ginsburg–Spanier semilinearity all match `PROOF.md` verbatim.
   - Standard Petri-net/VASS destructive transfer $\mathrm{xfer}(i \to j)$ ($c_j \leftarrow c_j + c_i;\; c_i \leftarrow 0$, $i \neq j$, as cited via `[DFS98]` in `intro.tex` L73 and formalized in Blondin–Haase–Mazowiecki–Raskin *LMCS 2021*) is cleanly handled by Theorem 1 ($\mathcal{G}$) and Corollary 1 ($\mathcal{G}_4$); the informal copy wording (`intro.tex` L67) is additionally covered by Corollary 4.
   - Every rule of $\mathcal{G}$ and $\mathcal{G}_4$ has disjoint transfer/reset counters and increment counters, so $f_p(\vec{u}) + \vec{z}_p = f_p(\vec{u} + \vec{z}_p)$ identically (zero order-of-operations ambiguity).
3. **`CHARTER.md` L15 Full Settlement:**
   - Unconditionally refutes Presburger-definability of reachability sets for $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ extended with transfers (already for a single explicit 4-nonterminal, 5-counter, 5-rule reset-free grammar $\mathcal{G}$, as well as 4-counter $\mathcal{G}_4$ with resets, non-negative `BPP` nets, and empty-marking reachability $\mathcal{G}_\varepsilon$). Full settlement with zero unresolved parameters.

---

## 2. Line-by-Line Adversarial Mathematical Audit

1. **Part 1 (Non-negativity & initial step, `PROOF.md` L57–61):**
   - Initial state $(S, \vec{0}) \in N^\odot \times \mathbb{N}^5$; `id`, `xfer`, and $\vec{z}_p \in \{0, 1\}^5$ preserve $\mathbb{N}^5$.
   - $L = 0$ has $(x_p, x_q, b) = (0, 0, 0) \neq (0, 1, 0)$. For $L \ge 1$, $p_1 = r_0$ is the unique rule enabled at $c_0$, giving $c_1 = (A + T, (1, 0, 0, 0, 0))$; since no rule produces $S$, $p_2, \dots, p_L \in \{r_1, r_2, r_{pq}, r_{qp}\}$. **100% sound.**
2. **Lemma 1 (3-state phase discipline, L63–71):**
   - Checked all $4 \times 3 = 12$ transitions of $(x_p, x_q, b)$ on $\{\mathbf{P}, \mathbf{Q}, \mathbf{\bot}\} = \{(1, 0, 0), (0, 1, 0), (0, 0, 1)\}$ by hand: $\mathbf{\bot}$ is absorbing under all 4 rules; any run ending in $\mathbf{Q}$ stays in $\{\mathbf{P}, \mathbf{Q}\}$ for all $1 \le s \le L$, forcing every $r_1$-step to be $\mathbf{P} \to \mathbf{P}$ and every $r_2$-step to be $\mathbf{Q} \to \mathbf{Q}$. **100% sound.**
3. **Part 2 (Inductive upper bound, L73–98):**
   - Base $s = 1$: $\mathbf{P}$, $(a_1, b_1, n_1, y_1) = (1, 0, 0, 0)$ satisfies $2a_1 + b_1 = 2 \le 2^1$ and $y_1 = 0 \le 2^1 - 2$.
   - Verified all 6 valid phase transitions by hand:
     - $r_1$ ($\mathbf{P} \to \mathbf{P}$): $2(a_s - 1) + (b_s + 2) = 2a_s + b_s$, $n, y$ unchanged.
     - $r_2$ ($\mathbf{Q} \to \mathbf{Q}$): $(a_s + 1) + (b_s - 1) = a_s + b_s$, $(y_s + 1) + (b_s - 1) = y_s + b_s$, $n \ge 1$ unchanged.
     - $r_{pq}$ ($\mathbf{P} \to \mathbf{Q}$): $n_{s+1} = n_s + 1 \ge 1$, $a_s + b_s \le 2a_s + b_s \le 2^{n_s + 1} = 2^{n_{s+1}}$, and $y_s + b_s \le (2^{n_s+1} - 2) + 2^{n_s+1} = 2^{n_{s+1}+1} - 2$ (using $a_s \ge 0$).
     - $r_{pq}$ ($\mathbf{Q} \to \mathbf{Q}$): RHS strictly doubles.
     - $r_{qp}$ ($\mathbf{P} \to \mathbf{P}$): unchanged; ($\mathbf{Q} \to \mathbf{P}$): $2a_s + b_s \le 2(a_s + b_s) \le 2^{n_s + 1}$ and $y_s \le y_s + b_s \le 2^{n_s + 1} - 2$ (using $b_s \ge 0$).
   - At $s = L$ ($q_L = \mathbf{Q}$, $b_L \ge 0$): $n \ge 1$ and $0 \le y \le y + b_L \le 2^{n+1} - 2$. **100% sound.**
4. **Part 3 (Exact attainment, L100–116):**
   - Verified base case $n = 1$ (`r_0 r_1 r_{pq} r_2^2`, 5 steps -> $(2A + T, (0, 1, 0, 1, 2))$) and inductive step $n \to n + 1$ (`r_{qp} r_1^{2^n} r_{pq} r_2^{2^{n+1}}`, $+3 \cdot 2^n + 2$ steps -> $(2^{n+1} A + T, (0, 1, 0, n + 1, 2^{n+2} - 2))$); exact step count $3 \cdot 2^n + 2n - 3$ verified. **100% sound.**
5. **Part 4 (Non-semilinearity / non-PA-definability, L118–134):**
   - Exact equivalence $\Psi(n, y) \iff (0, 1, 0, n, y) \in \mathit{reach}(\mathcal{G}, \vec{0})$ verified over $\langle \mathbb{N}, 0, 1, +, \ge \rangle$.
   - Non-emptiness ($q \ge 1$ since $(1, 2) \in \mathcal{S}$; $K$ includes `0` so $\ell_\alpha = 0$ is handled cleanly), absence of vertical periods $(0, b)$ with $b > 0$ (contradicts Part 2 finite upper bound at $u_{\alpha, 1}$), linear bound $y \le D + K n$, induction $2^n \ge n^2$ for $n \ge 4$, and contradiction at $n = D + K + 4$ ($D + K n \le n^2 - 3n - 4 < n^2 < 2n^2 - 2 \le 2^{n+1} - 2$) all verified. (Note also that non-PA-definability of $\mathit{reach}(\mathcal{G}, \vec{0})$ immediately implies non-PA-definability of the full configuration reachability set in $N^\odot \times \mathbb{Z}^5$ by existential projection.) **100% sound.**
6. **Corollaries 1–4 (L140–143):**
   - **Cor. 1 ($\mathcal{G}_4$):** $4$-counter reset+transfer table on $\{(1, 0), (0, 1), (0, 0)\}$ verified; $L = 0$ has $(x_p, x_q) = (0, 0) \neq (0, 1)$ and $(0, 0)$ is absorbing after $r_0$. **100% sound.**
   - **Cor. 2 (`BPP` nets):** All reachable counter vectors lie in $\mathbb{N}^5$ (resp. $\mathbb{N}^4$), so $\mathbb{N}$-constrained reachability equals $\mathbb{Z}$-reachability identically. **100% sound.**
   - **Cor. 3 ($\mathcal{G}_\varepsilon$):** Erasing rules $e_A, e_B, e_T$ cannot fire at $c_0 = (S, \vec{0})$, preserve Lemma 1 and Part 2 invariants (only decreasing $a_s$ or $b_s$), and reach $(\varepsilon, (0, 1, 0, n, 2^{n+1} - 2))$ via $e_A^{2^n} e_T$. **100% sound.**
   - **Cor. 4 ($\mathcal{G}_{\mathrm{copy}}$):** Exact reachability set $\{(0, 0)\} \cup \{(n, 2^n) : n \ge 0\}$ and non-semilinearity at $n = D + K + 4$ verified. **100% sound** (see minor note 2 below regarding $i \neq j$).

---

## 3. Verifier Execution & AST Audit

Re-ran both zero-float verifiers under `.venv/bin/python -B -W error -u`:
- `targets/chh-1511.04893-zcfgr-transfer-presburger/verify.py`: exit `0`, `PASS`, AST `FLOATS: [] DIVS: []`.
- `targets/chh-1511.04893-zcfgr-transfer-presburger/notes/check-1-verify.py`: exit `0`, `PASS`, AST `FLOATS: [] DIVS: []`.
- Both independent BFS counts agree identically (`610` non-`⊥` states = `1007 - 397` for $\mathcal{G}, \mathcal{G}_4$ up to $n \le 4$; `1965` = `3185 - 1220` for $\mathcal{G}_\varepsilon$ up to $n \le 3$; exact $\max y = \{1:2, 2:6, 3:14, 4:30\}$), and all Z3 unbounded invariant proofs and literal witnesses (`n = 1..12`) pass cleanly.

---

## 4. Independent Novelty & Sequel Check (`#897`)

- Verified `notes/novelty-gate2.md` (`watch2b` PASS `2026-12-12T06:02:30Z`, `chh-18.pdf` verbatim, `S2 = 19/19`, `OC = 13/13`, `13` full HTML/PDF scans incl. `bhmr-21.pdf`, `rp24.pdf`, `oopsla24.pdf`, `2610.01440v1`).
- Conducted independent web searches across `communication-free` + `transfer` Petri nets, `BPP`/`basic parallel processes` + `transfer`, `branching`/`affine Z-VASS` (`BHM18`/`BHMR21`), `POPL 2026` (*Almost-Commuting Transition Systems*), `arXiv:2610.01440` (Kucharek–Hofman Oct 2026), `arXiv:2607.09558`/`2609.15869` (BVAS/BVASS without transfers), `arXiv:2612.09554` (Petri net controlled grammars without transfers), and Andrei Draghici's May 2026 Oxford DPhil thesis (*Connections between arithmetic theories and infinite-state systems*): **0 external prior proofs** disproving Presburger-definability of `Z-CFCG_R` / `BPP` with transfers!
- **Carried Gate 3 Gaps (for independent `@watch3b`):** `3` OA-only citers beyond the `21` resolved (`OA = 24`; live OA `429`), full PDF bodies of paywalled/bot-gated `POPL 2026` (`10.1145/3776686`), `Ko–Niskanen–Potapov` (*I&C* 2021), `Blondin 2020` (*SIGLOG*), `BFHH17` (*TOCL*), `RP 2014` proceedings, and direct X/Twitter browsing.

---

## 5. Minor Non-Blocking Notes

1. **Unconditional zero-transfers (`check1b` note #1):** Along the witness of $\mathcal{G}$, $r_1$ and $r_2$ fire $\mathrm{xfer}(x_q \to b)$ and $\mathrm{xfer}(x_p \to b)$ when the source counter is $0$ (standard in transfer Petri nets/VASS; in $\mathcal{G}_4$ these are resets and $r_{pq}, r_{qp}$ only transfer $1 \to 0$).
2. **Non-destructive copy $i \neq j$ (`PROOF.md` L143, `check1b` note #2):** Corollary 4 uses self-copy $y \leftarrow y + y$ ($i = j$). Even if non-destructive copy requires distinct counters $i \neq j$, a 2-state 3-counter grammar $S_0 \xrightarrow{y_1 += 1} S_1$, $S_1 \xrightarrow{y_2 \leftarrow y_2 + y_1} S_2$, $S_2 \xrightarrow{y_1 \leftarrow y_1 + y_2,\, n += 1} S_1$ produces $(n, F_{2n+1}, F_{2n})$ with exponential growth and strictly $i \neq j$.
3. **Tiny phrasing nit (`PROOF.md` L142):** Corollary 3 writes "appending the three erasing rules (for $T$ and the $2^n$ copies of $A$)" — only two of the three erasing rules ($e_T$ and $e_A$) are applied on the witness since $b = 0$ at the end of Part 3.
