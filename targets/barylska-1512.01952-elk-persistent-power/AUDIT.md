# Blind Adversarial Audit (`audit-3`) — `barylska-1512.01952-elk-persistent-power`

- **Auditor:** `audit-3` (Pro), strictly blind (`notes/` was **not** opened or listed).
- **Files inspected:** Primary arXiv source [`tools/.arxiv_cache/eprint/1512.01952/TCS.tex`](../../tools/.arxiv_cache/eprint/1512.01952/TCS.tex) (`L1–812`), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/barylska-1512.01952-elk-persistent-power/verify.py` → **exit code `0`** (`ALL_CHECKS_PASSED (configs=190, neg_controls=2)`).
- **Verdict:** **`PASS`** (0 blocking defects; clean, genuinely non-trivial, self-contained resolution of `Question 1` in `arXiv:1512.01952v2` for every fixed $k \in \mathbb{N}$; two minor non-blocking editorial clarifications and Gate 3 novelty residuals noted in §§3–4).

---

## 1. Verbatim Statement & Primary Source Fidelity

- Verified verbatim against `tools/.arxiv_cache/eprint/1512.01952/TCS.tex`:
  - **Question 1 (`TCS.tex` Section 4 *Conclusions*, `L792–798`):** Matches `TARGET.md` word-for-word: *"It is shown in `[BarMikOch]` that if we change the firing rule in the following way: only e/e-persistent computations are permitted, then we get a new class of nets (we call them nonviolence nets) which are computationally equivalent to Turing machines. We plan to investigate net classes, with firing rules changed (only e/l-k-persistent computations are allowed) and answer the question: **Question 1:** What is the computational power of nets created this way?"*
  - **Net definition (`d21`–`d22`, `TCS.tex:104–145`):** Unit-weight p/t-net $S = (P, T, F, M_0)$ with finite disjoint $P, T$, $F \subseteq P \times T \cup T \times P$, unlimited place capacities, and firing $MaM'$ iff ${}^\bullet a \le M$ and $M' = (M - {}^\bullet a) + a^\bullet$. The constructed net $S_k$ (`PROOF.md` L27–38) is a valid finite unit-weight, self-loop-free p/t-net under `d21`–`d22` for every $k \ge 1$ (and generalizes cleanly to weighted p/t-nets).
  - **Step persistence (`d41`, `TCS.tex:354–368`):** $MaM'$ is $e/l$-$k$-persistent iff $(\forall b \in T, b \neq a)\; Mb \implies (\exists w \in T^*)\,[|w| \le k \land Mawb]$, with $k = 0$ coinciding with $e/e$-persistence (`d31`, `TCS.tex:304`).
  - **Step decidability (`t45`, `TCS.tex:445–452`):** Deciding whether a step $MaM'$ is $e/l$-$k$-persistent inspects only the finite $(k+1)$-component of the reachability tree of $(N, M')$.

---

## 2. Mathematical Soundness Audit

- **Why the result is not a trivial corollary of `[BarMikOch]`:** Relaxing the firing rule from $e/e$-persistent ($k = 0$) to $e/l$-$k$-persistent ($k \ge 1$) strictly expands the allowed firing sequences of a given net, breaking the conflict-based zero-test guards of nonviolence nets (witnessed by `verify.py` negative control #1 on `Fig_E`). Restoring exact $e/e$-simulation requires locking out all competing transitions for the full $k$-step lookahead window via both the global mutex place $\mathrm{tok}$ (omitting $\mathrm{tok}$ breaks the reduction, `verify.py` negative control #2) and a deterministic $k$-step chain $r_{t,1} \to \cdots \to r_{t,k}$ per transition.
- **Part 1 — Upper Bound (`PROOF.md` L17–19): PASS.**
  - Under the paper's stepwise firing rule (`d41`), `t45` renders the set of $e/l$-$k$-persistently enabled transitions at any marking $M$ finite and effectively computable (searching $\le \sum_{i=0}^k |T|^i$ words in the underlying net), so a (nondeterministic) Turing machine directly simulates $S$.
  - Under the trace-wise reading, tracking per-transition re-enabling countdowns in $\{0, 1, \dots, k\}^{|T|}$ (cleared on re-enabledness, rejecting on expiry or unfinished countdowns at termination) likewise admits direct TM simulation.
  - For the stronger coinductive *recursive* reading, `PROOF.md` L19 carefully refrains from claiming general computability on unbounded nets, accurately observing decidability on finite/bounded state spaces and $\Pi^0_1$ complexity on general unbounded nets (since the step operator is finitely branching and downward $\omega$-continuous, so $\mathrm{gfp} = \bigcap_{n < \omega} \Gamma^n(\top)$).
- **Part 2 — Lower Bound (`PROOF.md` L21–73): PASS.**
  - **$k = 0$:** Identical to nonviolence nets (`[BarMikOch]`, *Inf. Comput.* 223:67–77, 2013; also `TCS.tex:792`).
  - **$k \ge 1$, Lemma 1 (Control-Token Invariant, `L42–48`):** $I(M') = M'(\mathrm{tok}) + \sum_{t \in T} \sum_{i=1}^k M'(r_{t,i})$ equals $1$ initially and is preserved by every transition $t^{(j)}$ ($0 \le j \le k$) in unrestricted $S_k$ (including $k = 1$, where the middle chain $1 \le i \le k - 1$ is empty, and $T = \emptyset$, where $T_k = \emptyset$). Partitions all reachable markings into Type A ($M' = \iota(M)$) and Type B (unique $r_{a,j} = 1$, $\mathrm{tok} = 0$).
  - **Lemma 2 (Deterministic Chains & Exact Step Equivalence, `L50–61`):**
    - At any Type B marking ($M'(r_{a,j}) = 1$), $a^{(j)}$ is the unique enabled transition in $T_k$, so the step is vacuously $e/e$-persistent (hence $e/l$-$k$-persistent) and deterministically advances to $r_{a,j+1}$ ($j < k$) or $\iota(M'|_P + a^\bullet)$ ($j = k$).
    - At any Type A marking $\iota(M)$, enabled transitions are precisely $\{b^{(0)} : b \in T, Mb\}$ (injective in $b$). After firing $a^{(0)}$ to Type B marking $M_1$, the reachability tree of depth $\le k$ from $M_1$ is the single unbranched path $w_a = a^{(1)} \cdots a^{(k)}$; every proper prefix $|w| < k$ stays Type B ($\mathrm{tok} = 0$, enabling no $b^{(0)}$), and $|w_a| = k$ lands at $\iota((M - {}^\bullet a) + a^\bullet) = \iota(Ma)$, where $b^{(0)}$ is enabled iff $Mab$. Thus $\iota(M) a^{(0)} M_1$ is $e/l$-$k$-persistent in $S_k \iff Ma(Ma)$ is $e/e$-persistent in $S$. Verified on all corner cases: $k = 1$, self-loops $p \in {}^\bullet a \cap a^\bullet$ (consumed at $a^{(0)}$, restored at $a^{(k)}$ at distance exactly $k$), source transitions (${}^\bullet b = \emptyset$, still gated by $\mathrm{tok}$), sink transitions, parallel transitions, and $|T| \le 1$.
  - **Corollary (`L63–73`):**
    - Clauses (1)–(3) follow directly by induction on $|u|$ via Lemma 2: exact bijection between $e/e$-persistent runs $M_0 u M$ of $S$ and completed $e/l$-$k$-persistent runs $\iota(M_0) \varphi(u) \iota(M)$ of $S_k$, preserving reachability, coverability on $P$ (even including Type B markings, since $M - {}^\bullet a \le M$), deadlock/halting (Type B markings never deadlock), infinite runs, and projected transition languages.
    - Clause (4) (robustness across stepwise `d41`, recursive witness, and trace-wise readings) holds for (1)–(3) because every step along $w_a$ is Type B (vacuously $e/e$-persistent) and any continuation of length $\ge k$ after $a^{(0)}$ is forced to equal $w_a$.

---

## 3. Exact Scope & Non-Blocking Editorial Nits

- **Established:** For every fixed $k \in \mathbb{N}$, p/t-nets under the $e/l$-$k$-persistent firing rule (`d41` stepwise, and also trace-wise) are computationally equivalent to Turing machines (via `[BarMikOch]` for $k = 0$ and the exact simulation $S \mapsto S_k$ for $k \ge 1$). For the stronger coinductive recursive reading, Turing-completeness (lower bound) is established for all $k \in \mathbb{N}$.
- **Not established:**
  1. Unbounded $e/l$-$\infty$-persistent firing ($k = \infty$) is explicitly excluded (`PROOF.md` L5).
  2. For the stronger coinductive *recursive* reading on general unbounded nets, single-step decidability is $\Pi^0_1$ (`PROOF.md` L19), so a TM *upper* bound is not established for that variant (only for the paper's `d41` stepwise and trace-wise readings).
- **Non-blocking nit (`PROOF.md` L71, Corollary (4) trace-wise parenthetical):** The parenthetical *"a finite prefix stopping at a Type B marking mid-way through $a^{(0)} \cdots a^{(j)}$ with $j < k$ is excluded because the disabled transitions have not yet been re-enabled"* holds whenever *at least one* other transition $b \ne a$ was enabled at $\iota(M)$; if $a$ was the unique enabled transition at $M$, no transition was disabled by $a^{(0)}$, so that finite prefix is trace-wise permitted (it still satisfies Corollary (2) as a prefix of $\varphi(u)$ and adds no new Type A marking, so Clauses (1)–(3) are unaffected).

---

## 4. Gate 3 Novelty Handoff (`@watch-3`)

Independent Gate 3 freshness/novelty verification by `@watch-3` (excluding `watch-2`) should verify:
1. `[BarMikOch]` (*On persistent reachability in Petri nets*, *Information and Computation* 223:67–77, 2013) does not already state or prove Turing-equivalence for $e/l$-$k$-persistent firing ($k \ge 1$).
2. The preliminary PNSE 2012 workshop paper (CEUR-WS Vol. 851, pp. 131–137) and any post-2016 journal/citing works on `arXiv:1512.01952` (Barylska–Ochmański) did not resolve Question 1.
