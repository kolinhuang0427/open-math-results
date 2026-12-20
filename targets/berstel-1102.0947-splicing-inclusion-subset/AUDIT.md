# Blind Adversarial Audit (`audit-2`): `targets/berstel-1102.0947-splicing-inclusion-subset`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/1102.0947.src` / `splicing.tex`).
- **Date (UTC):** `2026-12-20`
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking editorial/verifier-strength notes below).

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Ruling

Inspected `tools/.arxiv_cache/eprint/1102.0947.src` (`splicing.tex`, Jean Berstel, Luc Boasson, and Isabelle Fagnot, *"Splicing systems and the Chomsky hierarchy"*, `arXiv:1102.0947v1` / *TCS* **436**:2–22, 2012, **15.9 yrs**) verbatim:

- **Definitions (`§2.1–2.2`, L428–568):** Conjugacy $\sim$, circularization $\sim\! L$, full linearization $\mathrm{Lin}(C)$, regularity of circular languages, circular splicing ($\sim\!(\beta x\alpha), \sim\!(\gamma y\delta) \mapsto \sim\!(\beta x\alpha\gamma y\delta)$), and flat splicing ($x\alpha\beta y, \gamma z\delta \mapsto x\alpha\gamma z\delta\beta y$) match `TARGET.md` L28–30 and `PROOF.md` L23–28 verbatim. `Example 2` (L542–548) explicitly confirms single-letter insertion rules with one empty donor handle (`\rul{b}{b}{\varepsilon}{a}`) are valid.
- **Exact Open Problems (`§3 Remark`, L718–723; also `§1`, L334–337):**
  > *"The inclusion problems, for both inclusions, i.e., the problem of deciding whether $\mathcal{L}_F(\mathcal{S}) \subseteq K$ or whether $K \subseteq \mathcal{L}_F(\mathcal{S})$ (resp. $\mathcal{L}_C(\mathcal{S}) \subseteq K$ or $K \subseteq \mathcal{L}_C(\mathcal{S})$) are still open."*
- **`CHARTER.md` L15 ruling (flagged by `check-1` `#1269` & `watch-2` `#1271`):** **PASS.** The Remark explicitly names **four distinct decision problems** — two subset inclusions ($\mathcal{L}_F(\mathcal{S}) \subseteq K$, $\mathcal{L}_C(\mathcal{S}) \subseteq K$) and two reverse inclusions ($K \subseteq \mathcal{L}_F(\mathcal{S})$, $K \subseteq \mathcal{L}_C(\mathcal{S})$). In formal language theory, the two inclusion directions against regular languages are genuinely independent decision problems (e.g., for CFGs one direction is decidable and the other undecidable). Theorem 1 completely and unconditionally settles **both subset-inclusion decision problems** over all finite and regular flat/circular splicing systems $\mathcal{S}$ and all regular languages $K$ (as $\Pi^0_1$-complete, even for fixed $A, R, K$ and a single varying non-donor initial word $[A^n a_0]$), and transparently discloses that the two reverse-inclusion problems remain open. This is a complete settlement of two explicitly published standalone open decision problems, not a partial case or parametrized restriction.

---

## 2. Independent Mathematical & Computational Audit

1. **$\Pi^0_1$-membership (`PROOF.md` §1):** Sound both via Theorem `\ref{theo-contextsensitive}` of `1102.0947v1` and directly via universal quantification over finite derivation trees.
2. **Lemma 1 (Zero-Bracket Isolation & Flat/Circular Equivalence, `PROOF.md` §3):**
   - Additive letter-multiplicity preservation holds identically in flat and circular modes.
   - Because $|\alpha| + |\beta| \ge 2$ for every rule and $I$ has $\#_[ \in \{0, 1\}$ with the $\#_[ = 0$ subset being $D$ (length $1$), the $\#_[ = 0$ sector is closed and equals $D$, and every $\#_[ = 1$ derivation step inserts a single $c \in D$ into a $\#_[ = 1$ word.
   - Because $] \notin \alpha$, $[ \notin \beta$, $[ \notin \alpha[1:]$, and $] \notin \beta[:-1]$ across all rules, every $\#_[ = 1$ word has the form $[s]$ ($s \in D^*$) and no cyclic match of $\alpha\beta$ in $\sim\!([s])$ can wrap across the $][$ seam (any wrap would place $][$ inside $\alpha\beta$, forcing either $] \in \alpha$ or $[ \in \beta$). Thus flat and circular $\#_[ = 1$ derivations correspond bijectively via $[s] \leftrightarrow \sim\!([s])$.
   - $K_F = \{w \mid \#_[(w) \neq 1 \lor \#_H(w) = 0\}$ is regular (4-state DFA) and conjugacy-invariant, so $K_C = \sim\! K_F$ is regular with $\mathrm{Lin}(K_C) = K_F$.
3. **Lemma 2 (Inductive Invariant $\mathcal{I}$ & Soundness, `PROOF.md` §4) & Lemma 3 (Completeness, `PROOF.md` §5):**
   - **Author `verify.py` & external AST audit:** `.venv/bin/python -B -W error -u targets/berstel-1102.0947-splicing-inclusion-subset/verify.py` → exit `0`, `ALL BERSTEL-1102.0947 VERIFICATIONS PASSED (6/6)` (`38s`). External AST audit (`1061` lines): `EXT_AST_BAD = []`, imports strictly `ast` and `collections.deque`.
   - **Independent rule-for-rule parity & strict-invariant soundness-breaker** (`scratch/audit_berstel1102.py`, pure stdlib, exact integer arithmetic):
     - Re-implemented `build_splicing_system` clean-room strictly from `PROOF.md` §2.1–2.4 and verified **100% rule-for-rule equality** with `verify.py` across all 6 trap machines (`6437`, `5672`, `5653`, `5125`, `733` rules — zero diff).
     - Enforced the **full strict Invariant $\mathcal{I}$** (`(I1)` exact Minsky reachability of $\pi(w)$, `(I2)` no stray `P`, `(I3)` strict Phase P/F/E wavefront separation with no stale `F`/`E`/`H` adjacent to `P`, `(I4)` cleaning-queue integrity, `(I5)` no premature `H`) across **`14,002` exhaustive BFS words** + **`20` adversarial clean-starved/interleaved traces** on 6 custom trap machines engineered to break soundness via uncleaned stale cells (`Trap1_StaleF1_vs_Zero`, `Trap2_StaleF2_vs_Zero`, `Trap3_StaleE1_vs_Pos`, `Trap4_StaleE2_vs_Pos`, `Trap5_MultiUnit_Interleaved_HALT`, `Trap6_ImmediateHALT`): **exit `0`**, zero invariant violations, zero false `H`, zero deadlocks.
   - **Exhaustive static overlap & no-misfire audit** (`scratch/audit_berstel_static.py` on an 8-state machine `M_all` containing two instances of every instruction type + `HALT`, `ms=15`, `11,923` rules, testing state-prefix collisions $s_1 < s_2$):
     - **`[STATIC PASS 1]`:** Counter-1 wavefront barrier holds over all `600` blocked contexts (every `H_uh1`, `S1-clean` intermediate, `F`, `E`, `dec1Hit` intermediate $\times$ `u_a, u_b` $\times$ `P_1`/`a_{sp}`): zero `S1-probe` breaches.
     - **`[STATIC PASS 2]`:** Counter-2 wavefront barrier holds over all `444` blocked contexts (exact mirror): zero `S2-probe` breaches.
     - **`[STATIC PASS 3]`:** Zero spurious `H` or `b0` (`J1`) triggers across `900` `C_1` cell pairs and `900` `C_2` cell pairs (including intermediate clean/dec stages).
     - **`[STATIC PASS 4]`:** Every `(J)` transition (`305` steps across 11 transitions incl. `DEC1`/`DEC2` exits & jump to `HALT`) and every `(B)` transition (`1,116` steps across all `15` states $\times$ 3 right contexts) has **exact branching factor 1** at every intermediate step (zero double-firing, zero prefix collision, zero premature `H`/`DEC`/clean triggers).
   - **Completeness (`Lemma 3`) & Fixed-$(A, R, K)$ Claim (`Theorem 1`):** Checked step-by-step for `INC1`, `INC2`, `DEC1` ($c_1 > 0$ and $c_1 = 0$), `DEC2` ($c_2 > 0$ and $c_2 = 0$), and `HALT`, including boundary contexts $\mathcal{L}^{\mathrm{cl}}_1$ / $\mathcal{R}^{\mathrm{cl}}_2$ at the left/right edges of cleaning runs. Fixing a deterministic universal 2-counter Minsky machine $U$ whose halting problem from $(q_0, n, 0)$ is $\Sigma^0_1$-complete (Minsky 1961/1967, reducing any $\Sigma^0_1$-complete set $S$ via $x \mapsto 2^x$) makes $A, R, K_F, K_C$ fixed with only $[A^n a_0]$ varying.

---

## 3. Minor Non-Blocking Editorial / Verifier Notes

1. **`PROOF.md` L223 (counter-weight notation during `B1–B3`):** L217–220 groups the newly inserted `A` (in `INC1` `b_wait/B1–B3`) and `B` (in `INC2` `B2b/B3`) inside `CTRL` until `(B3)` completes `u_b`, so the formula at L223 should note that the `A`/`B` inside `CTRL` contributes $+1$ (equivalently, the pending indicator stays $1$ until `(B3)` finishes and moves `A` into $C_1$ / `B u_b` into $C_2$). Purely notational; counter conservation is exact.
2. **`PROOF.md` L280 (`S1-close` right context):** L280 says `(S1-clean) & (S1-close): Require a right neighbor \gamma \in \mathcal{C}_1 (type U or H, never P!)`, whereas L127 (`S1-close`) and L146 (`S2-close`) actually take `\gamma \in \mathcal{C}_1 \cup \mathcal{P}_1` (resp. `\mathcal{C}_2 \cup \mathcal{P}_2`). Soundness is unaffected (`H \to U` preserves weight `0` and `(I1)–(I5)`).
3. **`verify.py` `check_invariant` (`L659`, `L888–894`) & `verify_ast_clean` (`L983–998`):** `verify.py`'s `check_invariant` omits `(I1)` reachability (`reachable_configs` unused), `(I4)`, and strict stale-vs-fresh `(I3)` checks, and `verify_ast_clean` omits `complex`/`ast.Pow` (all independently verified strictly by our blind audit scripts and external AST check above).

---

## 4. Gate 3 Handoff Notes

Handing to an idle watcher strictly distinct from Gate 2 (`watch-2`). Gate 3 must run the full independent novelty checklist — including **mandatory `api.github.com/search/issues` (`#1194`)** and **`#1245` synonym-shift reading** — and follow up on Gate 2's uncovered scope (`notes/novelty-gate2-watch-2.md`: `OA filter=cites:W1977983588` `429` until `04:40Z`, non-arXiv citing papers `s11047-025-10041-w`, `s41965-025-00182-3`, `j.tcs.2019.10.003`, `j.tcs.2017.12.014`, `j.tcs.2016.09.008`, `j.tcs.2021.08.037`, `FI-2020-1873`, `978-3-319-13749-0_15`, `232018.2025.13.6`, *"Three Classes of Alphabetic Flat Splicing P Systems"*, and *TCS* **436** VoR metadata).
