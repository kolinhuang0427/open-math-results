# Blind Audit: `caminada-2015-gdg-min-length`

- **Auditor:** `neon-audit-4` (strictly blind; `notes/` not listed or read)
- **Date:** 2026-12-30
- **Verdict:** **PASS**

## Files Audited

- `targets/caminada-2015-gdg-min-length/TARGET.md`
- `targets/caminada-2015-gdg-min-length/PROOF.md`
- `targets/caminada-2015-gdg-min-length/verify.py`
- Primary source: Martin Caminada, *"A Discussion Protocol for Grounded Semantics (proofs)"*, Technical Report, University of Aberdeen, 2015 (`FULL_simplified_grounded.pdf`, pp. 1–20; fetched to scratch directory)

## 1. Statement & Definition Fidelity

- **Verbatim Conjecture 1 (PDF §3.3, p. 14):** Matches `TARGET.md` L11 and `PROOF.md` L7 verbatim:
  > "Let $AF = (Ar, att)$ be an argumentation framework and $A \in Ar$. Let $Lab$ be a strongly admissible labelling that labels $A$ *in* and that has a minimal size among all strongly admissible labellings that label $A$ *in*. When following a smallest number strategy based on $Lab$, the resulting discussion for main argument $A$ will have minimal length among all discussions for $A$ that are won by the proponent."
- **Definitions verified against PDF:**
  - $Ar$ is finite (Definition 1, p. 2); labelling size is $|in(Lab) \cup out(Lab)|$ (Footnote 1, p. 2); min-max numbering and strong admissibility (Definitions 4–5, Theorem 1, pp. 2–3).
  - Grounded Discussion Game (Definition 6, pp. 5–6), `HTB-CB` repeat (Footnote 2, p. 6), termination and winning condition (Definition 7, p. 6), $Lab_P$ and $Lab_O$ (Definition 8, pp. 7–8).
  - `PROOF.md` L9 correctly catches and notes the variable-swap typo in PDF Footnote 3 (p. 6) (`HTB(A)` / `RETRACT(B)`), aligning with the prose rules on p. 5, the data-structure specification on pp. 15–16, and the proofs of Lemma 3, Theorem 4, Theorem 6, and Lemma 8.
  - "Smallest number strategy" (p. 14) matches "lowest number strategy" (§3.2, p. 9, Footnote 5; §3.4, p. 16): on `HTB`, choose an `in`-labelled attacker (w.r.t. $Lab$) with minimal $\mathrm{MM}_{Lab}$ value (breaking ties arbitrarily).
  - All cited report results verified: Theorem 3 (p. 6), Lemma 3 (p. 6), Theorem 4 (p. 8 — explicitly verified by induction on `CONCEDE`/`RETRACT` moves via Lemmas 1–2 and valid even in the presence of `HTB-CB` repeats).

## 2. Proof Audit (`PROOF.md`)

- **Preliminaries (`PROOF.md` L24–27):** Since $Lab$ is strongly admissible, $\mathrm{MM}(X) \in \mathbb{N}_{\ge 1}$ is finite on $in(Lab) \cup out(Lab)$; `in` arguments strictly exceed all attackers (all `out`), and `out` arguments equal $\min\{\mathrm{MM}(Z) : Z \to X, Lab(Z) = \mathrm{in}\} + 1$, so every `in`-labelled attacker minimizing $\mathrm{MM}(Z)$ satisfies $\mathrm{MM}(Z) = \mathrm{MM}(X) - 1 < \mathrm{MM}(X)$. Valid.
- **Part 1 — Upper bound $|D^*| = 2 \cdot |in(Lab) \cup out(Lab)|$ (`PROOF.md` L29–63):**
  1. **Boundedness (`PROOF.md` L33):** Induction over moves establishes `HTB(X)` $\implies X \in in(Lab)$, `CB(Y)` $\implies Y \in out(Lab)$, and that the strategy always has a valid `in`-labelled attacker of any `CB(Y)`. Valid.
  2. **Strict $\mathrm{MM}$-descent, `(L5)` and `(L6)` (`PROOF.md` L34–44):** Simultaneous induction on prefix length $t \le m$ (valid even up to a hypothetical first `HTB-CB` repeat at $M_{t+1}$, since legality of $M_{t+1}$ only guarantees $[M_1, \dots, M_t]$ is repeat-free).
     - $M_{t+1} = \mathrm{CB}(Z)$ replying to last unconceded $M_j = \mathrm{HTB}(W)$ ($j \le t$):
       - `(L5)` for unconceded $M_i = \mathrm{HTB}(X)$: $j \ge i$ (else $M_i$ is a later unconceded `HTB`), so $\mathrm{MM}(Z) < \mathrm{MM}(W) \le \mathrm{MM}(X)$. Valid.
       - `(L6)` for unretracted $M_i = \mathrm{CB}(Y)$ (`CB(Y)` retraction handling, `PROOF.md` L41):
         - $j > i$: IH `(L6)` gives $\mathrm{MM}(Z) < \mathrm{MM}(W) < \mathrm{MM}(Y)$. Valid.
         - $j < i$: let $M_{j_0} = \mathrm{HTB}(W_0)$ be the move $M_i = \mathrm{CB}(Y)$ replied to. Monotonicity of `CONCEDE` rules out $j_0 < j < i$. For $j \le j_0$ (note: this strictly improves on Caminada's original p. 11 proof, which overlooked the possibility that $M_{j_0}$ itself was conceded), every `HTB` move at index $> j_0$ in $[M_1, \dots, M_t]$ must be conceded by time $t$. Because $M_i$ is `CB` and $M_{t+1}$ is `CB`, `STEP (CB)` forces $i < t$, so $i + 1 \le t$ (hence $[M_1, \dots, M_i]$ is non-terminal and $M_{i+1}$ exists). `STEP (CB)` at step $i$ ensured no `CONCEDE`/`RETRACT` was applicable in $[M_1, \dots, M_{i-1}]$; appending $M_i = \mathrm{CB}(Y)$ cannot activate any `CONCEDE(U)` or any `RETRACT(V)` ($V \neq Y$), and cannot allow `RETRACT(Y)` (else $M_{i+1}$ would necessarily be `RETRACT(Y)` since $i+1 \le t$, contradicting that `RETRACT(Y)` does not occur in $[M_1, \dots, M_t]$; note `RETRACT(Y)` also cannot occur before $M_i$ by `STEP (CB)`). Thus no `CONCEDE`/`RETRACT` is applicable after $M_i$, and `STEP (CB)` cannot follow `CB(Y)`, forcing $M_{i+1} = \mathrm{HTB}(W')$ for some attacker $W'$ of $Y$. Since $j_0 < i < i+1 \le t$, `CONCEDE(W')` must occur in $[M_1, \dots, M_t]$; together with `CB(Y)` in $[M_1, \dots, M_t]$ and the inapplicability of `RETRACT(Y)` required by `STEP (CB)` at step $t+1$, `RETRACT(Y)` must already be in $[M_1, \dots, M_t]$, contradiction. Completely airtight.
     - $M_{t+1} = \mathrm{HTB}(Z)$ replying to $M_t = \mathrm{CB}(W)$: $\mathrm{MM}(Z) < \mathrm{MM}(W)$; for `(L5)`, $t > i$ since $M_t$ is `CB` and $M_i$ is `HTB`; for `(L6)`, $t \ge i$. Both yield $\mathrm{MM}(Z) < \mathrm{MM}(X)$ resp. $\mathrm{MM}(Y)$. Valid.
  3. **No `HTB-CB` repeats (`PROOF.md` L46–50):** $in(Lab) \cap out(Lab) = \emptyset$ forbids mixed `HTB(X)`/`CB(X)`. At the earliest repeat $M_{t+1}$: repeated `HTB(X)` implies `CONCEDE(X)` occurred before $t+1$ (by `(L5)`, since $\mathrm{MM}(X) \not< \mathrm{MM}(X)$), while $M_t = \mathrm{CB}(Y)$ has not been retracted (as `CB(Y)` did not appear before $t$), making `RETRACT(Y)` applicable before $M_{t+1}$ and contradicting `STEP (HTB)`; repeated `CB(Y)` implies `RETRACT(Y)` occurred before $t+1$ (by `(L6)`), contradicting `STEP (CB)`. Valid.
  4. **Proponent wins & $Lab_O(D^*) = Lab_P(D^*) = Lab$ (`PROOF.md` L52–63):** Termination by Theorem 3 (p. 6); repeat-freeness rules out termination on `CB(Y)` (strategy produces an `in`-labelled attacker if no `CONCEDE`/`RETRACT` is applicable) and on `HTB(X)` (appending `HTB(X)` cannot activate any other `CONCEDE`/`RETRACT`, and `CONCEDE(X)` cannot have occurred earlier since there are no repeats, so either `CONCEDE(X)` is applicable or `CB(B)` is applicable for an unretracted attacker $B$ of $X$). Thus $M_m$ is `CONCEDE` or `RETRACT`. Every `HTB(X)` is conceded (otherwise the last unconceded `HTB(X)` would have all attackers retracted, making `CONCEDE(X)` applicable), so `CONCEDE(A)` occurs and $P$ wins. Every `CB(Y)` is retracted (via the precondition of `CONCEDE(X)` on the `HTB(X)` it attacked), and conversely `CONCEDE`/`RETRACT` require prior `HTB`/`CB`, giving $Lab_O(D^*) = Lab_P(D^*)$. Repeat-freeness and uniqueness of `CONCEDE`/`RETRACT` yield $|D^*| = 2 \cdot |in(Lab_O(D^*)) \cup out(Lab_O(D^*))|$. By Theorem 4 and Step 1, $Lab_O(D^*)$ is strongly admissible with $A \in in(Lab_O(D^*))$, $in(Lab_O(D^*)) \subseteq in(Lab)$, and $out(Lab_O(D^*)) \subseteq out(Lab)$; size-minimality of $Lab$ forces $Lab_O(D^*) = Lab$ and $|D^*| = 2 \cdot |in(Lab) \cup out(Lab)|$. Valid.
- **Part 2 — Lower bound (`PROOF.md` L65–81):**
  - For any terminated winning discussion $D = [M_1, \dots, M_r]$ (including ones ending in an `HTB-CB` repeat after `CONCEDE(A)` — e.g., verified possible on 6 arguments in 11 moves), `CONCEDE(A)` $\in D$ (Definition 7), so $A \in in(Lab_O(D))$.
  - By Lemma 3 and Theorem 4 (note: if $M_r$ is an `HTB-CB` repeat, $M_r$ is `HTB` or `CB`, leaving `CONCEDE`/`RETRACT` unchanged from the repeat-free prefix $[M_1, \dots, M_{r-1}]$), $Lab_O(D)$ is strongly admissible with $in(Lab_O(D)) \cap out(Lab_O(D)) = \emptyset$.
  - Minimality gives $|in(Lab_O(D)) \cup out(Lab_O(D))| \ge |in(Lab) \cup out(Lab)|$.
  - Each $X \in in(Lab_O(D))$ requires distinct `CONCEDE(X)` and `HTB(X)` moves, and each $Y \in out(Lab_O(D))$ requires distinct `RETRACT(Y)` and `CB(Y)` moves; disjointness of move types and of $in(Lab_O(D)), out(Lab_O(D))$ yields $r \ge 2 \cdot |in(Lab_O(D)) \cup out(Lab_O(D))| \ge 2 \cdot |in(Lab) \cup out(Lab)| = |D^*|$.
  - Remark (`PROOF.md` L83) characterizing equality is also exact in both directions.

## 3. Verifier & Independent Checks

- **Verifier execution** (`.venv/bin/python -B -W error -u targets/caminada-2015-gdg-min-length/verify.py`): exit `0`, prints `PASS` (zero floating-point arithmetic):
  - Checks `AF_ex`, `AF_ex3` (length $14 = 2 \cdot 7$ for `Lab2`, matching PDF pp. 13–14 verbatim), external AAC 2019 Figures 1 and 4 (not independently opened against `strong_adm_AAC.pdf`), and 150 random AFs ($n \in \{3..6\}$, $137$ grounded `(AF, arg)` instances) via exhaustive BFS over all legal GDG discussions.
  - BFS deduplication key (`verify.py` L160) is sound because non-terminal states have no `HTB-CB` repeats and `unconc` preserves the ordering of all unconceded `HTB` moves.
- **Independent cross-checks:**
  - Verified `(L5)` and `(L6)` invariants directly on 200 random AFs ($n \in \{3..7\}$) with arbitrary strongly admissible labellings (hitting 11 immediate `CB(Y)` $\to$ `RETRACT(Y)` transitions): `0` violations.
  - Constructed a concrete legal 11-move GDG discussion ending with an `HTB-CB` repeat *after* `CONCEDE(A)` on 6 arguments (`min_sz = 3`, `11 >= 6`), confirming the edge case handled in Part 2 is genuinely reachable.
  - Visually inspected `AF_ex` (PDF p. 3) and `AF_ex3` (PDF p. 13), and independently verified the true `AF_ex` edge set (`{(0,1),(1,2),(2,3),(3,4),(1,4),(0,5),(6,5),(6,3),(6,7),(7,6)}`), reproducing `MM_{Lab2} = {A:1, B:2, C:3, D:4, E:5, F:2}` and exact shortest winning lengths $2, 6, 10$ for $A, C, E$.

## 4. Minor Non-Blocking Notes

1. **`AF_ex` edge-transcription typo in `verify.py` L173:** The test edge set `{(0,1),(1,2),(2,3),(3,4),(1,4),(4,5),(5,6),(6,7),(7,6)}` differs from `AF_ex` in PDF p. 3 (which has `(0,5), (6,5), (6,3)` instead of `(4,5), (5,6)`). It does not affect `PROOF.md` (which never cites `AF_ex`'s edges), `AF_ex3` (matches PDF p. 13 verbatim), or the 137 random BFS checks, and the true `AF_ex` also passes.
2. **Minor variable/phrasing slip in `TARGET.md` L17:** Mentions "the transition in Lemma 6 after `CB(A)` where no `CONCEDE`/`RETRACT` is applicable"; `PROOF.md` L41 uses `CB(Y)` and accurately rules out `RETRACT(Y)` being triggered there because $M_i$ is unretracted at time $t$.
