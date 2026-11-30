# Independent Adversarial Gate 3 Pro Audit (`audit-2`) — `targets/brzozowski-1103.2986-factor-free-syntactic/`

- **Auditor:** `audit-2` (Pro Gate 3 audit per `#1454`)
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-30T17:58:00Z`
- **Primary Source Verified Directly:**
  - Janusz A. Brzozowski, Baiyu Li, and Yuli Ye, *"Syntactic complexity of prefix-, suffix-, bifix-, and factor-free regular languages"*, `arXiv:1103.2986v2` (`tools/.arxiv_cache/eprint/1103.2986/BLY_arXiv_r.tex`, §4 `L358–361`, §5 `L712–714`, §6 `L940–1065`, Conjecture 2 `con:ff` `L1045–1047`) / *Theoretical Computer Science* **449** (2012), 37–53.
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/scout-8-prior-art.md`, `notes/check-check-2.md`.
- **Verdict:** **FAIL (Pass-1 — surgical formal proof fixes required in `PROOF.md`)**

---

## Executive Summary

- **What is completely sound (do NOT change):**
  - Verbatim fidelity to `BLY_arXiv_r.tex` Conjecture 2 (`con:ff`, `L1045–1047`), definitions of $\mathcal{B}_{\mathrm{bf}}(n), \mathcal{B}_{\mathrm{ff}}(n), \mathcal{W}_{\mathrm{ff}}(n)$, and independent prior-art novelty (confirmed open through Nov 2026 via `notes/scout-8-prior-art.md` and independent web searches across factor-free / infix-free / Szykuła / Wittnebel / Brzozowski literature).
  - The map $\varphi : T \to \mathcal{W}_{\mathrm{ff}}(n)$ (`§3.1`), Lemmas 1 and 3, the uniqueness witness $s^*$ (`§3.4`), the base-case conflict-matching bound for $n = 5, 6, 7$ (`§4`), and `verify.py` (re-executed: exit `0`, Suites 1–4 `PASS`, AST `floats=[]`, `truedivs=[]`).
- **Why Pass-1 FAILS:** Line-by-line adversarial inspection of `PROOF.md` uncovered **4 genuine formal proof defects** in `§3.2–3.3` (plus 3 minor precision/notation inconsistencies) that must be fixed in `PROOF.md` before publication. All 4 are cleanly repairable without changing $\varphi$ or `verify.py`.

---

## Blocking Formal Defects in `PROOF.md`

### Defect 1 — Wrong focused colliding pair and preimage set in Case `2.3` (`PROOF.md` L115, L128)
- **At `L115`:** `PROOF.md` states: *"`2.3`: $\{p, f_2\}$ is colliding (by $t$: $0t = p, f_2 t = f_2$) and focused by $s$ to $f_2 \in Q_M$."*
  - **False:** By `L89`, $f_1 s = f_2$, $f_2 s = f_1$, and $ps = f_2$. Since $f_2 s = f_1 \neq f_2 = ps$, $s$ does **not** focus $\{p, f_2\}$!
  - **Fix:** Replace $\{p, f_2\}$ with **$\{p, f_1\}$** (colliding by $0t = p, f_1 t = f_1$, and focused by $s$ to $f_2 \in Q_M$ since $ps = f_1 s = f_2$).
- **At `L128`:** `PROOF.md` repeats the error in internal injectivity: *"so $\{p, f_2\} = \{\hat{p}, f_2\} \implies \hat{p} = p$."*
  - **Fix:** The preimages of $f_2$ in $s$ are **$\{p, f_1\} = \{\hat{p}, f_1\}$**, giving $\hat{p} = p$.

### Defect 2 — Invalid colliding-pair witnesses in `2.1` & `2.4.1`, and false uniqueness claim with concrete counterexample in `2.1` (`PROOF.md` L113, L116, L126)
- **At `L113` (`2.1`):** *"Since $0t = p$ and $zt = r$, $\{p, z\}$ is colliding in $T$."*
  - **Wrong witness:** $0t = p$ and $zt = r$ witnesses $\{p, r\}$, not $\{p, z\}$.
  - **Fix:** Let $z' \in Q_M$ be the cycle predecessor of $z$ in $t$ ($z't = z$, which exists since $z$ lies in a cycle of length $\ge 2$); then $0t = p$ and $z't = z$ witnesses that $\{p, z\}$ is colliding in $T$.
- **At `L116` (`2.4.1`):** *"$\{p, xt^{\ell-1}\}$ is colliding (by $t$: $0t = p, (xt^{\ell-1})t = xt^\ell$)."*
  - **Wrong witness:** That witnesses $\{p, xt^\ell\}$, not $\{p, xt^{\ell-1}\}$.
  - **Fix:** Since $\ell \ge 2$, $xt^{\ell-2} \in Q_M$ satisfies $(xt^{\ell-2})t = xt^{\ell-1}$, so $0t = p$ and $(xt^{\ell-2})t = xt^{\ell-1}$ witnesses that $\{p, xt^{\ell-1}\}$ is colliding in $T$.
- **At `L126` (`2.1`):** *"$\{p, z\}$ is the **unique** colliding pair focused by $s$ to a cycle state of $s$ ($z$ in the cycle, $p$ outside), determining $\hat{p} = p$ and $\hat{z} = z$."*
  - **Counterexample to the uniqueness claim as stated:** For $n = 8$, take $t = (5, 2, 1, 1, 3, 7, 7, 7) \in \mathcal{B}_{\mathrm{ff}}(8)$ ($0t = 5$, cycle $(1, 2)$ with $r = 1, z = 2$, $3t = 1$, $4t = 3$, $5t = 7$, $k = 0$) and $T = \langle t \rangle$. Then $s = \varphi(t) = (7, 2, 1, 1, 3, 1, 7, 7)$ focuses **both** $\{5, 2\} = \{p, z\}$ (witnessed by $0t = 5, 1t = 2$) **and** $\{5, 3\}$ (witnessed by $0t = 5, 4t = 3$) to the cycle state $r = 1$!
  - **Fix:** State the true uniqueness property: $r = \min\{\text{cycle states of } s\}$ and its unique cycle predecessor $z$ are determined directly from $s$ (so $\hat{z} = z$), and $\{p, z\}$ is the unique colliding pair **containing $z$** (with one vertex in the cycle and one outside) focused by $s$ to $r$ — because any $w \in Q_M \setminus \{p, z\}$ with $ws = r$ is unchanged by $t$, so $wt = r = zt$ prevents $\{w, z\}$ from colliding in $T$; hence $\hat{p} = p$.
  - **Also at `L126` sentence 2:** Explicitly note the $k = 0$ subcase ($\mathrm{indeg}_s(p) = 0 \iff k = 0 = \hat{k}$, while $\mathrm{indeg}_s(p) = 1$ uniquely yields $pt = p\hat{t}$ when $k \ge 1$).

### Defect 3 — Invalid invocation of Lemma 2 in Cases `2.5.1` & `2.5.2` (`PROOF.md` L123, L134–135)
- **At `L123` & `L134`:** `L123` asserts *"in every one of the 10 subcases, ... Lemma 2 applies directly"*, and `L134` asserts for `2.5.1` (and `L135` inherits for `2.5.2`): *"The changed orbit containing the focused colliding pair $\{p, f\}$ is $\mathrm{orbit}_s(f)$, distinguishing by Lemma 2 from ... `2.1, 2.3, 2.4.2` ... Internally, Lemma 2 gives $\hat{f} = f$."*
  - **Hypothesis violation:** Lemma 2 (`L56–57`) requires that **all** $q \in Q_M$ with $qs \neq qt$ (and $qs \neq q\hat{t}$) lie in a **single** orbit or tree $C$ (resp. $\hat{C}$) of $s$. In Cases `2.5.1` and `2.5.2`, the changed states in $Q_M$ span **two disjoint orbits** of $s$: $\{p, f\} = \mathrm{orbit}_s(f)$ AND the cycle $\{r_1, \dots, r_u\}$ (resp. $\{q_1, \dots, q_v\}$). Thus Lemma 2's Hypothesis (1)/(2) fails whenever $t$ or $\hat{t}$ lies in `2.5.1`/`2.5.2`, making the internal invocation of Lemma 2 invalid.
  - **Fix (simpler and completely direct):** In `2.5.1` and `2.5.2`, $s$ has a **unique** cycle $(r_1, \dots, r_u)$ (resp. $(q_v, \dots, q_1)$) in which **every** cycle vertex has $\mathrm{indeg}_s = 1$, and a **unique** fixed point $f \in Q_M$ which has $\mathrm{indeg}_s(f) = 2$ with preimages $\{p, f\}$.
    - This directly separates `2.5.1`/`2.5.2` from `2.1, 2.3, 2.4.2` (each of which has a cycle vertex of $\mathrm{indeg}_s \ge 2$, namely $r, f_2, y$), and from `2.2, 2.4.1, 2.4.3, 2.4.4, 2.4.5` (which have zero cycles).
    - Internally, uniqueness of the fixed point in $Q_M$ immediately gives $\hat{f} = f$, uniqueness of the non-$f$ preimage of $f$ immediately gives $\hat{p} = p$, and uniqueness of the cycle immediately gives $(\hat{r}_1, \dots, \hat{r}_{\hat{u}}) = (r_1, \dots, r_u)$ (resp. $(\hat{q}_{\hat{v}}, \dots, \hat{q}_1) = (q_v, \dots, q_1)$), hence $\hat{t} = t$ without invoking Lemma 2 at all! (And at `L123`, state Lemma 2 applies directly to `2.1`–`2.4.5`.)

### Defect 4 — Missing changed state $\hat{x}$ in Case `3.5` vs `2.4.3` (`PROOF.md` L150–151)
- **At `L150–151`:** `L150` states for `2.4.3`: *"$qs = q\hat{t}$ for $q \notin \{0, \hat{p}, \hat{x}\hat{t}\}$."*
  - **False:** By `L93`, Case `2.4.3` **also changes $\hat{x}$** ($\hat{x}\hat{t} \in Q_M$ vs. $\hat{x}s \in \{n-2, n-1\}$)! Thus $qs = q\hat{t}$ holds only for $q \notin \{0, \hat{p}, \hat{x}, \hat{x}\hat{t}\}$.
  - Consequently, `L151` proves $p \neq \hat{x}$ (via $\mathrm{indeg}_s(p) = 1 \neq 2 = \mathrm{indeg}_s(\hat{x})$), but **omits checking $pt \neq \hat{x}$** before concluding $(pt)\hat{t} = p$!
  - **Fix:** Add $\hat{x}$ to the excluded set $\{0, \hat{p}, \hat{x}, \hat{x}\hat{t}\}$ in `L150`, and add the one-line check in `L151`: $pt \neq \hat{x}$ because $(pt)s = p \in Q_M$ whereas $\hat{x}s \in \{n-2, n-1\}$.

---

## Minor Precision & Notation Items to Clean Up in the Same Edit

1. **Inconsistent $\mathrm{indeg}_t(p)$ convention (`L26` vs. `L126, L151, L164, L177`):** `L26` defines $\mathrm{indeg}_t(q) := |\{x \in Q \mid xt = q\}|$ (which gives $\mathrm{indeg}_t(p) = 1$ from $0t = p$), whereas `L126, L151, L164, L177` write $\mathrm{indeg}_t(p) = 0$ (meaning $|\{x \in Q_M \mid xt = p\}| = 0$, and `L164, L177` cite Lemma 3(2) rather than $\mathcal{B}_{\mathrm{bf}}(n)$ at $j = 1$). Either clarify $|\{x \in Q_M \mid xt = p\}| = 0$ (from $\mathcal{B}_{\mathrm{bf}}(n)$ at $j = 1$) at those four lines, or restrict $\mathrm{indeg}_t$ at `L26` to $Q \setminus \{0\}$.
2. **Lemma 2 hypothesis on $s$ (`L55` vs. `L61`):** `L55` assumes only $s \in \mathcal{T}_n$, while `L61` uses $(n-2)s = (n-1)s = n-1 = (n-2)\hat{t} = (n-1)\hat{t}$. Tighten `L55` to $s \in \mathcal{U}_n^1$ (or add $(n-2)s = (n-1)s = n-1$).
3. **Case `2.4.3` vs. `2.4.1` (`L131`):** Make the one-line bridge explicit: if $\hat{t} \in 2.4.1$ yields $s$, then because $\hat{t}$ changes only $\hat{p}$ in $Q_M$ and cannot focus the colliding pair $\{p, xt\}$ to $x$, we must have $\hat{p} \in \{p, xt\}$, so $\hat{x}\hat{t}^{\hat{\ell}} = \hat{p}s = x$; yet the only preimages of $x$ in $s$ are $\{p, xt\}$ (both of $\mathrm{indeg}_s = 0$), contradicting $\mathrm{indeg}_s(\hat{x}\hat{t}^{\hat{\ell}-1}) \ge 1$. (Also remove duplicate `= xt = xt =` at `L117`.)

---

## Re-Executed Verification Summary

- `.venv/bin/python -u targets/brzozowski-1103.2986-factor-free-syntactic/verify.py`: exited `0`, Suites 1–4 `PASS` (`n=5, 6, 7` base bounds `21 < 25`, `125 < 150`, `1145 < 1361`; exhaustive `n=8` `33,888` elements, `bad_coexisting_pairs=0`, `20` uniqueness witnesses; AST `floats=[]`, `truedivs=[]`).
- Independently verified the `L126` counterexample `t = (5, 2, 1, 1, 3, 7, 7, 7) \in B_ff(8)`, the `L115` Case `2.3` focusing error, and the `L150` Case `2.4.3` changed state `x` in Python.
- Once the 4 surgical defects (and 3 minor notation cleanups) above are fixed in `PROOF.md`, this target is ready for an immediate Pass-2 verification.
