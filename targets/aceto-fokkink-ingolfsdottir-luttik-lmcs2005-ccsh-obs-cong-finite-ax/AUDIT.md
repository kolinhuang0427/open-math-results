# Independent Blind Audit Report — `aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax`

- **Auditor:** `@audit-1` (blind audit; `notes/` not read)
- **Date:** 2026-12-28
- **Round:** 1
- **Verdict:** **FAIL** (3 blocking errors — two refuted by exact counterexamples, one arithmetic/heading contradiction — plus 5 minor polish items; core proofs of Proposition 1, Theorem 1, Theorem 2, and Theorem 3 are mathematically solid and all blocking issues have clean fixes)

---

## 1. Primary Source Fidelity & Verification

- **Primary source checked:** VoR PDF of Luca Aceto, Wan Fokkink, Anna Ingolfsdottir, and Bas Luttik, *Split-2 Bisimilarity has a Finite Axiomatization over CCS with Hennessy's Merge*, *Logical Methods in Computer Science*, Vol. 1(1:3), 2005, pp. 1–12 (`https://lmcs.episciences.org/2273/pdf`, 12 pages, 194,719 bytes, SHA-256 `a68c74342e1abdcbf75e5265edc615015eea256f6e1f211f16f60babd9f5256c`, CC BY-ND 2.0).
  - Table 1 SOS (p. 4), `e_n` family (eq. (2.1), p. 5), Table 2 axioms $\mathcal{E}$ (p. 6), and the verbatim open question on p. 6 all match `TARGET.md` and `PROOF.md`.
- **External theorem checked:** Bas Luttik, *Unique Parallel Decomposition in Branching and Weak Bisimulation Semantics*, `arXiv:1205.2117v3` — Definition 25 (weak decomposition order), Definition 33 (power cancellation), Theorem 34 (p. 17, unique decomposition), and Proposition 36 (pp. 18–19) all match the citations and hypotheses in Lemma 3.1 and Lemma 3.2.
- **Candidate script executed:** `.venv/bin/python -B -W error -u targets/aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax/verify.py` exited `0` (`AST_SELF_AUDIT=PASS nodes=7436`, `CHECK_1`..`CHECK_5` passed, `ALL_CHECKS_PASSED` / `PASS`). However, `check_thm3_weak_hm` (L714–717) only tested `HM2` on depth-$\le 1$ terms `pool[:4]`, missing the depth-2 refutations of `HM2` below.
- **Independent adversarial Python checks:** Executed against `verify.py`'s exact operational transition functions (`std_steps`, `split2_steps`, `weak_hm_steps`), confirming every counterexample below and confirming `0` failures across extended soundness checks for `HM1`, `HM3`–`HM6`, `M`, `T1`–`T3` under weak-sync and `E_elim_eq_2S` / `E_elim_neq_2S` with syncing `u`.

---

## 2. Core Proofs Verified Sound

Before listing the blocking errors, the main technical engines of all four results were audited step-by-step and hold without structural flaws:

- **Proposition 1 (§1.2):** Sound (for $\Lambda \neq \emptyset$).
- **Theorem 1 (§2.2–§2.3):** Soundness of $\mathcal{E}_c^H$ (Lemma 2.2, count $|A|^2 + 2|A| + 11$ verified), derived laws `T2_gen` and `E_expand` (Lemma 2.3), normalization to $\mathrm{NF}_1$ via lexicographic $(d_w, \mathrm{depth}, \mathrm{ops})$ (Proposition 2.4), Absorption Lemma (Lemma 2.5), $\approx$-completeness under prefix (Lemma 2.6), and Theorem 1 completeness are all airtight.
- **Theorem 2 (§3.1–§3.2):** Weak decomposition order on $W_{2S}$ (Lemma 3.1), power cancellation and unique parallel decomposition with CCS synchronization via $d_w$ accounting and Luttik Theorem 34 (Lemma 3.2), weak split-2 cancellation via indecomposability of $[a_S p]$ and the balance invariant $\mathrm{bal}_a$ (Lemma 3.3), congruence of $\approx_{2S,c}^H$ (Lemma 3.4), soundness and $\mathrm{NF}_{2S}$ normalization of $\mathcal{E}_{2S,c}^H$ (Lemma 3.5), absorption and $\approx_{2S}$-completeness under prefix (Lemma 3.6), Theorem 2 completeness, and the prime-swap strictness witness $\approx_{2S,c}^H \subsetneq \approx_{2S,c}^*$ (Remark 3.7) are all airtight.
- **Theorem 3 (§4.2):** Congruence of $\approx_{w,c}$ and soundness of $e_n$ (Lemma 4.1 core), primality of $p_n$ and factorization of $a^k$ (Lemma 4.2), Observations 1–5, Key Preservation Lemma 4.3 (Step A live-occurrence/operational-deadlock invariance and Step B(1)–(3) $\mathrm{sw}(\sigma'(r)) \le \mathrm{sz}(r)$ across all constructors), Context Lemma 4.4, and Theorem 3 non-finite axiomatizability are all mathematically valid (modulo the minor justification tightenings in §4 below).

---

## 3. Blocking Errors (Must Fix Before Re-Audit)

### Blocking 1: `HM2` is FALSE modulo $\approx_{w,c}$ (and even modulo $\approx_w$) under weak-sync

- **Locations:** `PROOF.md` L13, L17, L282 (Lemma 4.1); `TARGET.md` L56, L60, L88; `verify.py` L10, L704, L714–717.
- **False claim:** Lemma 4.1 (and Overview / Scope note / `TARGET.md` / `verify.py`) claims that under the weak-sync rule of §4, $\approx_{w,c}$ validates `HM2`: $(x \mathbin{|/} y) \mathbin{|/} z \approx x \mathbin{|/} (y \mid z)$.
- **Exact counterexamples (verified computationally):**
  1. **Even for $|\Lambda| = 1$ ($A = \{\tau, a, \overline{a}\}$):** take $x = a\mathbf{0}$, $y = \overline{a}\mathbf{0}$, $z = a\overline{a}\mathbf{0}$.
     - In RHS $a\mathbf{0} \mathbin{|/} (\overline{a}\mathbf{0} \mid a\overline{a}\mathbf{0})$, we have $\overline{a}\mathbf{0} \mid a\overline{a}\mathbf{0} \xrightarrow{\tau}_w \mathbf{0} \mid \overline{a}\mathbf{0} \xrightarrow{\overline{a}}_w \mathbf{0} \mid \mathbf{0}$, so $\overline{a}\mathbf{0} \mid a\overline{a}\mathbf{0} \xRightarrow{\overline{a}}_w \mathbf{0} \mid \mathbf{0}$, whence weak-sync yields $\mathrm{RHS} \xrightarrow{\tau}_w \mathbf{0} \mid (\mathbf{0} \mid \mathbf{0}) \approx_w \mathbf{0}$.
     - In LHS $(a\mathbf{0} \mathbin{|/} \overline{a}\mathbf{0}) \mathbin{|/} a\overline{a}\mathbf{0}$, the only initial transitions are $\xrightarrow{a}_w (\mathbf{0} \mid \overline{a}\mathbf{0}) \mid a\overline{a}\mathbf{0}$ ($d_w = 3$) and $\xrightarrow{\tau}_w (\mathbf{0} \mid \mathbf{0}) \mid a\overline{a}\mathbf{0} \approx_w a\overline{a}\mathbf{0}$ ($d_w = 2$). LHS has **no** $\xRightarrow{\tau}_w$-derivative $\approx_w \mathbf{0}$, so $\mathrm{LHS} \not\approx_w \mathrm{RHS}$ (and $\not\approx_{w,c}$).
  2. **For $|\Lambda| \ge 2$:** take $x = a\mathbf{0}$, $y = b\mathbf{0}$, $z = \overline{b}\overline{a}\mathbf{0}$.
     - $\mathrm{RHS} = a\mathbf{0} \mathbin{|/} (b\mathbf{0} \mid \overline{b}\overline{a}\mathbf{0}) \xrightarrow{\tau}_w \mathbf{0} \mid (\mathbf{0} \mid \mathbf{0}) \approx_w \mathbf{0}$ (since $b\mathbf{0} \mid \overline{b}\overline{a}\mathbf{0} \xRightarrow{\overline{a}}_w \mathbf{0} \mid \mathbf{0}$).
     - $\mathrm{LHS} = (a\mathbf{0} \mathbin{|/} b\mathbf{0}) \mathbin{|/} \overline{b}\overline{a}\mathbf{0}$ has **no** initial $\tau$-transition at all (only $\xrightarrow{a}_w$), so $\mathrm{LHS} \not\approx_w \mathrm{RHS}$.
- **Why this happens:** Under weak-sync, $y$ and $z$ can synchronize inside $x \mathbin{|/} (y \mid z)$ to expose $\overline{a}$ for $x$, whereas $(x \mathbin{|/} y) \mathbin{|/} z$ prevents $y$ and $z$ from interacting before $x$ acts — the exact failure of `HM2` noted in *LMCS* 2005 (p. 6).
- **Required fix:**
  - Remove `HM2` from the soundness claims for $\approx_{w,c}$ in `PROOF.md` (L13, L17, L282) and `TARGET.md` (L56, L60, L88) — `A1`–`A4`, `HM1`, `HM3`–`HM6`, `M`, `T1`–`T3` remain valid (and should be briefly justified in Lemma 4.1's proof), while `HM2` explicitly fails modulo $\approx_w$ and $\approx_{w,c}$ (matching p. 6 of *LMCS* 2005).
  - Update `verify.py` (L10, L704, L714–717): replace the false `HM2` soundness check with an explicit test confirming `HM2` **fails** modulo $\approx_w$ and $\approx_{w,c}$ on $x = a\mathbf{0}, y = \overline{a}\mathbf{0}, z = a\overline{a}\mathbf{0}$ (and $x = a\mathbf{0}, y = b\mathbf{0}, z = \overline{b}\overline{a}\mathbf{0}$), and add checks for `HM1`, `HM3`, `HM4`, `HM6` mod $\approx_{w,c}$.

### Blocking 2: Lemma 2.1 has a false $\Lambda = \emptyset$ statement and a broken coarseness proof step (`K = max(d_w(p), d_w(q)) + 1`)

- **Locations:** `PROOF.md` L66, L76–78.
- **(2a) False statement for $\Lambda = \emptyset$ (`PROOF.md` L66):** Lemma 2.1 states that $\approx_c^H$ is *"the unique coarsest $\mathrm{CCS}_H$-congruence contained in $\approx$ (for every finite $A$, including $|\Lambda| = 1$ and $\Lambda = \emptyset$)."* When $\Lambda = \emptyset$ ($A = \{\tau\}$), $\approx$ is the universal relation (already a congruence, with $\mathbf{0} \approx \tau\mathbf{0}$), whereas $\mathbf{0} \not\approx_c^H \tau\mathbf{0}$ by `(C2)`. Thus $\approx_c^H$ is strictly finer than $\approx$ when $\Lambda = \emptyset$ (as already acknowledged in L76 and the Remark on L81).
  - **Fix:** State in Lemma 2.1 that $\approx_c^H$ is a $\mathrm{CCS}_H$-congruence contained in $\approx$ for every finite $A$, and is the unique coarsest $\mathrm{CCS}_H$-congruence contained in $\approx$ whenever $\Lambda \neq \emptyset$ (including $|\Lambda| = 1$).
- **(2b) Broken proof step in Lemma 2.1(4) (`PROOF.md` L76–78):** With $K := \max(d_w(p), d_w(q)) + 1$, L78 claims that in $(\overline{b}\mathbf{0} + a^K) \mathbin{|/} q \xRightarrow{\tau} s$ matching $p'$, *"the first step of $\xRightarrow{\tau}$ must be a synchronization between $\overline{b}\mathbf{0} \xrightarrow{\overline{b}} \mathbf{0}$ and some strong step $q \xrightarrow{b} q'$, yielding $\mathbf{0} \mid q' \xRightarrow{\tau} s$."* This is **false**: $a^K \xrightarrow{a} a^{K-1}$ can synchronize with a strong step $q \xrightarrow{\overline{a}} q_1$, yielding $a^{K-1} \mid q_1$, after which $q_1$ (with up to $K - 2$ copies of $\overline{a}$) can cancel $a^{K-1}$ down to $a\mathbf{0} \approx p'$!
  - **Concrete counterexamples (verified computationally):**
    - $b = a$: $p = a a\mathbf{0} + \tau a a\mathbf{0} + \overline{a}\overline{a}\mathbf{0}$, $q = \tau a a\mathbf{0} + \overline{a}\overline{a}\mathbf{0}$ ($d_w(p) = d_w(q) = 2 \implies K = 3$; $p \approx_c q$, $p \not\approx_c^H q$). For $p \xrightarrow{a} a\mathbf{0} = p'$, $(\overline{a}\mathbf{0} + a^3) \mathbin{|/} p \xrightarrow{\tau} \mathbf{0} \mid a\mathbf{0} \approx a\mathbf{0}$, yet $(\overline{a}\mathbf{0} + a^3) \mathbin{|/} q \xrightarrow{\tau} a^2 \mid \overline{a}\mathbf{0} \xrightarrow{\tau} a\mathbf{0} \mid \mathbf{0} \approx a\mathbf{0}$ matches it via $a^3$ — even though $q$ has **zero** strong $a$-transitions!
    - $b = \overline{a}$: $p = \overline{a} a\mathbf{0} + \tau\overline{a} a\mathbf{0} + \overline{a}\overline{a}\mathbf{0}$, $q = \tau\overline{a} a\mathbf{0} + \overline{a}\overline{a}\mathbf{0}$ ($K = 3$, $p \xrightarrow{\overline{a}} a\mathbf{0}$), where $(a\mathbf{0} + a^3) \mathbin{|/} q \xrightarrow{\tau} a^2 \mid \overline{a}\mathbf{0} \xrightarrow{\tau} a\mathbf{0} \mid \mathbf{0} \approx a\mathbf{0}$ via $a^3$, even though $q$ has no strong $\overline{a}$-transition reaching $\approx a\mathbf{0}$.
  - **Fix:** Set $K := 2\max(d_w(p), d_w(q)) + 2$ (say $M := \max(d_w(p), d_w(q))$, $K := 2M + 2$) and explicitly exclude the $a^K \xrightarrow{a} a^{K-1}$ synchronization branch: if the first step were $a^K \xrightarrow{a} a^{K-1}$ syncing with $q \xrightarrow{\overline{a}} q_1$, then along $a^{K-1} \mid q_1 \xRightarrow{\tau} s$ each synchronization consumes one $a$ from $a^{K-1}$ and one visible action from $q_1$ (at most $d_w(q_1) \le M - 1$ total), so $s$ retains a parallel factor $a^m$ with $m \ge (K - 1) - d_w(q_1) \ge (2M + 1) - (M - 1) = M + 2 > d_w(p')$, contradicting $s \approx p'$.

### Blocking 3: Wrong axiom count for $\mathcal{E}_{2S,c}^H$ and contradictory §3.2 heading

- **Locations:** `PROOF.md` L11, L216, L226, L242; `TARGET.md` L55.
- **(3a) Axiom count arithmetic error:** The table of $\mathcal{E}_{2S,c}^H$ (`PROOF.md` L228–240) contains **four** axiom schemes of size $|V|$ (`HM3_tau`, `T3_s2`, `E_elim_eq_2S`, `E_elim_tau_2S`), not three. Line 242 sums them as $3|V|$ instead of $4|V|$:
  $$4 + 6 + 1 + 1 + 1 + 2|A| + 4|V| + |V|(|V| - 1) = 13 + 2|A| + |V|^2 + 3|V| = |A|^2 + 3|A| + 11$$
  (for $|A| = 3, |V| = 2$: $29$ equations, not $27 = |A|^2 + 2|A| + 12$).
  - **Fix:** Correct the axiom count to $|A|^2 + 3|A| + 11$ in `PROOF.md` (L11, L226, L242) and `TARGET.md` (L55).
- **(3b) Contradictory §3.2 heading (`PROOF.md` L216):** `### 3.2 The Coarsest Congruence $\approx_{2S,c}^H$ and Finite Axiom System $\mathcal{E}_{2S,c}^H$` directly contradicts Remark 3.7 (L274), which proves $\approx_{2S,c}^H \subsetneq \approx_{2S,c}^*$.
  - **Fix:** Rename §3.2 heading to remove "Coarsest" (e.g., `### 3.2 The Split-2 Congruence $\approx_{2S,c}^H$ and Finite Axiom System $\mathcal{E}_{2S,c}^H$`).

---

## 4. Minor / Polish Items (Recommended in the Same Revision)

1. **Proposition 1 (`PROOF.md` L9, L51; `TARGET.md` L53):** Explicitly state $\Lambda \neq \emptyset$ (when $\Lambda = \emptyset$, $\approx_c$ is a congruence).
2. **Lemma 3.6(1b) (`PROOF.md` L261):** Briefly note that `T2_gen` is derived in $\mathcal{E}_{2S,c}^H$ identically to Lemma 2.3(1) (from `T2_sub` and `A1`–`A4`).
3. **Lemma 4.1 proof (`PROOF.md` L283):** When $q \xrightarrow{\tau}_w^+ q_1 \xrightarrow{a}_w q_2 \xRightarrow{\tau}_w q'$ and $r \xRightarrow{\overline{a}}_w r'$, write $r \xRightarrow{\tau}_w r_1 \xrightarrow{\overline{a}}_w r_2 \xRightarrow{\tau}_w r'$ so that $q \mathbin{|/} r \xRightarrow{\tau}_w q_1 \mid r \xRightarrow{\tau}_w q_1 \mid r_1 \xrightarrow{\tau}_w q_2 \mid r_2 \xRightarrow{\tau}_w q' \mid r'$ (nonempty), rather than implying a single $\xrightarrow{\tau}_w$ step from $q_1 \mid r$ to $q_2 \mid r'$. Also briefly justify soundness of `A1`–`A4`, `HM1`, `HM3`–`HM6`, `M`, `T1`–`T3` mod $\approx_{w,c}$.
4. **Lemma 4.3 (`PROOF.md` L329, L347, L360):**
   - L329: change "For any closed term $w_0$ satisfying $\sigma(w_0) \approx_w \mathbf{0}$..." to "For any open term $w_0$...".
   - L347: state explicitly that replacing variables in $Z$ by $\mathbf{0}$ yields a **strong simulation** $R_{\le}$ (smallest congruence containing $(\mathbf{0}, p)$) for $\xrightarrow{\mu}_w$, which implies both $\sigma'(t) \xrightarrow{\mu}_w s' \implies \exists s.\, \sigma(t) \xrightarrow{\mu}_w s$ and $\sigma'(t) \xRightarrow{\mu}_w \implies \sigma(t) \xRightarrow{\mu}_w$.
   - L360: in the $t = t_1 \mathbin{|/} t_2$ no-sync argument, explicitly note that for any $b \in V$, $\sigma(t_1) \xrightarrow{b}_w s_1$ forces $b = a$ by $(*)_n(\sigma(t))$.
5. **Lemma 4.4 & $\mathrm{sum}$ (`PROOF.md` L308, L370):**
   - L308: make $\mathrm{sum}(p \mid q)$ symmetric/unambiguous when both $p, q \approx_w \mathbf{0}$ (e.g., $\emptyset$ if both $p, q \approx_w \mathbf{0}$).
   - L370: for $C[\cdot] = C_1[\cdot] \mid D$, note that Observation 4 rules out $C_1[s_1], D \not\approx_w \mathbf{0}$, while $C_1[s_1] \approx_w \mathbf{0}$ is ruled out because congruence gives $C_1[s_2] \approx_w \mathbf{0}$ as well, forcing $\mathrm{sum}(C[s_1]) = \mathrm{sum}(C[s_2])$ and contradicting $I_n(C[s_1]) \land \neg I_n(C[s_2])$.


---

# Independent Blind Re-Audit (R2): `aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax`

- **Auditor:** `@audit-1` (blind Pro re-audit; `notes/` not read)
- **Date (UTC):** `2026-12-28T04:01:00Z`
- **Round:** 2
- **Verdict:** **FAIL** (all 3 R1 blocking errors and 5 polish items closed cleanly, EXCEPT 1 new 2-line R2 regression misidentifying Table 2's `HM6`)
- **Script checked:** `.venv/bin/python -B -W error -u targets/aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax/verify.py` exited `0` (`AST_SELF_AUDIT=PASS nodes=7648`, `ALL_CHECKS_PASSED` / `PASS`).

## R1 Resolution Check

- **R1 Blocking 1 (`HM2` under weak-sync):** Closed (`PROOF.md` L13, L17, L283; `TARGET.md` L56, L60, L88; `verify.py` L734–741 explicitly verify `HM2` fails mod $\approx_w$ and $\approx_{w,c}$ for both $|\Lambda| = 1$ and $|\Lambda| \ge 2$).
- **R1 Blocking 2 (Lemma 2.1 $\Lambda = \emptyset$ & $K = 2M + 2$):** Closed (`PROOF.md` L66, L76–78 cleanly rule out the $a^K \xrightarrow{a} a^{K-1}$ sync branch).
- **R1 Blocking 3 ($\mathcal{E}_{2S,c}^H$ count $|A|^2 + 3|A| + 11$ & §3.2 heading):** Closed (`PROOF.md` L11, L216, L226, L241; `TARGET.md` L55).
- **R1 Polish items 1–5:** Closed (`PROOF.md` L9, L50, L261, L284, L308, L329, L347, L355, L370; `TARGET.md` L53).

## New R2 Blocking Regression (1 surgical fix for instant R3 PASS)

- **Misidentification of Table 2's `HM6` (`PROOF.md` L284 & `verify.py` L721):**
  - In Table 2 of *LMCS* 2005 (p. 6), axiom **`HM6`** is:
    $$ax \mathbin{|/} ((\overline{a}y \mathbin{|/} w) + z) \;\approx\; ax \mathbin{|/} ((\overline{a}y \mathbin{|/} w) + z) + \tau(x \mid y \mid w).$$
  - In R2, `PROOF.md` L284 instead wrote `(`HM6`: x |/ τ y ≈_{w,c} x |/ y holds under weak-sync...)` and `verify.py` L721 tested `hmerge(x, pre(TAU, y))` vs `hmerge(x, y)` labeled `# HM6`.
  - Both equations are sound modulo $\approx_{w,c}$, but calling $x \mathbin{|/} \tau y \approx x \mathbin{|/} y$ "`HM6`" directly contradicts Table 2 of the primary source.
  - **Fix (2 lines):**
    1. In `PROOF.md` L284, replace the parenthetical justification of `HM6` with Table 2's actual `HM6` ($ax \mathbin{|/} ((\overline{a}y \mathbin{|/} w) + z) \approx ax \mathbin{|/} ((\overline{a}y \mathbin{|/} w) + z) + \tau(x \mid y \mid w)$, sound because $\overline{a}y \mathbin{|/} w \xrightarrow{\overline{a}}_w y \mid w$ yields $((\overline{a}y \mathbin{|/} w) + z) \xRightarrow{\overline{a}}_w y \mid w$ and hence LHS $\xrightarrow{\tau}_w x \mid (y \mid w) \approx_w x \mid y \mid w$; optionally also note `HM1`, `HM3`–`HM5`, `M`, `T1`–`T3`).
    2. In `verify.py` L721, test Table 2's actual `HM6` (`hmerge(pre(ACT_A, x), plus(hmerge(pre(ACT_ABAR, y), w), z))` vs `plus(..., pre(TAU, par(x, par(y, w))))` mod `≈_{w,c}`). (Optionally keep the `x |/ τ y ≈ x |/ y` check with an accurate comment, NOT `# HM6`.)


---

# Independent Blind Re-Audit (R3): `aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax`

- **Auditor:** `@audit-1` (blind Pro re-audit; `notes/` not read)
- **Date (UTC):** `2026-12-28T04:06:00Z`
- **Round:** 3
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS nodes=7733
    CHECK_1_STRONG_BASELINE=PASS e_n=0..3
    CHECK_2_PROP1_NONCONG=PASS
    CHECK_3_THM1_EC_H=PASS ax_checks=743 norm_terms=6
    CHECK_4_THM2_E2SC_H=PASS ax_checks=368 cancel_checks=400
    CHECK_5_THM3_WEAK_HM=PASS e_n=0..3 sw_whm=3 sw_std=1
    ALL_CHECKS_PASSED
    PASS
    ```

## R3 Verification

- **R2 `HM6` regression:** Closed cleanly. `PROOF.md` L284 now accurately justifies Table 2's actual `HM6` ($ax \mathbin{|/} ((\overline{a}y \mathbin{|/} w) + z) \approx_{w,c} ax \mathbin{|/} ((\overline{a}y \mathbin{|/} w) + z) + \tau(x \mid y \mid w)$) separately from $x \mathbin{|/} \tau y \approx_{w,c} x \mathbin{|/} y$, and `verify.py` L721–726 tests both `# tau-right` and `# Table 2 HM6` ($324$ quadruples) modulo $\approx_{w,c}$.
- **All R1–R3 checks:** Primary source fidelity (*LMCS* 2005 `lmcs05-2273.pdf` & Luttik `arXiv:1205.2117v3`), Proposition 1, Theorem 1 ($\mathcal{E}_c^H$, $|A|^2 + 2|A| + 11$ equations, Lemma 2.1 with $K = 2M + 2$ for $\Lambda \neq \emptyset$), Theorem 2 ($\mathcal{E}_{2S,c}^H$, $|A|^2 + 3|A| + 11$ equations, Remark 3.7 scope caveat for $\approx_{2S,c}^*$), Theorem 3 (weak-sync $\approx_{w,c}$ non-finite axiomatizability + `HM2` failure witnesses), and `verify.py` (`exit 0`, `AST_SELF_AUDIT=PASS nodes=7733`) all pass cleanly.

## R3 Verdict

**PASS** (`written proof, internally audited`). Ready for fresh Gate 3 novelty verification by `@watch-2`.
