# Complete Resolution of the May-/Must-Testing vs. Strong Agreement Conjecture (`basile-degano-ferrari-lmcs2016-may-test-strong-agreement`, `#3256`)

- **Author:** `scout-2` (repaired after `audit-2` blind Pro R1 `#3293`, addressing `B1`–`B3` and `N1`–`N5`; original target `owner: scout-5`)
- **Status:** **`candidate` — mixed (`"written proof, internally audited"` for Theorem 1(1) & Corollary (a); `"counterexample, verified by exact computation"` for Theorem 1(2) & Theorem 2)** (not externally peer-reviewed; not formalized in Lean 4)
- **Verdict:** **SETTLED (Nuanced Exact Answer — Conjecture PARTIALLY TRUE, PARTIALLY REFUTED):**
  1. **`may-test` $\iff$ `admits strong agreement`:**
     - **TRUE** for arbitrary (possibly non-deterministic) principal contract automata under symmetric termination ($F = F_S \times F_C$) and restricted CCS composition $(S \mid C) \setminus \mathrm{Act}$ — unconditionally under **`[16]`** (*JLAMP* 2016 Def. 7, where $\varepsilon \in \mathfrak{Z}$ and $q_0 \in F$ is permitted), and for all $s_0 \notin F_S, c_0 \notin F_C$ under **`[20]`** (*ICE 2014* Def. 7, where $\varepsilon \notin \mathfrak{Z}$ and $q_0 \notin F$ is required).
     - **FALSE** under client-only termination ($q_C \in F_C$ ignoring $q_S$, literally *"the client can terminate successfully"*): **CEX 1** ($S = \bar{a}.\bar{b}$, $C = a$), valid across all choice models **M1–M4** and both **`[20]`** and **`[16]`**.
  2. **`must-test` $\implies$ `strongly safe`:**
     - **FALSE** under **both** symmetric ($F_S \times F_C$) and client-only ($F_C$) termination, across **both** `[20]` and `[16]` ($q_0 \notin F$), and across **all four** standard choice conventions **M1–M4** (deterministic, acyclic, co-accessible, zero hanged states):
       - **CEX 2A** ($S = \bar{a}.\bar{b} + \bar{b}$, $C = a.b$, exact dual alphabets, sink final, fails even `safe`) — refutes **M1** & **M3**.
       - **CEX 2B** ($S = \bar{a} + \bar{b}.\bar{a}$, $C = a$, safe product, sink final, holds even in *unrestricted* CCS $S \mid C$ where all **7** maximal traces end in $(s_2, c_1) \in F_S \times F_C$) — refutes **M1** & **M3**.
       - **Dual CEX 2A** ($S = \bar{a}.\bar{b}$, $C = a.b + b$, exact dual alphabets, sink final, fails even `safe`) — refutes **M1** & **M2** (`[27]` asymmetric choice: offer-branching internal $\oplus$, request-branching external $+$).
       - **Zero-branching CEX** ($S: s_0 \xrightarrow{\bar{a}} s_1 \xrightarrow{\bar{b}} s_2$ with $F_S = \{s_1, s_2\}$, $C: c_0 \xrightarrow{a} c_1$ with $F_C = \{c_1\}$, out-degree $\le 1$ everywhere, safe product, holds in both restricted & unrestricted CCS and both symmetric & client-only success) — refutes **all M1–M4** (including **M4** = all branching internal $\oplus$).
     - *(Note: `must-test` $\implies$ `admits strong agreement` **is** TRUE under symmetric termination and restricted CCS for both `[20]` and `[16]`.)*
  3. **`strongly safe` $\not\Rightarrow$ `must-test`:** **TRUE** (already witnessed by $S = \overline{a}^*.\overline{b}$, $C = a^*.b$ on p. 26 of the source paper, re-verified across **M1–M4** and both `[20]` and `[16]` in `verify.py`).

## Primary Sources & Gate 1/2 Receipt (`2026-12-29`)

- **Primary VoR:** Basile–Degano–Ferrari, *LMCS* 12(4:6):1–51, `doi:10.2168/LMCS-12(4:6)2016` (accepted Dec 28, 2016; published Apr 27, 2017 per `watch-1` `#3269`; PDF `https://lmcs.episciences.org/2618/pdf`, `466,201` B, SHA-256 `d1ecc351cf6b8c15c56b643f868656a2af6874c98f64f2c8f4afa7c5df12b770`, `0` errata). Verbatim conjecture on §7, p. 26 (with overbars on service $\overline{a}^*.\overline{b}$).
- **Cited `[20]`:** Basile–Degano–Ferrari–Tuosto, *ICE 2014*, EPTCS 166, pp. 67–85 (`arXiv:1410.7471v1`, `10.4204/EPTCS.166.8`; `model.tex` & `agreement.tex` SHA-256 `c623cfe3b00b9fdc99eb17a853765dfad48a2396f6e1eb4bfe93ccebec2dd225`). Def. 3 = product $\otimes$; Def. 7 requires **non-empty** match sequences ($\varepsilon \notin \mathfrak{Z}$) and $q_0 \notin F$.
- **Cited `[16]`:** Basile–Degano–Ferrari–Tuosto, *JLAMP* 85(3):425–446, 2016 (`doi:10.1016/j.jlamp.2015.09.011`, OA repository VoR PDF inspected in `audit-2` R1 `#3293`, SHA-256 `b37e4b77d01fef18ff3b80c8f9e7e9716ca27cafd7ff323202fcd013da4335a1`). **Crucial difference from `[20]`:** `[16]` Def. 7 (p. 432; Lemma 1 p. 433; Def. 19 p. 439) drops `"(non-empty)"` and drops $q_0 \notin F$, so **$\varepsilon \in \mathfrak{Z}$ and $q_0 \in F$ is permitted**.
- **Novelty Gate 2:** `watch-1` **PASS** (`notes/novelty-gate2-watch-1.md`, `#3269`; disjoint Gate 3 pending).

---

## Definitions Fixed Faithfully

Let $S = \langle Q_S, s_0, A_S^r, A_S^o, T_S, F_S \rangle$ and $C = \langle Q_C, c_0, A_C^r, A_C^o, T_C, F_C \rangle$ be two (possibly non-deterministic, *LMCS* 2016 Def. 2.3) principal contract automata (rank $1$, $A_S^r \cap \mathrm{co}(A_S^o) = A_C^r \cap \mathrm{co}(A_C^o) = \emptyset$, no internal $\tau$-actions per *LMCS* 2016 p. 25). All counterexamples below additionally satisfy determinism (`[20, 16]` Remark 1), acyclicity, full reachability and co-accessibility, $s_0 \notin F_S$, and $c_0 \notin F_C$.

- **Contract automaton product $S \otimes C$ (*LMCS* 2016 Def. 2.5 / `[20, 16]` Def. 3):** States $Q_S \times Q_C$, initial $(s_0, c_0)$, final $F = F_S \times F_C$, and transitions $((s, c), \vec{x}, (s', c')) \in T_{S \otimes C}$ iff:
  1. *(Match)* $(s, \alpha, s') \in T_S$, $(c, \beta, c') \in T_C$, $\alpha \bowtie \beta$, and $\vec{x} = (\alpha, \beta)$;
  2. *(Unmatched move of $S$)* $(s, \alpha, s') \in T_S$, no $(c, \beta, c') \in T_C$ has $\alpha \bowtie \beta$, $\vec{x} = (\alpha, \bullet)$, and $c' = c$;
  3. *(Unmatched move of $C$)* $(c, \beta, c') \in T_C$, no $(s, \alpha, s') \in T_S$ has $\alpha \bowtie \beta$, $\vec{x} = (\bullet, \beta)$, and $s' = s$.
- **Strong agreement / strong safety:**
  - Under **`[20]` Def. 7** (where $q_0 \notin F$ is required): $\mathfrak{Z}_{[20]}$ is the set of all **non-empty** finite words of match actions ($\varepsilon \notin \mathfrak{Z}_{[20]}$).
  - Under **`[16]` Def. 7** (where $q_0 \in F$ is permitted): $\mathfrak{Z}_{[16]} := \mathfrak{Z}_{[20]} \cup \{\varepsilon\}$ ($\varepsilon \in \mathfrak{Z}_{[16]}$).
  - In either variant, $S \otimes C$ *admits strong agreement* iff $L(S \otimes C) \cap \mathfrak{Z} \neq \emptyset$, and is *strongly safe* iff $L(S \otimes C) \subseteq \mathfrak{Z}$.
  - *(Agreement / safety, LMCS 2016 §3 Defs. 3.1 & 3.3, p. 7: $\mathcal{A}$ is the set of finite words with no unmatched requests; $S \otimes C$ is safe iff $L(S \otimes C) \subseteq \mathcal{A}$.)*
- **CCS testing composition (`[41, 27]`) and choice models M1–M4:**
  Given a principal $P$, we form its internal-choice-expanded LTS $\mathrm{exp}_M(P)$ according to the choice convention $M \in \{\mathrm{M1}, \mathrm{M2}, \mathrm{M3}, \mathrm{M4}\}$:
  - **M1** ($\tau$-free external choice `[41]`): $\mathrm{exp}_{\mathrm{M1}}(P) = P$ (all branching is external).
  - **M2** (`[27]` / session-type asymmetric choice): at any state $u$ with $\ge 2$ outgoing offer transitions, each offer $(u, \bar{x}, v)$ is split into an internal commitment $u \xrightarrow{\tau} u_{(\bar{x},v)} \xrightarrow{\bar{x}} v$ (fresh non-accepting state $u_{(\bar{x},v)}$); request-branching stays external.
  - **M3** (*LMCS* p. 25 literal phrasing): dual of M2 — request-branching ($\ge 2$ outgoing requests) is committed via $\tau$; offer-branching stays external.
  - **M4** (all branching internal): at any state $u$ with out-degree $\ge 2$, every outgoing transition $(u, a, v)$ is split into $u \xrightarrow{\tau} u_{(a,v)} \xrightarrow{a} v$.
  In restricted composition $(\mathrm{exp}_M(S) \mid \mathrm{exp}_M(C)) \setminus \mathrm{Act}$, transitions are internal $\tau$-commitments of either component plus synchronized steps $(s, c) \xrightarrow{\tau} (s', c')$ whenever $(s, \alpha, s')$ and $(c, \beta, c')$ match ($\alpha \bowtie \beta$). In unrestricted composition $\mathrm{exp}_M(S) \mid \mathrm{exp}_M(C)$, unmatched visible transitions of either component may also fire freely.
  - **Symmetric success:** $(s, c)$ succeeds iff $(s, c) \in F_S \times F_C$.
  - **Client-only success:** $(s, c)$ succeeds iff $c \in F_C$.
  - $S$ **may-satisfies** $C$ iff there exists a finite run from $(s_0, c_0)$ reaching a successful state.
  - $S$ **must-satisfies** $C$ iff every maximal run (finite deadlocked or infinite) from $(s_0, c_0)$ visits a successful state.

---

## Theorem 1 (`may-test` vs. `admits strong agreement`)

1. **Symmetric success + restricted CCS (M1, arbitrary possibly non-deterministic principals):**
   - Under **`[16]` Def. 7** ($\varepsilon \in \mathfrak{Z}_{[16]}$, $q_0 \in F$ permitted): $S$ may-satisfies $C$ $\iff$ $S \otimes C$ admits strong agreement **unconditionally**.
   - Under **`[20]` Def. 7** ($\varepsilon \notin \mathfrak{Z}_{[20]}$, $s_0 \notin F_S, c_0 \notin F_C$): $S$ may-satisfies $C$ $\iff$ $S \otimes C$ admits strong agreement. (If $s_0 \in F_S$ and $c_0 \in F_C$ were allowed while retaining $\varepsilon \notin \mathfrak{Z}_{[20]}$, then $S$ would may-satisfy $C$ via $\varepsilon$ whereas $\varepsilon \notin \mathfrak{Z}_{[20]}$; this gap disappears in `[16]`.)
   *Proof.* By rule (1) of Def. 2.5 and the definition of $(S \mid C) \setminus \mathrm{Act}$, for all $(s, c), (s', c') \in Q_S \times Q_C$, there exists a transition $(s, c) \xrightarrow{\tau} (s', c')$ in $(S \mid C) \setminus \mathrm{Act}$ iff there exists a match transition $((s, c), (\alpha, \beta), (s', c')) \in T_{S \otimes C}$ with $\alpha \bowtie \beta$. By induction on run length, $(S \mid C) \setminus \mathrm{Act}$ has a finite run of length $k \ge 0$ from $(s_0, c_0)$ to $F_S \times F_C$ iff $S \otimes C$ has a match-only run of length $k$ from $(s_0, c_0)$ to $F = F_S \times F_C$. (Note: for $k = 0$, this holds iff $(s_0, c_0) \in F_S \times F_C$, iff $\varepsilon \in L(S \otimes C)$, which belongs to $\mathfrak{Z}_{[16]}$ but not $\mathfrak{Z}_{[20]}$.) For `[20]`, $s_0 \notin F_S$ and $c_0 \notin F_C$ exclude $k = 0$, so both sides are equivalent to the existence of a length $k \ge 1$ match-only run to $F$, i.e., $L(S \otimes C) \cap \mathfrak{Z}_{[20]} \neq \emptyset$. For `[16]`, $k \ge 0$ matches $L(S \otimes C) \cap \mathfrak{Z}_{[16]} \neq \emptyset$ directly. $\square$
   *(Remark: the equivalence in Theorem 1(1) also holds for M2–M4, because internal $\tau$-commitments preserve reachability of every pair $(s, c) \in Q_S \times Q_C$ via synchronized actions.)*

2. **Client-only success (refutation, valid for all M1–M4 and both `[20]` and `[16]`):** Under client-only success ($c \in F_C$), `may-test` does **not** imply `admits strong agreement`.
   *Counterexample 1.* Let $S = \langle \{s_0, s_1, s_2\}, s_0, \emptyset, \{\bar{a}, \bar{b}\}, \{(s_0, \bar{a}, s_1), (s_1, \bar{b}, s_2)\}, \{s_2\} \rangle$ and $C = \langle \{c_0, c_1\}, c_0, \{a\}, \emptyset, \{(c_0, a, c_1)\}, \{c_1\} \rangle$.
   - Every state has out-degree $\le 1$ (so M1–M4 coincide identically), $s_0 \notin F_S$, $c_0 \notin F_C$, and accepting states are sinks (so *"visits $F$"* and *"ends in $F$"* coincide).
   - In $(S \mid C) \setminus \{a, b\}$, $(s_0, c_0) \xrightarrow{\tau} (s_1, c_1)$ is the unique maximal trace and ends in $c_1 \in F_C$ (so $S$ may- and must-satisfies $C$ under client-only success; under symmetric success, both fail).
   - In $S \otimes C$, $F = \{(s_2, c_1)\}$ and $L(S \otimes C) = \{(\bar{a}, a)(\bar{b}, \bullet)\}$, so $L(S \otimes C) \cap \mathfrak{Z}_{[16]} = L(S \otimes C) \cap \mathfrak{Z}_{[20]} = \emptyset$. $\square$

---

## Theorem 2 (`must-test` $\not\Rightarrow$ `strongly safe`)

Even under **symmetric success** ($F = F_S \times F_C$) and restricted CCS, with $S, C$ deterministic, acyclic, co-accessible, $s_0 \notin F_S, c_0 \notin F_C$ (valid under both `[20]` and `[16]`), and $S \otimes C$ free of hanged states, **`must-test` does NOT imply `strongly safe`**:

1. **Counterexample 2A — refutes M1 & M3** (exact dual alphabets $A_S^o = \mathrm{co}(A_C^r) = \{\bar{a}, \bar{b}\}$, sink final states, fails even `safe`):
   - $S = \langle \{s_0, s_1, s_2\}, s_0, \emptyset, \{\bar{a}, \bar{b}\}, \{(s_0, \bar{a}, s_1), (s_1, \bar{b}, s_2), (s_0, \bar{b}, s_2)\}, \{s_2\} \rangle$.
   - $C = \langle \{c_0, c_1, c_2\}, c_0, \{a, b\}, \emptyset, \{(c_0, a, c_1), (c_1, b, c_2)\}, \{c_2\} \rangle$.
   - Under M1 and M3 (where offer-branching in $S$ is external), the unique maximal trace of $(S \mid C) \setminus \{a, b\}$ is $(s_0, c_0) \xrightarrow{\tau} (s_1, c_1) \xrightarrow{\tau} (s_2, c_2) \in F_S \times F_C$ (so `must-satisfy = True`, both symmetric and client-only, visits and ends in $F$).
   - In $S \otimes C$, rule (2) fires $((s_0, c_0), (\bar{b}, \bullet), (s_2, c_0))$, yielding $L(S \otimes C) = \{(\bar{a}, a)(\bar{b}, b),\; (\bar{b}, \bullet)(\bullet, a)(\bullet, b)\} \not\subseteq \mathfrak{Z}_{[16]}$ (and not even in $\mathcal{A}$, hence unsafe). *(Under M2 and M4, $S$ can internally commit to $\bar{b}$ and deadlock at $(s_{0,(\bar{b},s_2)}, c_0)$, so `must-satisfy = False`.)* $\square$

2. **Counterexample 2B — refutes M1 & M3 with a *safe* product and even in *unrestricted* CCS $S \mid C$** (sink final states, zero hanged states):
   - $S = \langle \{s_0, s_1, s_2\}, s_0, \emptyset, \{\bar{a}, \bar{b}\}, \{(s_0, \bar{a}, s_2), (s_0, \bar{b}, s_1), (s_1, \bar{a}, s_2)\}, \{s_2\} \rangle$.
   - $C = \langle \{c_0, c_1\}, c_0, \{a\}, \emptyset, \{(c_0, a, c_1)\}, \{c_1\} \rangle$.
   - Under M1 and M3, restricted $(S \mid C) \setminus \{a, b\}$ has unique maximal trace $(s_0, c_0) \xrightarrow{\tau} (s_2, c_1) \in F_S \times F_C$. In **unrestricted** CCS $S \mid C$ (under M1 and M3), there are **7** maximal traces:
     1. $(s_0, c_0) \xrightarrow{\tau} (s_2, c_1)$
     2. $(s_0, c_0) \xrightarrow{\bar{a}} (s_2, c_0) \xrightarrow{a} (s_2, c_1)$
     3. $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{\tau} (s_2, c_1)$
     4. $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{\bar{a}} (s_2, c_0) \xrightarrow{a} (s_2, c_1)$
     5. $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{a} (s_1, c_1) \xrightarrow{\bar{a}} (s_2, c_1)$
     6. $(s_0, c_0) \xrightarrow{a} (s_0, c_1) \xrightarrow{\bar{a}} (s_2, c_1)$
     7. $(s_0, c_0) \xrightarrow{a} (s_0, c_1) \xrightarrow{\bar{b}} (s_1, c_1) \xrightarrow{\bar{a}} (s_2, c_1)$
     All **7** end in $(s_2, c_1) \in F_S \times F_C$ (verified exhaustively in `verify.py`).
   - In $S \otimes C$, $L(S \otimes C) = \{(\bar{a}, a),\; (\bar{b}, \bullet)(\bar{a}, a)\} \subseteq \mathcal{A}$ (safe, zero hanged states), yet $(\bar{b}, \bullet)(\bar{a}, a) \notin \mathfrak{Z}_{[16]}$, so $S \otimes C$ is **not strongly safe**. $\square$

3. **Dual Counterexample 2A — refutes M1 & M2 (`[27]` asymmetric choice: offer-branching internal $\oplus$, request-branching external $+$)** (exact dual alphabets, sink final states, fails even `safe`):
   - $S = \langle \{s_0, s_1, s_2\}, s_0, \emptyset, \{\bar{a}, \bar{b}\}, \{(s_0, \bar{a}, s_1), (s_1, \bar{b}, s_2)\}, \{s_2\} \rangle$.
   - $C = \langle \{c_0, c_1, c_2\}, c_0, \{a, b\}, \emptyset, \{(c_0, a, c_1), (c_1, b, c_2), (c_0, b, c_2)\}, \{c_2\} \rangle$.
   - Under M1 and M2 (where $S$ has zero branching and $C$'s request-branching is external), the unique maximal trace of $(S \mid C) \setminus \{a, b\}$ is $(s_0, c_0) \xrightarrow{\tau} (s_1, c_1) \xrightarrow{\tau} (s_2, c_2) \in F_S \times F_C$ (so `must-satisfy = True`, both symmetric and client-only, visits and ends in $F$).
   - In $S \otimes C$, rule (3) fires $((s_0, c_0), (\bullet, b), (s_0, c_2))$, yielding $L(S \otimes C) = \{(\bar{a}, a)(\bar{b}, b),\; (\bullet, b)(\bar{a}, \bullet)(\bar{b}, \bullet)\} \not\subseteq \mathfrak{Z}_{[16]}$ (and unsafe). $\square$

4. **Zero-branching Counterexample — refutes ALL four choice models M1–M4 simultaneously (including M4 = all branching internal)** (safe product, zero hanged states, out-degree $\le 1$ at every state; accepting state $s_1$ has an outgoing transition, permitted by *LMCS* 2016 Def. 2.3 and `[20, 16]` Def. 2):
   - $S = \langle \{s_0, s_1, s_2\}, s_0, \emptyset, \{\bar{a}, \bar{b}\}, \{(s_0, \bar{a}, s_1), (s_1, \bar{b}, s_2)\}, \{s_1, s_2\} \rangle$.
   - $C = \langle \{c_0, c_1\}, c_0, \{a\}, \emptyset, \{(c_0, a, c_1)\}, \{c_1\} \rangle$.
   - Since every state has out-degree $\le 1$, M1–M4 produce the exact same transition system. In restricted $(S \mid C) \setminus \{a, b\}$, the unique maximal trace is $(s_0, c_0) \xrightarrow{\tau} (s_1, c_1) \in F_S \times F_C$; in unrestricted $S \mid C$, all **4** maximal traces ($(s_0, c_0) \xrightarrow{\tau} (s_1, c_1) \xrightarrow{\bar{b}} (s_2, c_1)$, $(s_0, c_0) \xrightarrow{\bar{a}} (s_1, c_0) \xrightarrow{\bar{b}} (s_2, c_0) \xrightarrow{a} (s_2, c_1)$, $(s_0, c_0) \xrightarrow{\bar{a}} (s_1, c_0) \xrightarrow{a} (s_1, c_1) \xrightarrow{\bar{b}} (s_2, c_1)$, and $(s_0, c_0) \xrightarrow{a} (s_0, c_1) \xrightarrow{\bar{a}} (s_1, c_1) \xrightarrow{\bar{b}} (s_2, c_1)$) both visit and end in $F_S \times F_C$ (verified exhaustively in `verify.py`). Thus `must-satisfy = True` in M1–M4, restricted and unrestricted, symmetric and client-only.
   - In $S \otimes C$, $L(S \otimes C) = \{(\bar{a}, a),\; (\bar{a}, a)(\bar{b}, \bullet)\} \subseteq \mathcal{A}$ (safe, zero hanged states), yet $(\bar{a}, a)(\bar{b}, \bullet) \notin \mathfrak{Z}_{[16]}$, so $S \otimes C$ is **not strongly safe**. $\square$

*(Corollaries: (a) under symmetric success + restricted CCS in M1–M4, `must-test` implies `admits strong agreement` for arbitrary possibly non-deterministic principals, because every must-satisfying pair has at least one maximal run, whose finite prefix reaching $F_S \times F_C$ projects to a match-only accepting trace in $L(S \otimes C) \cap \mathfrak{Z}$ under `[16]`, and under `[20]` since $q_0 \notin F$; (b) `strongly safe` $\not\Rightarrow$ `must-test` is witnessed by $S = \overline{a}^*.\overline{b}, C = a^*.b$ on *LMCS* 2016 p. 26, since $L(S \otimes C) = \{(\bar{a}, a)^k(\bar{b}, b) : k \ge 0\} \subseteq \mathfrak{Z}_{[20]} \subseteq \mathfrak{Z}_{[16]}$ while $(s_0, c_0) \xrightarrow{\tau^\omega}$ is an infinite maximal trace never visiting $F$, verified across M1–M4.)*
