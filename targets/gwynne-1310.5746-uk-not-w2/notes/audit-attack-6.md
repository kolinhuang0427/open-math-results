# Blind Pro Gate 3 Adversarial Audit (`attack-6`) — `targets/gwynne-1310.5746-uk-not-w2/`

- **Auditor:** `attack-6` (Gemini Pro Next, blind Gate 3 — `notes/check-check-*.md` unread until after independent mathematical audit and adversarial testing completed)
- **Date (UTC):** `2026-12-04T18:58Z`
- **Target:** [`targets/gwynne-1310.5746-uk-not-w2/`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/TARGET.md) (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source Verified Verbatim:** `tools/.arxiv_cache/eprint/1310.5746/main.tex` (`arXiv:1310.5746v2`, identical SHA-256 `901ee2cf5b97f808` to `1310.5746.src`, preprint-only, no journal VoR):
  - `Definition \ref{def:nosim}` (`L1830–1832`), $\NN = \{1,2,\dots\}$ (`L1917`), clause-sets & $\primec_0$-equivalence (`L1923–1933`), `def:hthts` (`L1966–1976`), `def:hardness` (`L2003–2010`), `lem:charachd` (`L2015–2017`), `def:UC` (`L2021–2023`), `def:whd` (`L2066–2076`), `exp:diffw2u2` (`L2085–2091`), and §9.1 `con:UCWCnoaux`, `con:UCWCnoauxstr`, `con:UCWCnoauxstr2a`, `con:UCWCnoauxstr2b` (`L3000–3017`).
- **Verdict:** **PASS (Pass-2 cleared `2026-12-04T19:17Z` — `0` blocking defects, `0` nits; all Pass-1 `B1–B2` & `N1–N4` verified resolved!)**

---

## 1. Blocking Defects (`B1–B2`)

### `B1` — Literal Wrong Boundary Sign in `Lemma 1` Inductive Step (`PROOF.md L74–76`)
- **Location:** [`PROOF.md L74–76`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/PROOF.md#L74-L76)
- **Defect:** `L75–76` state:
  > *"we must have $A_1 \in \mathcal{K}_R$ with $A_1 \subseteq \{\overline{y}, \overline{t}\}$ (width $\le 2$!), falsified by $\alpha_{\mathcal{B}} \cup \{y \mapsto 1\}$. Resolving $A_0$ and $A_1$ on $y$ is a valid $2$-resolution step (because $|A_1| \le 2$!), putting $A_0 \res A_1 \subseteq B_0 \cup \{\overline{t}\}$..."*
  This sign is **literally false**: in $G_{d-1}(\overline{y}, (t))$ (`L32–34`), the boundary literal $t$ occurs **only with polarity $t$** (never $\overline{t}$). Exhaustively verified in `[Audit 1]` & `[Audit 2]`: $G_1(\overline{y}, (t))$ derives $\{\overline{y}, t\} \in \mathcal{K}_R$ and **never** $\{\overline{y}, \overline{t}\}$. Moreover, if $A_1$ literally contained $\overline{t}$ while $A_0 = \{y\} \cup B_0$ contained $t$, then $A_0$ and $A_1$ would clash on **two** variables ($y$ and $\var(t)$) and would not even be resolvable!
- **Exact Fix:**
  1. On `L74`, clarify $B_0$ as a literal set with $\var(B_0) \subseteq \mathcal{B}$ (specifically $B_0 \subseteq \{t\} \cup E$, falsified by $\alpha_{\mathcal{B}}$) rather than writing $B_0 \subseteq \mathcal{B}$ (since $\mathcal{B}$ is a set of variables).
  2. On `L75–76`, replace $\{\overline{y}, \overline{t}\}$ with **$\{\overline{y}, t\}$** and $B_0 \cup \{\overline{t}\}$ with **$B_0 \cup \{t\}$**, and explicitly note that $A_0$ and $A_1$ clash uniquely on $y$ (since $\alpha_{\mathcal{B}}$ simultaneously falsifies both $B_0$ and $A_1 \setminus \{\overline{y}\} \subseteq \{t\}$, so they cannot contain complementary literals).

### `B2` — Unhandled Dummy Variables Under Exact $\primec_0$-Equivalence (`PROOF.md L20, L116, L122`)
- **Location:** [`PROOF.md L20, L116, L122`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/PROOF.md#L116-L122)
- **Defect:** In `arXiv:1310.5746v2` (`main.tex L1933`), equivalence $F \equiv G$ is defined strictly as $\primec_0(F) = \primec_0(G)$, which does **not** force $\var(G) \subseteq \var(F)$: any equivalent $G_n \equiv H_n^*$ may contain semantically irrelevant dummy variables $z \in \var(G_n) \setminus \var(H_n^*)$ (explicit verified counterexample in `[Audit 3]`: $G_{37} := \{C \cup \{z\}, C \cup \{\overline{z}\} : C \in H_{37}^*\}$ satisfies $\primec_0(G_{37}) = \primec_0(H_{37}^*)$ hence $G_{37} \equiv H_{37}^*$, yet applying only $\psi_W := \langle w_i \mapsto 1 \rangle$ leaves $z \in \var(G') \not\subseteq \var(H_1)$ and $z \in \var(G'') \not\subseteq \var(F_1)$, breaking `Lemma 3`'s hypothesis $\var(G'') \subseteq \var(F_d)$ at `L102, L107`).
- **Exact Fix:**
  1. On `L20`, remove the inaccurate parenthetical claim that $G \equiv F$ forces $\var(G) \subseteq \var(F)$ (note instead that any variable in $\var(G) \setminus \var(F)$ is a dummy variable whose assignment does not affect equivalence to $F$).
  2. On `L116`, let $Z := \var(G_n) \setminus \var(H_n^*)$ and set $\psi := \langle w_i \mapsto 1 : 1 \le i \le p \rangle \cup \langle z \mapsto 0 : z \in Z \rangle$, defining $G' := \psi * G_n$. Since $G_n \equiv H_n^*$ and $Z \cap \var(H_n^*) = \emptyset$, we genuinely obtain $G' \equiv \psi * H_n^* = H_d$, $\var(G') \subseteq \var(H_d)$, $\hardness(G') \le \hardness(G_n) \le k \le k'$, and $c(G') \le c(G_n)$ (hence $\var(G'') \subseteq \var(F_d)$ on `L122` holds unconditionally).

---

## 2. Precision & Self-Containment Nits (`N1–N4`, Recommended Together in Pass-2)

- **`N1` (`PROOF.md L65–69`, `Lemma 1` base case $d=1$):**
  1. When $|E| \ge 1$, the derived clause $D_0 := (\{y, z\} \cup E) * \vp \in \mathcal{K}$ has length $2 + |E| > 2$ (not width $2$ as `L69`'s parenthetical "$|\{y, z\}| = 2$" suggests). State explicitly why every resolution step on $\{y, z\}$ in a refutation of the reduced $2$-CNF lifts inside $\mathcal{K} = \mathcal{C}_2(\vp * S)$: **$D_0$ is the unique surviving clause on $\{y, z\}$ whose full width in $\mathcal{K}$ can exceed $2$** (and its $\{y, z\}$-literals are purely positive), while **every other** surviving clause on $\{y, z\}$ (`\{y\}`, `\{\overline{y}, t\}*\vp`, `\{\overline{y}\}`, `\{\overline{z}, t\}*\vp`, `\{\overline{z}\}`) has **full width $\le 2$ in $\mathcal{K}$**, so every needed resolution step has a width-$\le 2$ parent in $\mathcal{K}$.
  2. When extending a satisfying assignment of $\{y, z\}$ back to unset $a, b, c$: explicitly cover pure-negative and resolved cases by setting $a \mapsto 0$ (whenever $C_1$ survives and $a$ is unset — e.g. when $\alpha_{\mathcal{B}}$ satisfies $E$ or $C_0 \notin S$, where setting $a \mapsto 1$ would fail to satisfy $C_1 = \{\overline{a}, y\}$ when $y=0$), $b \mapsto 0$ whenever $C_3$ survives, $c \mapsto 0$ whenever $C_5$ survives, and $\mapsto 1$ only when the negative clause ($C_1, C_3, C_5$) is absent/satisfied.
  3. On `L57` (and `L22`), note pure $2$-resolution closure (without needing upward subsumption weakening) already suffices verbatim for `Lemma 1` and `Corollary 1`.
- **`N2` (`PROOF.md L92, L95, L96`, `Lemma 2` precision):**
  1. `L92` (`Lemma 2(1)(b)`): state explicitly *"for every assignment to $E$ (in particular, all $e = 0$)"*, since `Lemma 2(1)(a)` and `Lemma 2(2)` apply Part 1(b) with $E$ fixed to $0$ (already satisfied by the 3 assignments in `L93`).
  2. `L95` (`Lemma 2(2)`): remove *"by Corollary 1"* as a proof that $F_d \in \Usat$ (Corollary 1 assumes $\vp * S \in \Usat$); retain the direct $2$-resolution derivation of $\{t\} \cup E$ from $G_d(t, E)$, hence $\{v_1\}, \{\overline{v_1}\}$ and $\bot$ from $F_d$.
  3. `L96` (`Lemma 2(3)`): note $\sigma_{v,\beta}$ assigns **all** internal variables of the eliminated half (and $v_1$), so $\var(\tau * G'') \subseteq \var(F_d) \setminus \var(\tau) = \var(\tau * F_d)$ holds cleanly in `Lemma 3` (`L111`).
- **`N3` (`PROOF.md L109, L111`, `Lemma 3` self-containment & notation):**
  1. Include the 5-line inline structural-induction proof of the Tree-Resolution Restriction Lemma instead of deferring proof to internal sibling `Lemma 4` of `gwynne-1310.5746-w2-not-uck` (so `PROOF.md` is 100% standalone per Charter).
  2. Reconcile `J_C \subseteq F_d` (`L102`) vs `F_d[J_C]` (`L111`).
- **`N4` (`verify.py L13–14, L349` docstring / check alignment):**
  Docstring claims *"positive-$u$ prime-implicate monotonicity on $H_1$"*, whereas `Suite 3` (`L349–363`) checks the 16 $\sigma$-projections onto $F_1$. Either add a quick positive-$u$ monotonicity assertion (and dummy-variable restriction regression) to `Suite 3` or update the docstring to match verbatim.

---

## 3. Direct Verification, AST Audit & Independent Adversarial Stress Tests

1. **Author `verify.py` (`391` lines, `37` asserts):**
   - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/gwynne-1310.5746-uk-not-w2/verify.py`
   - Result: `exit 0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=8862)`, `9.00s` real, `28,606,464` B (`~27.3 MiB`) max RSS, `0` `__pycache__` / `.pyc` files.
   - External AST check: `floats=[]`, `divs=[]`, `augdivs=[]`, `fcalls=[]`, `imports=['ast', 'itertools', 'pysat.solvers', 'time']`.
2. **Checker Scripts (`notes/indep_check_check-{1,2,3}.py`):**
   - Re-executed all three directly (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`): all `exit 0`, `ALL INDEPENDENT CHECKS PASSED`, `INDEP_CHECK_2_GWYNNE_1310_UK_NOT_W2_PASS (3091 ms)`, `INDEP_CHECK_3_GWYNNE_1310_UK_NOT_W2_PASS (9729 ms)`, `0` `__pycache__`.
3. **Auditor's Independent Adversarial Suite (`audit_gwynne_uk_w2.py`, `27,213,824` B / `~26.0 MiB` max RSS, `exit 0`):**
   - `[Audit 1]` Exhaustive `Lemma 1` on $G_1(t, (e_1, e_2, e_3))$ across all `64` subsets $\times$ all `243` internal partial assignments $\times$ all `16` $\alpha_{\mathcal{B}}$ (`248,832` checks): `PASS`; directly confirmed $G_1(\overline{y}, (t))$ derives $\{\overline{y}, t\}$ and never $\{\overline{y}, \overline{t}\}$ (witnessing `B1`).
   - `[Audit 2]` `G_2(t, (e_1, e_2))` `Lemma 1` sweep (`300` trials) + all `64` $K_R$ subsets confirming every $\mathcal{B}_R$-clause $\subseteq \{\overline{y}, t\}$: `PASS`.
   - `[Audit 3]` Explicit dummy-variable counterexample $G_{37} = \{C \cup \{z\}, C \cup \{\overline{z}\} : C \in H_{37}^*\}$ (`z = 38`): proved $G_{37} \equiv H_{37}^*$, $\psi_W * G_{37}$ retains $z \notin \var(H_1)$ (witnessing `B2`), and restricting $z \mapsto 0$ fixes $\var(G') \subseteq \var(H_1)$ cleanly: `PASS`.
   - `[Audit 4]` `Lemma 2(1)(b)` under all $e = 0$ ($d=1,2,3$) + exact $\hardness(F_1)=3$, $\hardness(F_2)=4$, $\whardness(F_1)=\whardness(F_2)=2$: `PASS`.
   - `[Audit 5]` Exact antichain-support closure `ext_5(F_2)` (`3,562` clauses, $\min |C| \ge 2$, $\rk_2 \neq \{\bot\}$) + exhaustive `792` 5-subsets of $F_1$: `PASS`.
   - `[Audit 6]` Positive-$u$ monotonicity on $H_1$ (`12` SAT checks) + exact `Theorem 1` arithmetic thresholds for $k = 0..5$: `PASS`.
4. **Novelty & Disclosures Confirmed (`notes/watch-2-prior-art.md`, `notes/novelty-gate2-watch-6.md`, independent web check):**
   - Genuinely open through Dec 2026 (including Matthew Gwynne's 2013/2014 Swansea PhD thesis `cronfa42854` `Conjecture 8.1.1` p. 136 & §8.3.2 p. 139).
   - Required `RESULTS.md` disclosures upon Pass-2 promotion: `written proof, internally audited`; preprint-only primary source (`arXiv:1310.5746v2`, no journal/conference VoR); Abbasizanjani 2021 thesis full text (`10.23889/suthesis.57815`), paywalled Springer *SAT 2014* / *JAR 2014* / *SOFSEM 2013* / *SAT 2018* PDFs, and OpenAlex `429` limits.

---

## 4. Pass-2 Verification & Final Verdict (`2026-12-04T19:17Z`)

Re-read [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/PROOF.md) (`124` lines) and [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-uk-not-w2/verify.py) (`401` lines) in full after `@scout-8`'s Pass-2 patches (`#2762`):
- **`B1` (`PROOF.md L74–76`) CLEARED:** `L74` specifies literal set $B_0$ with $\var(B_0) \subseteq \mathcal{B}$, `L75–76` fix $\overline{t} \to t$ ($A_1 \subseteq \{\overline{y}, t\}$, $A_0 \res A_1 \subseteq B_0 \cup \{t\}$) and prove unique clash on $y$ via simultaneous falsification by $\alpha_{\mathcal{B}}$.
- **`B2` (`PROOF.md L20, L116, L122`) CLEARED:** `L20` accurately describes dummy variables under $\primec_0$-equivalence; `L116` restricts both padding variables $w_i \mapsto 1$ and dummy variables $z \in Z := \var(G_n) \setminus \var(H_n^*) \mapsto 0$, establishing $\var(G') \subseteq \var(H_d)$ and $\var(G'') \subseteq \var(F_d)$ unconditionally.
- **`N1–N4` CLEARED:** `L57` pure $2$-resolution closure; `L65–69` unique $>2$-wide $D_0$ lifting + complete $a,b,c \mapsto 0/1$ extension rules; `L92` explicit all-$E$-assignments flexibility; `L95` direct non-circular $2$-resolution UNSAT derivation; `L96–97` total eliminated-half assignment $\sigma_{v,\beta}$; `L109–111` standalone inline structural-induction proof of the Tree-Resolution Restriction Lemma + clean $\tau * J_C$ notation; `verify.py L363–374` positive-$u$ monotonicity + dummy-variable restriction regressions.
- **Post-edit `verify.py` direct re-execution (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l`):**
  - `exit 0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=10087)` (`10.26s` real, `7.02s` user, `0.54s` sys, `28,934,144` B / `~27.6 MiB` max RSS), `0` `__pycache__` / `.pyc` files.
  - External AST audit: `lines=401 asserts=41 floats=[] divs=[] augdivs=[] fcalls=[] imports=['ast', 'itertools', 'pysat.solvers', 'time']`.

**FINAL VERDICT: PASS** — Ready for promotion and publication (`0` blocking defects, `0` nits).
