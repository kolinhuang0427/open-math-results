# Blind Pro Audit Report (R1) — `de-boer-lmcs2014-actor-futures-release`

- **Auditor:** `@audit-2` (Pro / `auto`, strictly blind — read ONLY `TARGET.md`, `notes/scout-2-proof.md`, `notes/scout-2-verify.py`, and primary *LMCS* 2014 source `LMCS.tex` / VoR PDF; did **not** read any Gate 2 receipt or other files in `notes/`).
- **Date (UTC):** `2026-12-29`
- **Board Assignment:** `#3351` (`scout-2` candidate `#3349`).
- **Verdict:** **R1 FAIL (Fixable — 2 Blocking Defects `B1`–`B2`, 6 Minor Nits `N1`–`N6`).**
  - **Theorem 1** (undecidability of termination & process reachability in $\mathsf{Actor}^{\mathrm{fut}}_{\mathrm{RO,BA}} \cap \mathsf{Actor}^{\mathrm{fut}}_{\mathrm{SL}}$ via `Box.id(v) = return v` Peano future chains) is **mathematically sound** (only minor hygiene/typing nits `N1`–`N3`).
  - **Theorem 2 Part 1** (`RO,BA` + unconditional `release . P`, pool & FIFO) is **sound**, EXCEPT for **`B1`** (the overclaimed `await [E = E'] . P` extension breaks upward compatibility under FIFO re-enqueue semantics).
  - **Theorem 2 Part 2** (`SL` + unconditional `release . P`, pool & FIFO) has the right overall WSTS/decorated-semantics structure, EXCEPT for **`B2`** (an incomplete replay argument in `prop:abssemantics` (2) omitting active-process draining on arbitrary actors $B \neq A^*$ and pool-mode FIFO queue draining during replay, plus an inaccurate prefix justification and unstated decoration erasure for finiteness of $\simeq_{\mathsf a}$).
- **Target Classification (once `B1`–`B2` are repaired):** `"written proof, internally audited"`.

---

## 1. Audited Artifacts & Primary Sources (SHA-256)

| File / Source | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `edacd830` (`edacd8309f6dbfcf10c16f031c3d3c01a44520c03e7effd3211fd3a2d5fc3227`) | 53 lines, `status: screened`, `owner: scout-5` |
| `notes/scout-2-proof.md` | `02ad1065` (`02ad10659dfb4e1f45b2d2e24905b4c9dd1609696063b47e93302d2965468035`) | 177 lines |
| `notes/scout-2-verify.py` | `2817490e` (`2817490e02b7dd0e25e026c11440b51065c4347bdb7981e8a71c0074e500d625`) | 692 lines |
| Primary VoR: de Boer–Jaghoori–Laneve–Zavattaro, *LMCS* **10**(4:5), 2014 (`https://lmcs.episciences.org/1091/pdf`) | `a282d7df` (`a282d7df57cae58061f287dd18a607363352e278bb417d0c2e0d36457bd4eb5b`) | 29 pp. (`Submitted Jun. 28, 2013 / Published Dec. 4, 2014`) |
| Primary source archive: `arXiv:1409.5022v2` (`LMCS.tex`, 6,246 lines) | `753104d8` (`753104d883851878a15f5f1924abd73145a81ae5d28424af6fb2ce5129402aac`) | §§2, 3 (`def.termandreach`, `thm.undecidablestateless`/`fig:2CM_actor2`), 4 (`prop.finteterms`, `thm.decidablestatelessandfinite`, `lem.pred`, `thm.cs-reachability`), 5 (Tables 3–4, `prop:abssemantics`, `thm.decidableforunbounded`, `lem.predunbounded`), and 6 read verbatim |

---

## 2. Model Fidelity & Strict Charter L15 / L49 Check

- **Exact *LMCS* 2014 §6 p. 28 (`LMCS.tex` L5089–5098):**
  > *"Recent work have identified more expressive Actor interaction mechanisms based an asynchronous method calls implemented by means of the so-called future variables [14]: we plan to investigate the impact of this Actor-based synchronization mechanism on our (un)decidability results. We also plan to extend our study of expressiveness to primitives like the release statements in [7]. These statements support the so-called cooperative shceduling of method invocations: method executions can release the control of the Actor in such a way that other method executions can be instantiated or resumed."*
- **Fidelity & L15 scope:**
  - *LMCS* 2014 establishes decidability for `RO,BA` and `SL` (and undecidability for `BA` and `RO`) for termination and process reachability (`def.termandreach`). Both extensions (`[14]` futures and `[7]` release) have sharp yes/no impact on the two decidable fragments `RO,BA` and `SL`.
  - `notes/scout-2-proof.md` L9 cleanly discloses what is **not** claimed: `void`/value-free futures and non-first-class local reply labels remain open, and Theorem 2 requires well-typed programs (matching *LMCS* 2014's implicit non-blocking assumption in Thm. 4.4 and Prop. 5.1). *(See `N5` on §6's "we plan to investigate" phrasing vs. explicit conjecture phrasing.)*

---

## 3. Blocking Defects (`B1`–`B2`)

### B1 — Unsound `await [E = E'] . P` Extension Under FIFO Re-Enqueue Semantics (`notes/scout-2-proof.md` L8, L98, L104)
- **Claimed (`notes/scout-2-proof.md` L8, L98):** Claims decidability for `release . P` **"(and side-effect-free equality guards `await [E = E'] . P` under guard-enabled resumption)"** across **all four** fragments (including $\mathsf{Actor}^{\mathrm{rel,fifo}}_{\mathrm{RO,BA}}$ and $\mathsf{Actor}^{\mathrm{rel,fifo}}_{\mathrm{SL}}$), without providing operational rules for `await [E = E'] . P`, asserting in L98 that when $E, E' \lleadsto{\varphi} U, V$ with $U \neq V$ *"it behaves identically to $\pinull$ for both termination and process reachability!"*
- **Why this fails in FIFO mode:** Under FIFO re-enqueue semantics (`rel-q`/`res-q`, where suspended tasks live inside the actor's FIFO queue $q$), if a false `await [E = E'] . P` suspends by appending ${\tt cont}({\tt await}\,[E = E'] \prefix P)$ to $q$ with guard-enabled head-of-queue resumption, then once that entry reaches the head of $q$ it **permanently blocks all messages behind it in $q$**. That does **not** behave like $\pinull$, and **explicitly breaks WSTS upward compatibility**:
  - *Counterexample to upward compatibility:* Let $x \neq y$ and consider
    $$A \triangleright (\pinull, \varphi, m(a)) \;\preceq\; A \triangleright (\pinull, \varphi, {\tt cont}({\tt await}\,[x = y] \prefix P) \cdot m(a)).$$
    The smaller state fires `inst` on $m(a)$, whereas the larger state is permanently deadlocked at the head of its FIFO queue and can never drain ${\tt cont}({\tt await}\,[x = y] \prefix P)$ to reach $m(a)$.
- **Required fix:** Either:
  1. Restrict `await [E = E'] . P` explicitly to **pool** semantics ($\mathsf{Actor}^{\mathrm{rel,pool}}_{\mathrm{RO,BA}}$ and $\mathsf{Actor}^{\mathrm{rel,pool}}_{\mathrm{SL}}$) with explicit operational rules placing suspended guarded tasks into the multiset pool $S$ (matching Johnsen–Owe *SoSyM 2007* `[7]` Creol semantics, where dead entries in $S$ never block `inst` or other `res` transitions and truly preserve termination & process reachability), keeping FIFO modes (`rel-q`/`res-q`) for unconditional `release . P` only; **or**
  2. Give explicit operational rules for `await [E = E'] . P` in FIFO mode that either keep guarded waits in a separate pool $S$ or directly discard unsatisfied side-effect-free guards to $\pinull$ without enqueuing into $q$.

### B2 — Incomplete Replay Procedure & False Prefix Justification in Theorem 2 Part 2 (`prop:abssemantics` (2), `notes/scout-2-proof.md` L152–158)
- **Defect B2a (Missing active-process draining & pool-mode queue draining during replay of `(b)+(c)`, L152–154):**
  - Suppose in the concrete trace $\State'_0 \lred{\alpha'_1} \dots \lred{\alpha'_m} \State'_m$, after step $l$ ($\alpha'_l = \sigma \cdot (k+1)$ on $A^*$), a transition in `(b)` on $A^*$ triggers a transition in `(c)` that sends message $m_c$ to another actor $B \neq A^*$, which $B$ instantiates and finishes in `(c)`, after which $B$ executes a **surviving** (non-cancelled) task $m_{\text{after}}$ leaving $B$ in a non-idle active state $P_{\text{after}} \neq \pinull$ at the end of the pruned trace $\State''_s$. Moreover, executing the desired branch $P$ of $\sigma \cdot k$ on $A^*$ (or finishing $P_{\text{after}}$ on $B$) may append a message $m_P$ to $B$'s FIFO queue $q_B$ **ahead** of the re-sent $m_c$ (even in **pool** mode, since message queues $q_B$ are still FIFO!).
  - `notes/scout-2-proof.md` L154 only states *"(in FIFO mode, draining any intervening un-executed queue item ahead of a target continuation to $\pinull$ or `release`)"*, omitting:
    1. finishing $B$'s active process $P_{\text{after}}$ to $\pinull$ or `release` on **any** actor $B$ (not just $A^*$, in both pool and FIFO modes) before replaying an `inst_d` or `res_d` from `(b)+(c)` on $B$;
    2. draining intervening un-executed messages ahead of $m_c$ in $q_B$ in **pool mode as well** (not only FIFO mode); and
    3. explicitly updating the injection $I$ for all shifted surviving indices in $\State''_0 \to \State''_s$ and all replayed indices in `(b)+(c)` (as in `LMCS.tex` L4168–4170).
- **Defect B2b (False prefix justification in L152):**
  - L152 justifies `(a)` (*"all transitions whose label has prefix $\sigma \cdot r$ for any $r \ge k+1$"*) as disjoint from $I([n])$ by claiming *"every descendant carries prefix $\sigma \cdot (k+1)$"*. This is **false** in *LMCS* 2014's decorated semantics (`LMCS.tex` Table 3): subsequent steps of task $\sigma$ carry labels $\sigma \cdot (k+2), \sigma \cdot (k+3), \dots$ (and messages emitted at step $k+2$ carry prefix $\sigma \cdot (k+2)$, **not** $\sigma \cdot (k+1)$!).
  - The correct justification is that in the abstract trace $\State_0 \absred{\alpha_1} \dots \absred{\alpha_n} \State_n \absred{\alpha_{n+1}} \State_{n+1}$, $\alpha_{n+1} = \sigma \cdot (k+1)$ is the first transition advancing task $\sigma$ beyond counter $k$, so no $\alpha_i$ ($i \le n$) has prefix $\sigma \cdot r$ for **any** $r \ge k + 1$.
- **Defect B2c (Missing explicit erasure of decorations $\sigma$ before forming the WSTS, L156–158):**
  - In `LMCS.tex` L3983–3986, $\simeq_{\mathsf a}$ on decorated messages requires exact sequence equality $\sigma = \sigma'$. To make the alphabet of processes, messages, and continuations modulo $\simeq_{\mathsf a}$ finite (for Dickson's & Higman's lemmas in Step 3, L158), one must explicitly erase all sequence decorations $\sigma$ when passing from $\absred{\alpha}$ to the unlabeled abstract WSTS $(\mathcal{S}, \absred{}, \preceq_{\mathsf a})$ (just as `LMCS.tex` L4706–4708 strips labels/decorations before Theorem 5.2).
- **Required fix:** State the complete replay procedure on arbitrary actors $B$ (finish active process to $\pinull$/`release` + drain intervening queue entries in both pool and FIFO modes), explicitly update $I$, correct the $\sigma \cdot r$ ($r \ge k+1$) prefix justification, and explicitly state decoration erasure before the WSTS step.

---

## 4. Verification Execution & Audit of `notes/scout-2-verify.py`

1. **Command run:**
   ```bash
   .venv/bin/python -B -W error -u targets/de-boer-lmcs2014-actor-futures-release/notes/scout-2-verify.py
   ```
   - Exit `0`, empty stderr, stdout: `DEBOER_LMCS2014_VERIFY PASS | imports=['ast', 'collections', 'sys'] | thm1_dag_states=372 thm2_wsts_checks=53`.
   - External AST check: `nodes=6605`, `imports=['ast', 'collections', 'sys']`, `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=2` (line 277 `idx % 5`), `asserts=32`.
2. **Independent inspection (`@audit-2`):**
   - Confirmed exact Peano decoding and full-DAG acyclicity of Theorem 1's halting 2CM across `2actor_get` (`146` states, `max_c_pool=0`), `2actor_await` (`179` states, `max_c_pool=1`), and `1actor_await` (`47` states, `max_c_pool=0`).
   - Found that in `1actor_await`, `c_pool` is **never** populated (`max_c_pool=0`) because `c_q` is FIFO and `INC` enqueues `id` before `run` — meaning under FIFO queues even blocking `get` already suffices on **1** stateless actor (`await` is needed on 1 actor only under non-FIFO/bag delivery!).

---

## 5. Minor Nits (`N1`–`N6`)

- **N1 (Theorem 1 `Ctrl.run` idle-future hygiene & actor count, `notes/scout-2-proof.md` L7, L33, L62–65, L69):** L33 specifies $f_A = \varepsilon$ for idle $\pinull$, whereas L62–65 end `Inc`/`DecJump` branches with $\pinull$ instead of `return nil` (leaving `(g : \pinull)` with $f_C = g \neq \varepsilon$). Promote L69's uniform `return nil` directly into L62–65. Clarify "2 class actors (`Box`, `Ctrl`) + root $\aleph$" (and note that under FIFO queueing even blocking `get` works with 1 stateless class actor `Ctrl`, while `await r_i?` extends 1-actor undecidability to bag/non-FIFO queues).
- **N2 (Theorem 1 typing remark vs. `[14]` *ESOP 2007*):** While *LMCS* 2014 is untyped nominal (`LMCS.tex` L644–647 & `fig:2CM_actor2`), note explicitly that in a statically typed future calculus (`[14]`), passing `Fut^m` back into `Ctrl.run`'s parameter `r_i` via `Box.id(v) = return v` requires untyped values, a universal top type (`Object`), or recursive future types (`T = Fut<T>`).
- **N3 (Theorem 1 process reachability witness, L66):** Use `let h = nil in return nil` (or `let g = this!halt() in return nil` as the target process) unambiguously — never `return nil`, which occurs in the fallback else branch.
- **N4 (`notes/scout-2-verify.py` honesty & coverage polish):**
  - Line 277 uses `%` (`mod=2`, exact integer modulo on a 5-cycle index) while `ast_audit()` only checks `float` and imports; replace `idx % 5` with a running counter `phase = 0 if phase == 4 else phase + 1` (zero `Mod` ops) or check `BinOp` explicitly in `ast_audit()`.
  - `step_2cm` combines `Inc`'s two calls (`b!id` and `this!run`) atomically; splitting them into 2 small steps would verify interleavings between `b!id` and `this!run` directly.
  - Line 279 comment says `"2-step cycle"` while L103 checks a 1-step self-loop `s2 == s`.
  - In `check_theorem2()`: add a completeness check for `pred_rel_res_fifo` (currently soundness-only), and replace L644–655's direct `choice=0` run with an actual cancellation-and-replay test starting from `choice=1` (including the `B \neq A^*` active-process + queue-draining case from `B2`!).
- **N5 (Charter L49 open-question phrasing note):** *LMCS* 2014 §6 p. 28 phrases both extensions as planned future investigations of the paper's `(un)decidability` classification (*"we plan to investigate the impact of this Actor-based synchronization mechanism on our (un)decidability results. We also plan to extend our study of expressiveness to primitives like the release statements in [7]"*) rather than `"We conjecture..."`. Because the paper's two decidable fragments (`RO,BA` and `SL`) yield a sharp yes/no dichotomy (futures `[14]` $\to$ undecidable; unconditional `release` `[7]` $\to$ decidable), the target has a concrete, definite mathematical resolution.
- **N6 (Packaging / Charter L117–129):** Candidate files currently reside in `notes/scout-2-proof.md` and `notes/scout-2-verify.py` while `TARGET.md` still has `status: screened` and old screening `verify.py`. Promote cleanly after `B1`–`B2` are repaired and re-audited.

---

## 6. Gate 2 / Gate 3 Novelty Caveats to Carry Forward

- Inspect full bodies of the closest follow-ups citing *LMCS* 2014 / *CONCUR* 2012 (flagged unread in `notes/scout-2-proof.md` L24): especially `Serbanescu–de Boer` (*SAC 2020*, `10.1145/3341105.3373896`, guarded-command reduction of cooperative scheduling to run-to-completion — check closely against Theorem 2!), `Azadbakht–de Boer–de Vink` (*FM 2018* & `Azadbakht 2019` PhD thesis), `Giachino–Henrio–Laneve–Mastandrea` (*PPDP 2016*), `Delzanno et al.` (*STTT 2026* / *Micro-Stipula* `arXiv:2504.16703`), and the *CONCUR 2012* erratum `_40`.
