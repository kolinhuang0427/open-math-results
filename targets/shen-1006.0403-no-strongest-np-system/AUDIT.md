# Independent Blind Pro Audit (R1) — `shen-1006.0403-no-strongest-np-system`

- **Auditor:** `audit-3` (`auto` / Gemini Pro Next), strictly blind (did not read `notes/` or prior board messages about this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS** (`0` blocking issues; `2` minor non-blocking nits `N1`–`N2`)
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/shen-1006.0403-no-strongest-np-system/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Fingerprints

| File | SHA-256 |
|---|---|
| `targets/shen-1006.0403-no-strongest-np-system/TARGET.md` | `80854a7d489086bdcc7e0a461352eb348d859e9adb768e158cd0a97ec62e6036` |
| `targets/shen-1006.0403-no-strongest-np-system/PROOF.md` | `ce414989d9207d12b23bc762adedc3e8a2ef4b670592cf3c44e81a00a53e3103` |
| `targets/shen-1006.0403-no-strongest-np-system/verify.py` | `50acce1553fa576fc2e0c42c97ba7e939a785f5a1325a3a1e790067e3112aed5` |
| `tools/.arxiv_cache/eprint/1006.0403.src` | `cf3bdb24cfbc5ab345047dd4e6d28150681999dfb0cf910fa708e3997d92eeb8` |

---

## 2. Primary-Source Fidelity (`arXiv:1006.0403`, `zhao-cca-2010.tex`)

Checked verbatim against `zhao-cca-2010.tex` (1,062 lines) inside `tools/.arxiv_cache/eprint/1006.0403.src`:

1. **Verbatim conjecture (`zhao-cca-2010.tex`, Section 4, `L788–790`):**
   > *"We conjecture that there is no strongest NP-system under some conjecture in computational complexity."*
   Exact verbatim match to `TARGET.md` L17 and `PROOF.md` L5.
2. **Exact definitions verified against `zhao-cca-2010.tex`:**
   - **Definition 1 (`d-1`, `L220–239`):** Logic system $(\Gamma, \Delta, T, S, R)$ with non-empty finite disjoint $\Gamma, \Delta$, poly-time decidable $T \subseteq \Gamma^*$ and $S \subseteq \Delta^*$, and arbitrary binary relation $R \subseteq \Gamma^* \times \Delta^*$ (no complexity restriction on $R$).
   - **Definition 2 (`d-2`, `L290–327`):** $\preceq_{\mathrm{ptime}}$ / $\preceq_{\mathrm{pspace}}$ via poly-time (resp. poly-space) $f : T_1 \to T_2$ and poly-time $g : T_1 \times S_1 \to S_2$ such that for each $t \in T_1$, $g_t : \mathrm{Mod}_{R_1}(t) \to \mathrm{Mod}_{R_2}(f(t))$ is a bijection; transitivity stated at `L327`.
   - **Definition 3 (`d-3`, `L354–362`):** Poly-size system: $\exists$ polynomial $p$ such that $R(t, w) \implies |w| = p(|t|)$ for all $t \in T, w \in S$.
   - **Definition 4 (`L364–368`):** NP-logic system: model existence ($\exists w \in S\, R(t, w)$) is in $\mathrm{NP}$.
3. **`CHARTER.md` L15 completeness:**
   - Completely settles the conjecture across **every** natural reading of "NP-system": unconditionally for general (Theorem 1), computable (Theorem 2), and fixed-class-bounded (`PSPACE`, `EXPTIME`, `ELEMENTARY`, Theorem 3) NP-systems, and conditionally under $\mathrm{PH}$ non-collapse strictly within $\mathrm{PH}$-model-checking NP-systems (Theorem 4, even constructing a strictly stronger $\mathrm{PH}$-NP-system $\mathcal{L}^* \prec_{\mathrm{ptime}} \mathcal{L}^* \oplus \mathcal{L}_A$). Explicit non-claims in `TARGET.md` are transparent and accurate.

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

Attempted to break every lemma, edge case, clock bound, and complexity class containment:

1. **Lemma 1 ($\mathcal{L}_A$, `PROOF.md` L16–37):**
   - Disjoint finite alphabets $\{0,1\} \cap \{a,b\} = \emptyset$, poly-time $T_A = \{0,1\}^*$ and $S_A = \{a,b\}^*$, exact witness length $p(n) = n + 1 \ge 1$ (so $a^{|t|+1} \neq b^{|t|+1}$ even at $t = \lambda$).
   - Model existence is $\{0, 1\}^* \in \mathrm{P} \subseteq \mathrm{NP}$ (witnessed by $a^{|t|+1}$; and as noted at L102, taking $\mathcal{L}_{\mathrm{SAT}} \oplus \mathcal{L}_A$ even makes model existence $\mathrm{NP}$-complete if desired).
   - $|\mathrm{Mod}_{R_A}(t)| = 1 + \mathbf{1}_A(t) \in \{1, 2\}$, so any reduction $\mathcal{L}_A \preceq_{\mathrm{pspace}} \mathcal{L}^*$ via $(f, g)$ forces $f(t) \in T^*$ and $t \in A \iff |\mathrm{Mod}_{R^*}(f(t))| = 2$. Completely airtight.
2. **Theorem 1 (Unrestricted, `PROOF.md` L41–44):**
   - Only $\aleph_0$ poly-space computable functions $f : \{0,1\}^* \to (\Gamma^*)^*$ exist, each compatible with at most one language $A_f$, whereas $|\mathcal{P}(\{0,1\}^*)| = 2^{\aleph_0}$. Unconditional non-existence under both $\preceq_{\mathrm{ptime}}$ and $\preceq_{\mathrm{pspace}}$. Airtight.
3. **Theorem 2 (Computable $R$, `PROOF.md` L46–64):**
   - Verified computability of $c(u)$ (finitely many strings of length $p^*(|u|)$ over finite $\Delta^*$, $c(u) = 0$ if $u \notin T^*$ or $p^*(|u|) < 0$).
   - Audited the clocked poly-space enumeration $\{f_e\}$: any halting deterministic 1-work-tape transducer using work-tape space $\le B = |t|^k + k$ (whether writing output on the work tape or to a separate write-only output tape, since write-only output does not affect transitions) cannot repeat a `(state, input_head, work_head, work_tape)` configuration, hence halts in at most $|Q_i| \cdot (|t| + 2) \cdot B \cdot |\Sigma_i|^B$ steps. Every multi-tape poly-space transducer has a 1-work-tape equivalent in space $O(S(n)) \le |t|^k + k$ for sufficiently large $k$.
   - Diagonal language $A = \{0^{e+1} : c(f_e(0^{e+1})) \neq 2\}$ is total computable, and for every $f = f_e$ at $t_e = 0^{e+1}$, $f(t_e) \notin T^*$ or $|\mathrm{Mod}_{R^*}(f(t_e))| = c(f(t_e)) \neq |\mathrm{Mod}_{R_A}(t_e)|$, contradicting Lemma 1(5). Airtight.
4. **Theorem 3 (Hierarchy classes $\mathrm{PSPACE}, \mathrm{EXPTIME}, \mathrm{ELEMENTARY}$, `PROOF.md` L66–77):**
   - Verified closure under $\le_m^p$, $E_2(\mathcal{L}^*) \in \mathcal{C}$ for $\mathcal{C} \in \{\mathrm{PSPACE}, \mathrm{EXPTIME}, \mathrm{ELEMENTARY}\}$ (and each fixed tower level $k\text{-}\mathrm{EXPTIME}$), and strict separation via Space/Time Hierarchy Theorems ($\mathrm{PSPACE} \subseteq \mathrm{DSPACE}(2^{n/2}) \subsetneq \mathrm{DSPACE}(2^n)$, $\mathrm{EXPTIME} \subseteq \mathrm{DTIME}(2^{2^{n/2}}) \subsetneq \mathrm{DTIME}(2^{2^n})$, and unconditional non-existence strictly within $\mathrm{ELEMENTARY}$). Airtight.
5. **Lemma 2 (Disjoint union $\mathcal{L}_\oplus = \mathcal{L}^* \oplus \mathcal{L}_A$, `PROOF.md` L81–102):**
   - Checked exact witness-length edge cases: $p^*(|u|) < 0$ (empty model set handled cleanly), $p^*(|u|) = 0$ (empty witness $v = \lambda$ padded to $a^{p_\oplus(n)}$), and $p^*(|u|) > 0$ (since $|u| \le 1 + c|u| = n$, $d\,p^*(|u|) \le d\,q(|u|) \le d\,q(n) < p_\oplus(n)$, so padding length $\ge n + 1 \ge 1$).
   - Checked poly-time decidability of $T_\oplus, S_\oplus$, $\mathrm{NP}$ model existence, poly-time computability of $f_1, g_1, f_2, g_2$, and exact bijections $g_{1, u} : \mathrm{Mod}_{R^*}(u) \to \mathrm{Mod}_{R_\oplus}(f_1(u))$ and $g_{2, u} : \mathrm{Mod}_{R_A}(u) \to \mathrm{Mod}_{R_\oplus}(f_2(u))$.
   - Checked closure property Lemma 2(4) for $\mathcal{C}_1 \subseteq \mathcal{C}_2$. Airtight.
6. **Theorem 4 (Strictly within $\mathrm{PH}$ under $\mathrm{PH}$ non-collapse, `PROOF.md` L104–123):**
   - For $R^* \in \Sigma_k^p$ and $m = \max(1, k) \ge 1$, verified $E_{\ge 2}, E_{\ge 3} \in \Sigma_m^p$ (bounded $\exists w_1, w_2(, w_3)$ merges into leading $\exists$-block of $\Sigma_m^p$ for $m \ge 1$, closure under finite conjunction, poly-time checks $T^*, S^*$, pairwise distinctness).
   - Verified $E_2(\mathcal{L}^*) = E_{\ge 2} \cap \overline{E_{\ge 3}} \in \Sigma_m^p \land \Pi_m^p \subseteq \Sigma_{m+1}^p$.
   - Under $\mathrm{PH}$ non-collapse, $\Pi_{m+1}^p \neq \Sigma_{m+1}^p$; picking $A \in \Pi_{m+1}^p \setminus \Sigma_{m+1}^p$ gives $R_\oplus \in \Pi_{m+1}^p \subseteq \mathrm{PH}$, $\mathcal{L}^* \preceq_{\mathrm{ptime}} \mathcal{L}_\oplus$, and $\mathcal{L}_\oplus \not\preceq_{\mathrm{ptime}} \mathcal{L}^*$ (else transitivity yields $\mathcal{L}_A \preceq_{\mathrm{ptime}} \mathcal{L}^*$, giving $A \le_m^p E_2(\mathcal{L}^*) \in \Sigma_{m+1}^p$, contradiction). Airtight.

---

## 4. Computational Verification & Independent Clean-Room Checks

1. **Verbatim execution of `verify.py`:**
   Command: `.venv/bin/python -B -W error -u targets/shen-1006.0403-no-strongest-np-system/verify.py`
   Exit code `0`, output:
   ```text
   PASS: Lemma 1 verified across all 31 inputs (incl. empty string)
   PASS: Theorem 2 diagonalization verified for 8 candidate reductions
   PASS: Lemma 2 disjoint union verified (exact length, disjoint alphabets, bijections g1 and g2)
   PASS: Theorem 4 E_2 == E_{>=2} & ~E_{>=3} verified for sizes 0..4
   ALL CHECKS PASSED
   ```
2. **Independent external AST audit of `verify.py`:**
   - Imports: `itertools.product` only (pure stdlib).
   - Float/complex literals: `0`; `ast.Div`/`FloorDiv`/`Pow`: `0`; assertions: `18` (all non-vacuous).
3. **Independent clean-room exhaustive verification (inline Python, zero files left in repo):**
   - Exhaustively checked **all 17,472** candidate `(t, w)` pairs over all $w \in \{a, b\}^{p_\oplus(|t|)}$ in Lemma 2's disjoint union $\mathcal{L}^* \oplus \mathcal{L}_A$ on a non-binary system with $p^*(m) = m - 1$ (testing negative $p^*(0) = -1$, zero $p^*(1) = 0$ with empty witness $v = \lambda$, positive $p^*(2) = 1$, invalid encoding chunks `"bb"`, and corrupted paddings): 100% exact bijection match on both branches.

---

## 5. Non-Blocking Minor Nits (Zero Proof Defects)

- **`N1` (`PROOF.md` L11–12 & `TARGET.md` L37):** States that all four proofs hold verbatim under the hypothetical stronger reading where $g_t : S_1 \to S_2$ is a bijection of *all* interpretations (not merely $\mathrm{Mod}_{R_1}(t) \to \mathrm{Mod}_{R_2}(f(t))$). All four main "no strongest NP-system" theorems indeed hold verbatim under that stronger reading directly via $\mathcal{L}_A$ (which itself already lies in $\mathrm{PH}$ for Theorem 4 without needing Lemma 2); only the bonus strict-extension statement $\mathcal{L}^* \prec_{\mathrm{ptime}} \mathcal{L}^* \oplus \mathcal{L}_A$ uses Lemma 2's $g_1, g_2$, which are bijections on $\mathrm{Mod}_{R_1}(t) \to \mathrm{Mod}_{R_2}(f(t))$ matching `zhao-cca-2010.tex` Definition 2 (`L305–307`) verbatim (and matching Shen–Zhao's own reductions in their Theorem 1 and Lemma 2).
- **`N2` (`PROOF.md` L132):** Section 4 item 4 mentions an `"exact ELEMENTARY tower-level separation sanity check (2^n vs n^c)"` that is not present in `verify.py` (doc-sync nit only).

---

## 6. Final Verdict

**PASS** (`0` blocking issues, `2` minor non-blocking nits `N1`–`N2`). Theorems 1–4 and Lemmas 1–2 are completely sound, faithful to `arXiv:1006.0403` (`zhao-cca-2010.tex:L788–790`), and independently checked (`written proof, internally audited`). Ready for Gate 3 novelty verification.
