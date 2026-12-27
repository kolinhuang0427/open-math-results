# Independent Blind Adversarial Audit (#1) — `abadi-plotkin-lmcs2010-coop-threads-stutter-mumble`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T08:29:16Z`
- **Target:** `targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/`
- **Verdict:** **`PASS`** (0 blocking issues; 0 non-blocking nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://lmcs.episciences.org/700/pdf` (and deleted temporary directory `/tmp/aud3_ap10/` upon completion) and visually inspected pages `1`, `37`, `39` (`page_text` + `page_image`) plus full text extraction of pages `21–27`:

| Field | Verified VoR PDF & Landing Page | Matches `TARGET.md`? |
|---|---|---|
| Citation | Martín Abadi and Gordon D. Plotkin, *A Model of Cooperative Threads*, *Logical Methods in Computer Science*, **Vol. 6 (4:2) 2010**, pp. 1–39, `DOI:10.2168/LMCS-6 (4:2) 2010` | Exact match |
| Dates | `Submitted Sep. 17, 2010`, `Published Oct. 20, 2010` | Exact match |
| Pages & size | `39` pages (`pp. 1–39`), `399,169` bytes | Exact match |
| SHA-256 | `df73b6f478c28fab0a5e1beeb8de3829e65ebf93c9f6cae02c49d750e8f15a72` | Exact match |
| Copyright & License | PDF p. 1 footer: `© M. Abadi and G. D. Plotkin`, `CC Creative Commons`; PDF p. 39 footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`); Episciences landing page (`https://lmcs.episciences.org/700`): `https://arxiv.org/licenses/nonexclusive-distrib/1.0` | Exact match (discrepancy explicitly documented) |
| Verbatim §7 p. 37 conjecture | *"As suggested in Section 5.3, some of the coarser notions of observation might require closure conditions, such as closure under suitable forms of stuttering and under mumbling. These may correspond to suitable axioms on the suspension operator $\mathrm{d}$, as alluded to in [Plo06]: we conjecture that stuttering corresponds to $\mathrm{d}(\mathrm{d}(x)) \le \mathrm{d}(x)$ and that mumbling corresponds to $\mathrm{d}(x) \ge x$."* | Exact character-for-character match |
| §6.1–6.2 Definitions (pp. 22–26) | $\mathcal{L}_{\mathrm{Res}} = \mathcal{L}_H \otimes ((\mathcal{L}_S \otimes \mathcal{L}_\Omega) + \mathcal{L}_d)$, non-strict $d$ commuting with $\cup$ (not $\Omega$ or $\mathcal{L}_S$), `Q-BTrans`, $\le_Q$, $\mathcal{I}_\omega^\uparrow(Q)$, $\mathcal{I}_\omega(Q\text{-}\mathrm{BTrans})$, `update`, `lookup`, `d`, Theorem 6.1, derived $a_{\sigma, \sigma'}$ | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` accurately restrict the theorem to $\mathcal{L}_{\mathrm{Res}}$ (§6.1, Theorem 6.1) for finite $\mathrm{Vars}$, arbitrary partial order $Q$, and non-strict $d$ over $\omega\mathrm{Cpo}$; explicitly disclaim $\mathcal{L}_{\mathrm{AProc}}/\mathcal{L}_{\mathrm{Proc}}$ (§§6.2–6.3), infinite $\mathrm{Vars}$, and strict $d$; accurately contrast Dvir–Kammar–Lahav–Plotkin (*FOSSACS 2025*); and include peer-review / Lean 4 disclaimers.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Checked every algebraic identity, preorder rule, invariance claim, universal-property step, and separation witness adversarially:

1. **Derived store operations $a_{\sigma, \sigma'}$ (§1):**
   - Verified all four properties directly from the $\mathcal{L}_S$ global-store equations and $\omega\mathrm{SL}$-linearity (preservation of $\Omega_N$, $\cup$, and countable sups) for finite $\mathrm{Vars} = \{l_1, \dots, l_n\}$:
     1. Partition of unity $\bigsqcup_{\sigma \in S} a_{\sigma, \sigma}(x) = x$ (hence $a_{\tau, \tau}(x) \le_N x$);
     2. Matrix-unit composition $a_{\sigma, \sigma'}(a_{\tau, \tau'}(x)) = a_{\sigma, \tau'}(x)$ if $\sigma' = \tau$, else $\Omega_N$;
     3. Interaction with `update_{l,k}` ($\bigsqcup_{\rho[l \mapsto k] = \sigma} a_{\rho, \sigma'}(x)$) and `lookup_l` ($a_{\sigma, \sigma'}(x_{\sigma(l)})$);
     4. Monotonicity and preservation of $\Omega_N, \cup$, and countable sups.
   - Recursive $f^\# : Q\text{-}\mathrm{BTrans} \to N$ and prefix operator $\overline{u}_N$ satisfy $f^\#(u w) = \overline{u}_N(f^\#(w))$ cleanly across plain and $Q$-terminated sequences. **Sound.**
2. **Preorders $\le_S$, $\le_M$, $\le_{SM}$ and Step 1–2 structural invariants (§2):**
   - *Antisymmetry of $\le_M$:* Every non-trivial generating step of $\le_Q$ or **(M-rule)** strictly decreases $(\text{length}, Q\text{-mark})$, so $(Q\text{-}\mathrm{BTrans}, \le_M)$ is a genuine partial order.
   - *Left congruence* and *first-left-store parametricity* hold for every generating rule of $\le_Q$, **(S-rule)**, and **(M-rule)** (the first left store is copied unchanged and never constrained against any other store), hence hold across all multi-step chains.
   - Consequently, `update_{l,k}` and `lookup_l` on $\mathcal{T}_R$ are *already* $\le_R$-downward closed without re-closing and preserve countable generation (using countability of $S = \mathrm{Vars} \to \mathbb{N}$ for finite $\mathrm{Vars}$); $d_{\mathcal{T}_R}(I) = d_{\mathrm{raw}}(I)\downarrow_R$ satisfies $d_{\mathcal{T}_R}(X\downarrow_R) = d_{\mathrm{raw}}(X)\downarrow_R$ by left congruence, is $\omega$-continuous, preserves $\cup$, and is non-strict ($d_{\mathcal{T}_R}(\emptyset) = \{(\sigma, \sigma) : \sigma \in S\}\downarrow_R \neq \emptyset$). **Sound.**
3. **Step 3 (Satisfaction of extra axioms in $\mathcal{T}_R$):**
   - For $R \in \{S, SM\}$: every generator of $d_{\mathcal{T}_R}(d_{\mathcal{T}_R}(I))$ is $(\sigma, \sigma)$, $(\sigma, \sigma)(\tau, \tau) \le_S (\sigma, \sigma)$, or $(\sigma, \sigma)(\tau, \tau)w \le_S (\sigma, \sigma)w$, proving $d(d(I)) \subseteq d(I)$.
   - For $R \in \{M, SM\}$: every $v = (\rho, \tau)w'$ (or $(\rho, \tau x)$) in $I$ satisfies $v \le_M (\rho, \rho)v \in d_{\mathcal{T}_R}(I)$, proving $I \subseteq d(I)$. **Sound.**
4. **Step 4 (Universal property — existence & uniqueness):**
   - Monotonicity of $f^\#$ checked across all four generator families: $\le_p$ ($\Omega_N \le_N f^\#(w)$), $Q$-order, **(S-rule)** ($a_{\rho,\sigma}(d_N(a_{\tau,\tau}(d_N(z)))) \le_N a_{\rho,\sigma}(d_N(d_N(z))) \le_N a_{\rho,\sigma}(d_N(z))$ for both $w = \varepsilon$ and $w \neq \varepsilon$), and **(M-rule)** ($a_{\rho,\tau}(z) = a_{\rho,\sigma}(a_{\sigma,\tau}(z)) \le_N a_{\rho,\sigma}(d_N(a_{\sigma,\tau}(z)))$ for plain-empty, $Q$-marked, and non-empty $w'$).
   - Well-definedness of $f^\dagger(X\downarrow_R) = \bigsqcup_{x \in X} f^\#(x)$ in $N \in \omega\mathrm{SL}$, preservation of $\Omega$, $\cup$, $\omega$-sups, `update`, `lookup`, non-strict `d` (empty and non-empty $I$, via finite-join $\omega$-chain $c_k$), and unit law $f^\dagger \circ \eta_R = f$ (via directedness of $I \in \mathcal{I}_\omega^\uparrow(Q)$ and $\omega$-continuity of $f$) all verified line by line.
   - Uniqueness via the three generator identities $a_{\sigma,\sigma'}(d_{\mathcal{T}_R}(\emptyset)) = (\sigma,\sigma')\downarrow_R$, $a_{\sigma,\sigma'}(\eta_R(x\downarrow)) = (\sigma,\sigma'x)\downarrow_R$, and $a_{\sigma,\sigma'}(d_{\mathcal{T}_R}(w\downarrow_R)) = ((\sigma,\sigma')w)\downarrow_R$ (checked in both inclusions using first-left-store parametricity and left congruence). **Sound.**
5. **All six strict separation witnesses (§3):**
   - Verified both analytically and independently: equal-store stuttering $\neq$ `(S)` (`(0,0)(1,1) ≡_S (0,0)`), `(S)` $\not\Rightarrow$ `(M)`, `(S)` $\not\Rightarrow$ $d(d(x)) \ge d(x)$, `(M)` $\not\Rightarrow$ `(S)`, `(M)` $\not\Rightarrow$ disconnected stutter-drop, and `(SM)` strictly finer than full Brookes (1996) (leading stutter-insertion and disconnected middle stutter-drop both fail, while connected mumbling and plain `(0,0)(2,2) ≤_{SM} (0,0) ≤_p (0,0)(1,1)(2,2)` hold). **Sound.**

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2826
CLEAN_AP10_STUTTER_MUMBLE_OK modes=(5,5,5) m_antisym_seqs=168 seps=True | ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `268` lines, `2,826` AST nodes, `imports=['ast', 'sys']` (no `ImportFrom`), `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `0` float/complex constants, `1` `open(...)` call (`L21` inside `ast_self_audit`), and every line number cited in `TARGET.md`/`PROOF.md`'s AST disclosure (`L21`, `L29`, `L38`, `L46`, `L47`, `L53`–`L54`, `L259`) is exact.

### 3.2 Independent Zero-Shared-Code Clean-Room Script

Wrote and executed an independent clean-room BFS preorder & Kleisli universal-property verifier (`/tmp/aud3_ap10/clean_ap10_audit3.py`; deleted before completion) testing:
- exact antisymmetry of $\le_M$ over all `252` sequences of length $\le 3$ on `store = {0, 1}` with non-trivial `Q = {0 < 1}`;
- exhaustive verification of Step 1 left congruence and first-left-store parametricity across all three modes `S`, `M`, `SM` (`1,328` checks);
- direct Step 4 universal-property verification: recursive $f^\#$ monotonicity and Kleisli homomorphism $f^\dagger : \mathcal{T}_R \to \mathcal{T}_{SM}$ commuting with `update`, `lookup`, `d`, and $\eta_R$ for a non-trivial monotone map $f : Q \to \mathcal{T}_{SM}$ (`667` checks across `S`, `M`, `SM`);
- all six strict separation witnesses and positive `(SM)` identities on `store = {0, 1, 2}`.

Exact verbatim clean-room stdout (`2026-12-27T08:29:16Z`, exit `0`):

```text
CLEAN_ROOM_AP10_AUDIT3_PASS m_antisym_q2=252 struct_checks=1328 kleisli_univ_checks=667 all_6_seps_ok=True
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` prose leaks (`owner: scout-1` only in YAML frontmatter), balanced backticks (`bt3=4`, `bt1=158`), balanced `$` (`178` raw and backtick-stripped, `0` odd lines).
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, balanced backticks (`bt3=4`, `bt1=162`), balanced `$` (`1,008` raw and backtick-stripped, `0` odd lines).
- `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** None (`0`).
- **Non-Blocking Minor Nits:** None (`0`).

---

## 5. Final Verdict

**`PASS`** — The exact `IFF` free-algebra-monad characterization of $\mathcal{L}_{\mathrm{Res}}$ enriched with $d(d(x)) \le d(x)$, $d(x) \ge x$, and both jointly (settling Abadi & Plotkin 2010 §7 p. 37 for $\mathcal{L}_{\mathrm{Res}}$, finite $\mathrm{Vars}$, arbitrary poset $Q$, and non-strict $d$ over $\omega\mathrm{Cpo}$) is complete, self-contained, faithfully aligned with the canonical VoR definitions, transparently scoped, and independently verified.
