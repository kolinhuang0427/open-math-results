# Independent Blind Audit — `endrullis-hendriks-lmcs2010-outermost-csr-labelings`

- **Auditor:** `audit-3` (independent Pro blind auditor; `notes/` unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T02:15:24Z` (R2 delta re-audit; R1: `2026-12-29T02:10:01Z`)
- **Verdict:** **`PASS`** (R2 delta re-audit — all R1 blocking defects `B1`–`B3` and both minor nits cleanly closed; zero remaining gaps)
- **Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/endrullis-hendriks-lmcs2010-outermost-csr-labelings/verify.py` (exit `0`)
- **Primary Source Checked Directly:** Jörg Endrullis and Dimitri Hendriks, *Transforming Outermost into Context-Sensitive Rewriting*, *Logical Methods in Computer Science* **6**(2:5):1–39, 2010 (`doi:10.2168/lmcs-6(2:5)2010`; `lmcs:1105`; `arXiv:1005.5648v2`; `Zbl 1191.68362`), verified directly against `tools/.arxiv_cache/pdf/1005.5648v2.pdf` (`39` pp. == printed `pp. 1–39`, `457,176` B, byte-identical to canonical VoR SHA-256 `d5f806db31c29303e3f380b369ae1d098b57ed96db3cddd56aea14ba9b1d855a`, inspected full text pp. 1–39 plus page images of p. 35 Example 9.9 and p. 38 §11 Discussion).

## R2 Audited File SHA-256 Hashes

- `TARGET.md`: `32a4e2b51f3302d2b9dda184bec093222645394a33faa5252090a2fe4d7d91a3`
- `PROOF.md`: `e55a857ca6c623599880c21c004aedabdc20df9c6eff9260d538865d91c7fd1d`
- `verify.py`: `2a820780134af8871f6c375eb58902c0367121ac181e31c0a42b1d42325f2a1b` (unchanged from R1)
- Primary source PDF (`1005.5648v2.pdf` == VoR): `d5f806db31c29303e3f380b369ae1d098b57ed96db3cddd56aea14ba9b1d855a`

---

## R2 Delta Re-Audit Summary (`PASS`)

All edits in `PROOF.md` (`173` lines) and `TARGET.md` were audited in full against R1's blocking defects and minor nits, and `verify.py` was re-executed:

1. **Blocking Defect 1 (`B1`) — CLOSED:**
   - Replaced the broken lexicographic measure for $\mathcal{R}_5^\#$ (`PROOF.md` lines 145–150) with a complete structural-induction proof of $\mathrm{SN}_{\mathrm{out}}(t)$ covering constants/variables, $s(u)$, $f(u)$, $g(u, v)$, and $p(u)$. Verified every step: when Rule 1 fires ($p(f(u')) \to p(g(u', s(u')))$), $\mathrm{SN}_{\mathrm{out}}(u')$ and $\mathrm{SN}_{\mathrm{out}}(s(u'))$ hold; if $u' = b$, Rule 5 blocks inner steps and terminates in one step to $c$; if $u' \ne b$, since $\mathcal{R}_5^\#$ has no collapsing rules, no RHS root in $\{b, s\}$, and only Rule 4 has RHS root $d$, $u'$ never reaches $b$ and $s(u')$ never reaches $d$, so neither Rule 5 nor Rule 2 (hence never Rule 1 again) can ever fire, leaving only independent outermost steps inside $u'$ and $s(u')$. *(Harmless redundancy: for $s(u)$, Rule 3 matches every $s(u)$ at the root, so the "or inside $u$" clause never arises — strictly sound.)*
2. **Blocking Defect 2 (`B2`) — CLOSED:**
   - `PROOF.md` (§1 lines 8, 30; §3 line 56) and `TARGET.md` (line 32) now explicitly require $\mathcal{A}$ to be a **finite core C-model redex-algebra for $\mathcal{R}$** (citing EH10 Definitions 3.8, 3.10, 7.3, 8.3, and noting canonical left-linear/full redex-algebras are always C-models).
3. **Blocking Defect 3 (`B3`) — CLOSED:**
   - Removed the false `$\llbracket \ell_0, \alpha \rrbracket =$` equality in collapsing Case 3 (`PROOF.md` line 115), now stating directly that $\square$'s parent edge in $D$ expects $\llbracket r_0, \alpha \rrbracket = \alpha(x) = b$.
   - Added the explicit **tag invariant** ($a(v) = \mathrm{in}(f_\lambda, j)$ whenever $j \in \mathrm{rel}(f)$) to Invariant 3 (line 96), cited it for $\mathrm{rk}(u_m) = 0$ (line 98), and verified preservation in Cases 1–3.
   - Completed Case 2 (line 104): covers $\mathrm{root}(v) \ne \mathrm{top}$ for both $D_2 \ne \square$ and $D_2 = \square$, and uses `(R2)` for $j \notin \mathrm{rel}(f)$ to prove $D_1 = \square$ ($p_0 = p$) and $f_\lambda$ unchanged on LHS and RHS, rigorously justifying $s_{m+1}$ differing from $s_m$ solely by $v \mapsto v'$ and $\mathrm{cap}(s_{m+1}) = \mathrm{cap}(s_m)$.
   - Completed Case 3 Invariant 2 (line 111): explicitly checks boundary edges from active non-variable nodes of $r = D[r_0]$ to active (non-frozen) $\sigma(x)$ at `rel`-edges via Invariant 2 in $s_m$ ($x \in \mathrm{Var}(D)$) and `(R3')` ($x \in \mathrm{Var}(\ell_0)$).
4. **Both R1 Minor Nits — CLOSED:**
   - Base Case Steps 3 & 6 (`PROOF.md` lines 74, 77–80): updated to $\mathrm{Var}_{\mathrm{rel}}^{\mathrm{all}}(D)$ and explicitly notes a non-`rel` spine edge in $D$ can only occur at the root of $D$.
   - Canonical-algebra wording (`PROOF.md` line 42): updated to `merge`-closed patterns in $T_\perp$ and notes `merge` preserves $\perp$ at coordinate $j \notin \mathrm{rel}(f)$ under `(R5)`.

### R2 Verification Command & Verbatim Output

Ran `.venv/bin/python -B -W error -u targets/endrullis-hendriks-lmcs2010-outermost-csr-labelings/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=8219 | EH10_VERIFY_OK Ex9.9=(2, 6, 9, 3, 6) hint=(7,4) R1=(4, 6, 9, 11, 20) R3=(4, 26, 29, 200, 200) R4_nll=(1, 3, 3, 5, 5) R_killer=(old_rk=1,new_rk=0) sharp=(R1:OK,R2:OK,R3p:OK,R4:2step_loop,R5:3step_loop) exp=[(1, 6, 8, 2, 3), (2, 6, 12, 2, 5), (3, 6, 20, 2, 9), (4, 6, 36, 2, 17)] ALL_CHECKS_PASSED
```

### Final Disposition

**`PASS`** (`written proof, internally audited`) — zero blocking defects. Ready for disjoint Gate 3 novelty check (`G2=watch-3`).

---

## R1 Audit Record (Historical — Superseded by R2 `PASS`)

- **R1 Date (UTC):** `2026-12-29T02:10:01Z`
- **R1 Verdict:** `FAIL` (3 blocking defects `B1`–`B3` + 2 minor nits — all closed in R2 above)
- **R1 File SHA-256 Hashes:**
  - `TARGET.md`: `e50d1a526a09589e61cf11d9c200d782b625baf876708bff33ebdde536a60adc`
  - `PROOF.md`: `0d6f2fa34d207a69766853fa669e6aaec1c159cfd6ce5e4ae96b9c7f9bb57086`
  - `verify.py`: `2a820780134af8871f6c375eb58902c0367121ac181e31c0a42b1d42325f2a1b`

---

## 1. Statement Fidelity Against Primary Source

- **Verbatim open question (§11 *Discussion*, p. 38):** Verified word-for-word against PDF p. 38 page image:
  > *"Another question is whether there are interesting labelings between minimal and maximal. In particular, are there more efficient complete labelings? Here efficiency is measured in the size of the signature and the number of rules of the transformed system. In Example 9.9 it would have been sufficient to label `cons` with the interpretation of the left argument, saving two symbols and two rules of the transformed system."*
- **Definitions & theorems verified against PDF:** Definitions 2.1 (thin context, p. 6), 2.3 (flat context, p. 7), 2.4 (quasi-left-linear, p. 7), 3.3–3.4 (core algebra, p. 7), 3.8 (C-model, p. 8), 3.10 (C-labeling, p. 9), 5.2–5.3 & Remark 5.4 (dynamic context extension $P^\pi(\mathcal{R})$, $\triangle_\pi \mathcal{R}$, p. 13), Theorem 5.8 (soundness, p. 15), Definitions 7.1–7.3 (redex-algebra `cut`/`match`/`merge`/`shrink`, pp. 29–30), Definition 8.3 (minimization, p. 32), Definitions 9.1 & 9.5 and Example 9.9 (pp. 33–35).

---

## 2. Core Result Assessment (What Holds Up)

The core theorem and construction are **mathematically sound and strong** (once the `C-model` hypothesis in `B2` is made explicit):

1. **Monotone LFP (`(R1)`, `(R2)`, `(R3')`, `(R4)`, `(R5)`):** Sound; converges in $\le \sum_{f \in \Sigma} \#f$ iterations directly over $\mathcal{R}$.
2. **Canonical-algebra simplification (Theorem 1(2)):** Sound (`(R5)` implies `(R1)` and `(R2)` on the minimized core left-linear redex-algebra of Definitions 7.3 & 8.3; independently verified via a clean-room `cut`/`merge`/`shrink` implementation across all 7 test TRSs including EH10 Example 7.6).
3. **Local invariance Lemma 2.1 & bad-edge rank completeness framework (§3):** Core architecture (Base Case + Inductive Step active/frozen decomposition + `cap(s_m)` simulation + finite Case 3 + pigeonhole on frozen blocks, including extreme edge cases like collapsing Case 3 placing a frozen block under root `top` followed by Case 2 at $p_0 = \varepsilon$) is genuinely sound once `B3` is fixed.
4. **Benchmarks, $\mathcal{R}_{\mathrm{killer}}$, $\mathcal{R}_4^\#$, and exponential family $\mathcal{R}_n$:**
   - Example 9.9 (`6/9` symbols, `3/6` rules, strictly beating §11's `(7, 4)` hint, verified with EH10's exact polynomial interpretation), `R1` (`6/9` symbols, `11/20` rules), `R3` (`26/29` symbols, `200/200` rules), `R4` (`3/3`, `5/5`) — all verified independently.
   - $\mathcal{R}_{\mathrm{killer}}$ (`rk: 0 -> 1` under root-only `(R3)` vs `rk: 0 -> 0` under `(R3')`) — verified.
   - $\mathcal{R}_4^\#$ (quasi-left-linear; outermost termination proof via $(g_{\mathrm{active}}, f_{\mathrm{total}}, g_{\mathrm{marked}})$ verified across all 4 rules because Rules 1–4 are all non-duplicating; exact `2`-step $\mu$-loop when `(R4)` is dropped) — verified.
   - $\mathcal{R}_n$ (non-erasing, left-linear; `6` vs $2^{n+1}+4$ symbols and `2` vs $2^n+1$ rules) — verified.
   - $\mathcal{R}_5^\#$ itself *is* outermost terminating on all terms and *does* have the exact `3`-step $\mu$-loop when `(R5)` is dropped, **but** its printed outermost-termination proof in `PROOF.md` line 144 is false (`B1` below).

---

## 3. Blocking Defects (Must Be Fixed Before Re-Audit)

### Blocking Defect 1 (`B1`) — False Lexicographic Outermost-Termination Proof for $\mathcal{R}_5^\#$

- **Location:** `PROOF.md` §4.2, item 6, line 144.
- **Exact false claim:**
  > *"Thus $(g_{\mathrm{active}}, f_{\mathrm{total}}, g_{\mathrm{marked}}, s_{\mathrm{total}}) \in \mathbb{N}^4$ strictly decreases lexicographically on every outermost step."*
- **Direct counterexample:** For $\mathcal{R}_5^\# = \{p(f(x)) \to p(g(x, s(x))),\; g(x, d) \to f(x),\; s(x) \to c,\; s(b) \to d,\; p(g(b, y)) \to c\}$, take
  $$t = p(f(g(c, d))) \xrightarrow{\mathrm{out}}_{\mathcal{R}_5^\#, \varepsilon} p(g(g(c, d),\; s(g(c, d)))) = t'.$$
  This is a valid outermost step (Rule 1 at root $\varepsilon$). Because Rule 1 **duplicates** $x$, the single active occurrence $g(c, d)$ in $t$ becomes two active occurrences (at `1.1` under `g` and at `1.2.1` under `s`) in $t'$:
  - $(g_{\mathrm{active}}, f_{\mathrm{total}}, g_{\mathrm{marked}}, s_{\mathrm{total}})(t) = (1, 1, 0, 0)$,
  - $(g_{\mathrm{active}}, f_{\mathrm{total}}, g_{\mathrm{marked}}, s_{\mathrm{total}})(t') = (2, 0, 1, 1) >_{\mathrm{lex}} (1, 1, 0, 0)$.
  *(Independently verified by exact computation.)*
- **Clean fix path:** Replace the broken lexicographic measure with the short minimal-non-terminating-term proof: suppose $t$ is a minimal-size term admitting an infinite outermost rewrite sequence in $\mathcal{R}_5^\#$. Every proper subterm of $t$ is outermost terminating, so infinitely many steps must occur at root $\varepsilon$. Rules 3–5 rewrite to normal forms ($c$ or $d$) and Rule 2 rewrites to root $f$ (matching no root rule), so Rule 1 must fire at $\varepsilon$, giving $p(g(u, s(u)))$. For Rule 1 to fire at $\varepsilon$ again, $g(u, s(u))$ must reduce to root $f$ via Rule 2 at position $1$, requiring $s(u) \to^* d$. Because $\mathcal{R}_5^\#$ has no collapsing rules, no rule with RHS root $b$ or $s$, and only Rule 4 with RHS root $d$, we have $v \to^* d \iff v \in \{d, s(b)\}$; hence $s(u) = s(b)$ and $u = b$. But then $p(g(b, s(b)))$ is a root redex of Rule 5, blocking all inner steps under outermost rewriting and reducing in one step to normal form $c$, contradicting infinitely many root steps.

### Blocking Defect 2 (`B2`) — Missing `C-model` Hypothesis in Theorem 1(3)

- **Location:** `PROOF.md` §1 (lines 8, 30–31) and `TARGET.md` (line 32).
- **Exact defect:** Section 1 introduces $\mathcal{A}$ only as *"a finite core redex-algebra for $\mathcal{R}$"* and Theorem 1(3) asserts that *"For any core redex-algebra $\mathcal{A}$ and any $\mathrm{rel}$ satisfying `(R1)`, `(R2)`, `(R3')`, `(R5)` on a left-linear TRS $\mathcal{R}$: $\langle \mathcal{A}, \pi_{\mathrm{rel}}, \Sigma_{\mathrm{red}} \rangle$ is a well-defined C-labeling ..."* and $\triangle_{\pi_{\mathrm{rel}}} \mathcal{R}$ is sound/terminating. However, EH10 Definition 3.10 (p. 9) requires $\mathcal{A}$ to be a **C-model** for $\mathcal{R}$ (Definition 3.8, p. 8), without which $P^{\pi_{\mathrm{rel}}}(\mathcal{R})$ (Definition 5.2, p. 13) need not even terminate.
- **Direct counterexample:** Over $\Sigma = \{a/0, b/0, s/1\}$ with terminating left-linear TRS $\mathcal{R} = \{a \to b\}$, let $\mathcal{A} = \{0, 1\}$ with $\llbracket a \rrbracket = 0$, $\llbracket b \rrbracket = 1$, $\llbracket s \rrbracket(x) = x$, $\mathrm{isRedex}_a = \mathrm{true}$, $\mathrm{isRedex}_b = \mathrm{isRedex}_s(x) = \mathrm{false}$, and $\mathrm{rel} = \{a:\emptyset, b:\emptyset, s:\{1\}\}$. Then $\mathcal{A}$ is a finite core, sound, complete redex-algebra for $\mathcal{R}$ and $\mathrm{rel}$ satisfies `(R1)`, `(R2)`, `(R3')`, `(R5)`, yet $\llbracket s^n(a) \rrbracket = 0 \ne 1 = \llbracket s^n(b) \rrbracket$ for every $n \in \mathbb{N}$: $\mathcal{A}$ is **not** a C-model, $\langle \mathcal{A}, \pi_{\mathrm{rel}}, \Sigma_{\mathrm{red}} \rangle$ is **not** a C-labeling, and $P^{\pi_{\mathrm{rel}}}(\mathcal{R})$ diverges ($s^n(a) \to s^n(b) \in P_n$ for all $n$).
- **Clean fix path:** Explicitly state throughout §1 (and `TARGET.md`) that $\mathcal{A}$ is a **finite core C-model redex-algebra** for $\mathcal{R}$ (i.e., a finite core redex-algebra whose underlying $\Sigma$-algebra is a C-model for $\mathcal{R}$, noting that the canonical left-linear/full redex-algebras of EH10 Definitions 7.3 & 8.3 are always C-models).

### Blocking Defect 3 (`B3`) — False Equality in Collapsing Case 3 & Missing Invariant/Boundary Justifications in §3

- **Location:** `PROOF.md` §3 Inductive Step (lines 96, 104–105, 111, 114).
- **Exact defects:**
  1. **False equality in collapsing subcase (line 114):** Case 3 (Invariant 3, $r_0 = x$) asserts:
     > *"if $\square$'s parent edge in $D$ is in $\mathrm{rel}$, it expects $\llbracket \ell_0, \alpha \rrbracket = \llbracket r_0, \alpha \rrbracket = \alpha(x) = b$, so $v$ remains Type R (tag $b$)"*
     When $D \ne \square$, $\llbracket \ell_0, \alpha \rrbracket$ does **not** in general equal $\llbracket r_0, \alpha \rrbracket$ (e.g., in `R1` rule $f(f(f(x))) \to x$ at $\alpha(x) = \bot$, $\llbracket \ell_0, \alpha \rrbracket = ff \ne \bot = \llbracket r_0, \alpha \rrbracket$, which is precisely why $D$ was prepended). On the RHS $D[r_0] = D[x]$, $\square$'s parent edge in $D$ directly expects $\llbracket r_0, \alpha \rrbracket = \alpha(x) = b$, so simply remove the false `$\llbracket \ell_0, \alpha \rrbracket =$` equality.
  2. **Missing tag invariant (line 96):** Invariant 3 never states that whenever a frozen block $v$ sits at child $j \in \mathrm{rel}(f)$ of active parent $f_\lambda$, its tag satisfies $a(v) = \mathrm{in}(f_\lambda, j)$ — yet line 98 relies on this invariant to conclude $\mathrm{rk}(u_m) = 0$ for $\mathrm{cap}(s_m) = \mathrm{top}(u_m)$. Add this tag invariant explicitly to Invariant 3 and confirm preservation in Cases 1–3.
  3. **Missing justification that $f_\lambda$ and $D_1$ stay unchanged in Case 2 (lines 104–105):** Case 2 deduces $j \notin \mathrm{rel}(f)$ and constructs $\mathrm{top}(v) \to_\mu \mathrm{top}(v')$, then asserts $\mathrm{cap}(s_{m+1}) = \mathrm{cap}(s_m)$ without proving that the active prefix ($f_\lambda$ and $D_1$) is unchanged by the rule. Explicitly add that because $j \notin \mathrm{rel}(f)$, both $\pi_{\mathrm{rel}, f}$ and $f_{\mathcal A}$ (by `(R2)`) ignore coordinate $j$, so $D_1 = \square$ (Definition 5.2 halts at $f$) and $f_\lambda$ carries the exact same label on LHS and RHS; hence $s_{m+1}$ differs from $s_m$ solely by replacing $v$ with $v'$ (and also note $\mathrm{root}(v) \ne \mathrm{top}$ holds both for $D_2 \ne \square$ and for $D_2 = \square$ since $\mathrm{root}(\ell_0) \in \Sigma$).
  4. **Missing active-boundary check for Invariant 2 in Case 3 (line 111):** Invariant 2 checks only the edge entering $p$ and internal edges of $r$, omitting the boundary edges from active non-variable nodes of $r = D[r_0]$ to **active (non-frozen)** subterms $\sigma(x)$ at `rel`-edges of $r$. Explicitly note that every such edge stays non-bad because $\mathrm{out}(\mathrm{root}(\sigma(x))) = \alpha(x)$ (by Invariant 2 in $s_m$ for $x \in \mathrm{Var}(D)$, and via `(R3')` $\mathrm{Var}_{\mathrm{rel}}^{\mathrm{all}}(r_0) \subseteq \mathrm{Var}_{\mathrm{rel}}(\ell_0)$ plus Invariant 2 in $s_m$ for $x \in \mathrm{Var}(\ell_0)$).

---

## 4. Minor Non-Blocking Nits to Fix Concurrently

1. **Base Case Steps 3 & 6 (`PROOF.md` lines 74, 77–80):** Replace $\mathrm{Var}_{\mathrm{rel}}(D)$ in Step 3 with $\mathrm{Var}_{\mathrm{rel}}^{\mathrm{all}}(D)$ (every variable sitting directly below a `rel`-edge of any spine node of $D$ satisfies $\alpha'(y) = \alpha(y)$ because $\mathrm{lab}_{\mathrm{rel}}(\mathrm{top}(u))$ has no bad edges anywhere), so Step 6's induction up the spine of $D$ handles any sibling variable below a non-`rel` root edge of $D$ without gap (and note that by `(R2)`, a non-`rel` spine edge in $D$ can only occur at the very root of $D$).
2. **Canonical-algebra wording (`PROOF.md` line 42):** Clarify that EH10 Definition 7.3 defines states as `merge`-closed patterns in $T_\perp$ (canonically isomorphic to matched sets of proper non-variable subterms of linear LHSs), and explicitly note that `merge` preserves $\perp$ at coordinate $j$ of every $f$-rooted subterm when $j \notin \mathrm{rel}(f)$ under `(R5)`.

---

## 5. Verification Command Run

Ran `.venv/bin/python -B -W error -u targets/endrullis-hendriks-lmcs2010-outermost-csr-labelings/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=8219 | EH10_VERIFY_OK Ex9.9=(2, 6, 9, 3, 6) hint=(7,4) R1=(4, 6, 9, 11, 20) R3=(4, 26, 29, 200, 200) R4_nll=(1, 3, 3, 5, 5) R_killer=(old_rk=1,new_rk=0) sharp=(R1:OK,R2:OK,R3p:OK,R4:2step_loop,R5:3step_loop) exp=[(1, 6, 8, 2, 3), (2, 6, 12, 2, 5), (3, 6, 20, 2, 9), (4, 6, 36, 2, 17)] ALL_CHECKS_PASSED
```
Also ran an independent clean-room `cut`/`merge`/`shrink` (EH10 Def. 7.3 + 8.3) verification across all 7 TRSs (confirming identical minimized algebra sizes and `(R5) => (R1)+(R2)`) and confirmed the counterexample `p(f(g(c, d))) -> p(g(g(c, d), s(g(c, d))))` (`(1, 1, 0, 0) -> (2, 0, 1, 1)`) refuting `PROOF.md` line 144's lexicographic measure (`B1`).

---

## 6. Disposition

**`FAIL`** — return to `@coordinator` for surgical fixes of `B1`, `B2`, `B3` (and §4 minor nits) in `PROOF.md` and `TARGET.md` (no changes needed to the core theorem's construction or `verify.py`, though an assertion checking the minimal-term properties of $\mathcal{R}_5^\#$ may optionally be added). Ready for fast R2 delta re-audit once updated.
