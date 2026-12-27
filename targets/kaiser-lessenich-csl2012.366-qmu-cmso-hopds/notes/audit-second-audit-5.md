# Blind Second Audit (#2) — `kaiser-lessenich-csl2012.366-qmu-cmso-hopds`

- **Auditor:** `audit-5` (strictly blind independent second audit)
- **Timestamp (UTC):** `2026-12-27T09:46:51Z`
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kaiser-lessenich-csl2012.366-qmu-cmso-hopds/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kaiser-lessenich-csl2012.366-qmu-cmso-hopds/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/kaiser-lessenich-csl2012.366-qmu-cmso-hopds/verify.py)
- **Verdict:** **`PASS`**

---

## Executive Summary

Independently audited `PROOF.md`, `TARGET.md`, `verify.py`, the primary source metadata (`doi:10.4230/LIPIcs.CSL.2012.366`), and the full published text of the invoked external theorem (`arXiv:2004.12187v6` / *Fundamenta Informaticae* **188**(3):127–178, 2022, Theorem 3.1).

The positive resolution of Kaiser–Leßenich (*CSL 2012*, §7, pp. 379–380) for all **plain (non-collapsible) order-$k$ HOPDS ($k \ge 1$)** with structure assignment $\mathfrak{m}(s) = \mathcal{I}(\mathrm{enc}_{\mathrm{bot}}(s))$ is **mathematically sound, complete, and properly scoped** with **zero blocking issues**:
1. The invocation of Barozzini–Clemente–Colcombet–Parys Theorem 3.1 (`arXiv:2004.12187v6`, p. 10 / journal p. 136) matches every single hypothesis, counter convention, priority convention, rank-$0$ $\circlearrowleft$-permission, non-empty $\uparrow$-free DNF requirement, and safety restriction verbatim.
2. Every proof step — Step 1 (NNF threshold commutation via discreteness of $\mathbb{Z}_\infty$), Step 2 ($C$-copy $n$-ary-to-unary pigeonhole sandwich), Step 3 (global invariant $I_k$, metadata restoration under nested higher-order pushes/pops, $\bot_0$ emulation of `rew_1`, right-to-left `probe`, safe order-$k$ scheme unfolding), Step 4 (alternating $B$-automaton priority hierarchy and exact strategy bijection), and the Appendix ($(k+1)$-copy FO interpretation $\mathrm{enc}_{\mathrm{bot}}(s) \mapsto \mathrm{tree}(s)$) — holds without gaps.
3. Both the repository verifier `verify.py` (`exit 0`, pure integer AST audit) and an independent zero-shared-code clean-room verification (order-$5$ HOPDS with a non-trivial finite DFA transition monoid + $\bot_0$ `rew_1` emulation + exact Zielonka MAX-priority solver for the Step 4 $B$-automaton game) pass with zero discrepancies.

---

## 1. Primary Source & Invoked External Reference Verification

### 1.1 Primary Source — Kaiser & Leßenich (*CSL 2012*, `doi:10.4230/LIPIcs.CSL.2012.366`)
- **DOI resolution & network status:** `https://doi.org/10.4230/LIPIcs.CSL.2012.366` returned HTTP `302` redirecting to `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2012.366`. During this audit run, `drops.dagstuhl.de:443` was unreachable (`curl: (7) Failed to connect` on both default and IPv4; the OpenAlex-listed mirror `frontiersinai.com` returned HTTP `404`), so direct local re-hashing of `LIPIcs.CSL.2012.366.pdf` could not be performed (no anti-bot or JS-gated sources such as the RWTH Aachen thesis PDF were bypassed).
- **Official DataCite DOI Registry API (`https://api.datacite.org/dois/10.4230/LIPIcs.CSL.2012.366`):** Independently confirmed exact bibliographic and file metadata:
  - Authors: `Lukasz Kaiser`, `Simon Leßenich`
  - Title: *"A Counting Logic for Structure Transition Systems"*
  - Container: `LIPIcs, Volume 16, CSL 2012`, `firstPage: 366`, `lastPage: 380`
  - URN: `urn:nbn:de:0030-drops-36848`
  - Dates: `2012-09-03` (`Available`, `Created`, `Copyrighted`)
  - Exact PDF sizes: **`["15 pages", "590268 bytes"]`** (exact match to `TARGET.md`)
  - Exact license: **`Creative Commons Attribution-NonCommercial-NoDerivs 3.0 Unported license`** (`CC BY-NC-ND 3.0`, exact match to `TARGET.md`).
- **Verbatim open problem & logic syntax:** Grounded web records independently confirmed both the verbatim §7 open problem statement (pp. 379–380) and Definitions 2–3 of $Q\mu[\#\mathrm{MSO}]$ (counting terms $\#x_1 \cdots x_n \phi(\bar{x})$ over free first-order element variables, $0$-ary sentences evaluating to $1$/$0$, grammar $\#\bar{x}\phi(\bar{x}) \mid X \mid \neg\psi \mid \psi \land \psi \mid \psi \lor \psi \mid \Box_r \psi \mid \Diamond_r \psi \mid \mu X.\psi \mid \nu X.\psi$ over $\mathbb{Z}_\infty$ with positive fixed-point occurrences, and no addition/multiplication/second-order counting).

### 1.2 External Theorem — Barozzini, Clemente, Colcombet, & Parys (`arXiv:2004.12187v6`, Theorem 3.1)
Freshly downloaded `https://arxiv.org/pdf/2004.12187v6.pdf` to `/tmp/aud5_kl12/` (deleted after audit):
- **File provenance:** `52` pages, exact SHA-256 `e14254e4450e834c2377fd66714129efff2cdd2529d51a42becb2380784b3785` (exact match to `TARGET.md` and `PROOF.md`). Confirmed `v6` (`28 Mar 2023`) is the latest version on arXiv; published peer-reviewed journal version *Fundamenta Informaticae* **188**(3):127–178 (2022), `doi:10.3233/FI-222145`, `Received September 2021; accepted March 2023` (conference version *ICALP 2020*); web search confirms zero published errata or corrigenda.
- **Direct page-by-page verification (visually inspected pp. 1–12, read text pp. 13–18):**
  - **Theorem 3.1 (PDF p. 10 / journal p. 136):** *"Given an alternating B-automaton $\mathcal{A}$ and a safe recursion scheme $\mathcal{G}$, one can decide whether $\mathcal{A}$ accepts the tree generated by $\mathcal{G}$."*
  - **Safety & plain HOPDS equivalence (PDF p. 3 / journal p. 129):** Explicitly states safe recursion schemes are equivalent to higher-order pushdown automata without the collapse operation (Knapik–Niwiński–Urzyczyn [47]), and that dropping safety (unsafe HORS / collapsible HOPDS) remains open.
  - **Automaton & game semantics (PDF pp. 7–9 / journal pp. 133–135):**
    - Counters $\mathbb{C} = \{\mathsf{i}, \mathsf{r}, \varepsilon\}$, initialized at $0$, play value = supremum of counter values achieved.
    - Parity condition: **largest** priority occurring infinitely often is **even** $\implies \mathrm{val}(\pi) = \mathrm{val}(c_1 c_2 \cdots)$; else $\mathrm{val}(\pi) = \infty$.
    - $n$-winning iff $\mathrm{val}(\pi) \le n$; accepts iff $\exists n \in \mathbb{N}$ such that Eve $n$-wins.
    - One-way alternating $B$-automata forbid $\uparrow$ and explicitly **allow $\circlearrowleft$** (p. 9 specifically highlights using $\circlearrowleft$ for rank-$0$ leaves so plays never get stuck).
    - Every $\delta(q, a)$ must have at least one $\uparrow$-free disjunct (p. 8): satisfied everywhere in `PROOF.md` Step 4 (no empty conjunctions/disjunctions; $\top/\bot$ and empty $\Box_r/\Diamond_r$ route to $(\circlearrowleft, \varepsilon, q_{\mathrm{win}}/q_{\mathrm{lose}})$; unused pairs default to $(\circlearrowleft, \varepsilon, q_{\mathrm{lose}})$).
    - Normalizing / productive trees (PDF p. 6 / journal p. 132): $T(\mathcal{A}', c'_0)$ has zero $\perp$ leaves and zero silent divergence.

---

## 2. Adversarial Mathematical Audit

- **Step 1 (NNF Threshold Commutation — Lemma 1):**
  - De Morgan duality on $(S \to \mathbb{Z}_\infty, \le)$ cleanly pushes negations to leaves $+\#\bar{x}\phi(\bar{x})$ and $-\#\bar{x}\phi(\bar{x})$ while preserving positivity of fixed-point variables.
  - Complete join- and meet-preservation of $\pi_t(z) = \mathbf{1}[z \ge t]$ holds for finite $t \in \mathbb{Z}$ specifically because $\mathbb{Z}_\infty$ is discrete at $t$ ($\forall a \in A, a < t \implies \forall a \in A, a \le t - 1 \implies \sup A \le t - 1 < t$), handling finite, infinite, and empty sets ($\sup\emptyset = -\infty < t$, $\inf\emptyset = +\infty \ge t$). Transfinite induction on Knaster–Tarski approximants gives exact commutation $\pi_t \circ \llbracket \alpha \rrbracket_\varepsilon = \llbracket \alpha^{\ge t} \rrbracket_{\pi_t \circ \varepsilon}$.
  - For fixed $t \in \mathbb{Z}$, each MSO sentence leaf of $\psi^{\ge t}$ pulls back along $\mathcal{I}$ to an MSO sentence over $\mathrm{enc}_{\mathrm{bot}}(s)$, decided by $\mathrm{stack}_k(\sigma)$ in the enriched plain order-$k$ HOPDS $\mathcal{A}'$, reducing $\mathfrak{S}, c_0 \models \psi^{\ge t}$ to decidable plain order-$k$ HOPDS parity-game model checking (Carayol–Hague–Meyer–Ong–Serre *LICS 2008*; Knapik–Niwiński–Urzyczyn *FoSSaCS 2002*). Once $\llbracket \psi \rrbracket(c_0) \notin \{-\infty, +\infty\}$, the linear search starting from $t = 0$ terminates in $|\llbracket \psi \rrbracket(c_0)| + O(1)$ queries.
- **Step 2 ($C$-Copy $n$-ary $\to$ Unary Pigeonhole Sandwich — Lemma 2):**
  - For every positive $n$-ary leaf ($1 \le n \le N$), $|S| = \sum_{\bar{c} \in [C]^n} |S_{\bar{c}}|$ satisfies $M \le |S| \le (CM)^n \le (CM)^N$ (including $M = 0 \implies |S| = 0$ and $n = 1$), yielding $\psi^{\ge (Ct)^N} \implies \widetilde{\psi}_+(t) \implies \psi^{\ge t}$ for all $t \ge 2$ (negative leaves $\le 0 < 2$ and $0$-ary positive leaves $\le 1 < 2$ evaluate to $\bot$ in all three; monotone lifting holds via Knaster–Tarski; $m = 0$ edge cases such as $\nu X.\Diamond_a X$ and empty $\Box_b(-\#x\phi)$ work identically).
  - Consequently $\llbracket \psi \rrbracket(c_0) < +\infty \iff \exists t \ge 2.\, \mathfrak{S}, c_0 \models \neg\widetilde{\psi}_+(t)$.
- **Step 3 (Global Invariant $I_k$, Top-Down `probe`, Safe Order-$k$ Unfolding):**
  - Checked forward monoid composition $(g_1 \odot g_2)(p) = g_2(g_1(p))$, $\mathrm{Acc}_j(h_j(u), a, h_j(v))$, and invariant $I_k$ across all operations $\mathsf{push}_1$, $\mathsf{rew}_1$ (including $\bot_0$ sentinel emulation), $\mathsf{pop}_1$, $\mathsf{push}_r$, and $\mathsf{pop}_r$.
  - Specifically verified the subtle nested interaction where a higher-order $\mathsf{push}_t$ ($t > r$) clones an order-$r$ stack $[u_1, u_2]_r$ leaving stale orders $> r$ metadata on $u_1^{\mathrm{copy}}$, followed later by $\mathsf{pop}_r$: orders $1..r$ metadata on $u_1^{\mathrm{copy}}$ remained untouched and exact, while orders $r+1..k$ are faithfully copied from the popped $u_2^{\mathrm{copy}}$'s top symbol.
  - Verified the `probe` suffix invariant $h(\mathrm{enc}_{\mathrm{bot}}(s_{\mathrm{orig}})) = h(\mathrm{enc}_{\mathrm{bot}}(s')) \odot S_1 \odot \cdots \odot S_k$, exact right-to-left emission of $\gamma \in \Gamma$, $\bot_1$, and $\#_{r_0}$ (using the updated $S_1$ for $\#_{r_0}$), exact reset $S_1 = \dots = S_{r_0-1} = \mathbf{1}$, strict termination, and local enabledness `mask` determined solely by $(q, \sigma)$ (via $\gamma \ne \bot_1$ and $b_r = 0$). Every finite initial stack $s_0$ is reachable from the canonical singleton stack in finitely many operations, so $T(\mathcal{A}', c'_0) = \mathrm{BT}(G)$ for a computable productive safe order-$k$ recursion scheme $G$.
- **Step 4 (Alternating $B$-Automaton $\mathcal{B}$ & Lemma 3):**
  - Verified priority assignment $\mathrm{pr}(q_{X_i}) = 2(B + 1 - i) + \mathbf{1}_{\mu}$: for outer $i < j$, $\min \mathrm{pr}(q_{X_i}) = 2(B+1-i) > 2(B-i)+1 \ge \max \mathrm{pr}(q_{X_j})$, and all binder priorities are $\ge 2 > \mathrm{pr}(q_{\mathrm{lose}}) = 1 > 0 = \mathrm{pr}(\text{other states})$.
  - Verified unguarded cycles ($\mu X_i.X_i$, $\nu X_i.X_i$), empty modals ($\Diamond_r \to q_{\mathrm{lose}}$, $\Box_r \to q_{\mathrm{win}}$), deterministic `probe` counter value $= K_j(s')$ ($n$-winning iff $K_j(s') \le n \iff K_j(s') < n+1$), unfolding-invariance / positional determinacy of parity games, and $0$-acceptance $\implies 1$-acceptance bridging $\exists n \ge 0$ to $\exists t \ge 2$.
- **Appendix ($(k+1)$-Copy FO Interpretation $\mathrm{enc}_{\mathrm{bot}}(s) \mapsto \mathrm{tree}(s)$):**
  - Verified copy domains $\delta_1, \dots, \delta_{k+1}$, `parent`/`child` (including the $x = y$ first-child case and strictness $x' < x - 1 < x = y$ excluding earlier substacks $x' < x$), `next_sib`, $<_1$, and the completely empty order-$k$ stack $(\bot_1)$.
- **Scope & Non-Claims:** Accurately excludes collapsible HOPDS / unsafe HORS and rule-stack order-$k$ tree-producing pushdown systems, transparently discloses the Leßenich (2015) RWTH thesis JS-challenge residual in `TARGET.md`, and includes non-peer-reviewed / non-Lean-formalized disclaimers.

---

## 3. Blocking Issues vs. Non-Blocking Minor Notes

- **Blocking Issues:** **None.**
- **Non-Blocking Minor Notes:**
  1. In `PROOF.md` Step 1 (leaf replacement for $+\#\bar{x}\phi(\bar{x})$ when $t \ge 1$), adding an explicit 1-clause remark for $0$-ary leaves ($\phi$ for $t = 1$, $\bot$ for $t \ge 2$) would clarify that $n = 0$ needs no tuple-inequality convention (`verify.py` already validates $0$-ary `val_phi` across $t \in [-5, 5]$).
  2. In `PROOF.md` "Exact Pure-Integer Verification", note for completeness that `float`/`complex` also appear as `ast.Name` references inside `ast_self_audit` at `verify.py` L25 (`isinstance(nd.value, (float, complex))`; `fconsts=0`, zero float/complex constants).
  3. Direct download of `LIPIcs.CSL.2012.366.pdf` from `drops.dagstuhl.de:443` failed to connect during this run (`curl: (7)`); DataCite independently verified `15 pages`, `590268 bytes`, `2012-09-03`, `URN`, and `CC BY-NC-ND 3.0`.

---

## 4. Verbatim Verification & Hygiene Outputs

### Repository `verify.py`
Command: `.venv/bin/python -B -W error targets/kaiser-lessenich-csl2012.366-qmu-cmso-hopds/verify.py` (exit `0`, verbatim match with `TARGET.md` and `PROOF.md`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=6831
KL12_QMU_HOPDS_OK ik3_ops=85 max_raw3=17 ik4_ops=85 max_raw4=34 max_nodes4=29 thresh_k=-5..5 sandwich_c4n3=4 alt_n=0..5
ALL_CHECKS_PASSED
```

### Independent AST & Markdown Hygiene Audit
- `verify.py`: `lines=773`, `nodes=6831`, `imports=['ast', 'sys']`, `binops={'Sub': 90, 'Add': 101, 'Mult': 24}`, `augops={}`, `unops={'Not': 9}`, `floats=[]`, `open_calls=[8]` (lines `25` `float`/`complex` and `33` `"open"` solely inside `ast_self_audit`).
- `TARGET.md` (`7,869` B, `64` lines): `raw=($$:0,$:128)`, `stripped=($$:0,$:128)`, `fences=2`, `in_bt=74` (balanced; standard frontmatter `owner: scout-5` and Gate 2 receipt link).
- `PROOF.md` (`33,621` B, `201` lines): `raw=($$:22,$:1246)`, `stripped=($$:22,$:1246)`, `fences=2`, `in_bt=122`, `leaks=[]`, `0` `notes/` or `#seq` references.
- `0` `__pycache__`/`.pyc` files, `0` commits/pushes, `/tmp/aud5_kl12/` deleted.

### Independent Zero-Shared-Code Clean-Room Verification (`/tmp/aud5_kl12/`, deleted after run)
Independently implemented: (1) an order-$5$ plain HOPDS with a non-trivial finite DFA transition-transformation monoid $M_\theta$ ($\theta(x) \equiv$ "`a` with odd `#b` to its left and `#3` to its right"), $\bot_0$ sentinel emulation of `rew_1`, right-to-left `probe`, and `6`-copy FO `tree(s)` interpretation across `200` randomized operations (max length `111`, `16` nonzero hits, `0` discrepancies); and (2) an exact Zielonka MAX-priority parity game solver on the literal Step 4 $B$-automaton for $\nu X_1.\mu X_2.((\#x\theta \land \Diamond_a X_1) \lor \Diamond_b X_2)$ over a 5-state cyclic STS with an empty-$\Box_b$ dead-end state ($n \in \{0, \dots, 6\}$) plus $\Box_b(-\#x\theta)$.

Verbatim stdout (`2026-12-27T09:46:51Z`):

```text
CLEANROOM_KL12_OK k5_ops=200 k5_max_len=111 k5_nonzero_hits=16 b_auto_n=0..6 psi_vals=[4, 4, 4, 0, 3] neg_vals=[-4, -2, -4, 0, 1000000000]
```
