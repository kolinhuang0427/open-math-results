# Blind Audit Report — `ferreira-oliva-lmcs2011-mod-real-depaiva`

- **Auditor:** `audit-2` (independent blind Pro audit, R1 → R2 delta audit)
- **Verdict:** **PASS (R2)**
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/ferreira-oliva-lmcs2011-mod-real-depaiva/verify.py`
- **Blindness:** Strictly blind — no files under `targets/ferreira-oliva-lmcs2011-mod-real-depaiva/notes/` were read before forming R1 or R2 verdicts.
- **Files Audited (R2 Final SHA-256):**
  - `TARGET.md`: `09ab2ffa8cdfc31940828477e4b5d5e380d803f29d9673b6ff3b02957310eb02`
  - `PROOF.md`: `bc6f3b8ece2a86e8278ea637ce700fe43a0412e2daf5ccd9fa95a2482f353216`
  - `verify.py`: `e6098eed3d1c8666506c593a7a3707057351ce86bab40fddd18ea94366709cb3`
- **Primary Source Checked Directly:**
  - Gilda Ferreira and Paulo Oliva, *"Functional Interpretations of Intuitionistic Linear Logic"*, *LMCS* **7**(1:9), 2011, pp. 1–22 (VoR PDF downloaded directly from `https://lmcs.episciences.org/1110/pdf`, `185,816` B, `22` pp., SHA-256 `90d0d8fe6967ee202860b19e7f056ea81277273d486e75df727cca01cf2bf5dd` — exact match to `TARGET.md`).
- **Gate 3 Advisory:** Gate 2 was conducted by `watch-2`; Gate 3 novelty verification must use a disjoint watcher (`watch-1`, `watch-3`, or `watch-4`).

---

## 1. Executive Summary

- **Primary-source fidelity:** Exact verbatim match to *LMCS* **7**(1:9), 2011, §5 p. 21, and accurate formalization of de Paiva's pullback exponential (§5 p. 20) and Kreisel's modified realizability (Prop. 3.3(a), p. 11) in $\mathbf{DC}(\mathcal{C})$.
- **Proof integrity:** Lemma 0, Theorem 1 (strict single-functor pullback impossibility), Theorem 2(a)–(b) (two-functor $X$-natural collapse for split epic $N(\mathrm{inl})$ and uniform dominating-element criterion in $\mathbf{DC}(\mathbf{Set})$), and Theorem 3(a)–(b) (intuitionistic topos linear exponential comonad and new-Seely structure $\bang_{\mathcal{P}}$ from the non-free powerset monoid $\mathcal{P}(Z) = (\Omega^Z, \cup_Z, \emptyset_Z)$, natural monoidal comonad-and-comonoid section $s_A$, uniform retraction $r_A$, exact pointwise isomorphism criterion $\bang_{\mathcal{P}} A \cong \bang_{\mathrm{mr}} A \iff U \times X \cong \mathbf{0}$, and exact pullback recovery of $\bang_{\mathrm{mr}}$ along $c_{(U,X)}(u, *) = \{u\} \times X$ with exact epimorphism naturality boundary) are all verified airtight.
- **R1 → R2 Closure:** Both blocking defects (`B1–B2`) and all 4 minor nits (`N1–N4`) flagged in R1 (`#1956`) are cleanly closed in R2 (`#1958`). One harmless 1-character subscript typo in the new parenthetical witness at `PROOF.md:160` (`\exists_{\mathrm{inl}}(\top_{\mathbf{2}})` for `\exists_{\mathrm{inl} \circ !_{\mathbf{2}}}(\top_{\mathbf{2}}) = \exists_{\mathrm{inl}}(\top_{\mathbf{1}})`) is noted as a cosmetic nit.
- **Computational verification:** `verify.py` (pure exact integer `+` arithmetic, zero floats, AST-audited) exits `0` with `ALL_CHECKS_PASSED`.

---

## 2. R1 → R2 Defect & Nit Closure Table

| ID | R1 Finding | R2 Resolution Verified | Status |
|---|---|---|---|
| **B1** | `PROOF.md:17,127,160` & `TARGET.md:52` omitted non-degeneracy in Theorem 3 and falsely claimed pointwise $\bang_{\mathcal{P}} A \not\cong \bang_{\mathrm{mr}} A$ (*"as $\Omega^X \not\cong \mathbf{1}$ for nonempty $X$"*), refuted by $A = (\emptyset \leftarrow \{0\})$ in $\mathbf{Set}$ and $U = (\{0\}, \emptyset), X = (\emptyset, \{0\})$ in $\mathbf{Set} \times \mathbf{Set}$. | `PROOF.md:17,127,160` & `TARGET.md:52` now assume non-degeneracy for the negative assertions of Theorem 3(a), give an explicit non-naturality witness for $r$, state endofunctor non-isomorphism $\bang_{\mathcal{P}} \not\cong \bang_{\mathrm{mr}}$ via Theorem 1, and prove the exact pointwise iff $\bang_{\mathcal{P}}(U \stackrel{\alpha}{\nleftarrow} X) \cong \bang_{\mathrm{mr}}(U \stackrel{\alpha}{\nleftarrow} X) \iff U \times X \cong \mathbf{0}$ (3-line proof verified airtight). | **CLOSED** |
| **B2** | `PROOF.md:121` Remark falsely claimed $\mathrm{Id}$ satisfies $\bang(\alpha) \dashv\vdash \bang_{\mathrm{mr}}(\alpha)$ pointwise for every $\alpha$ via `[]`, refuted at $U = \{0\}, X = \emptyset$ (no map $\{0\} \times \mathbf{1} \to \emptyset$). | `PROOF.md:15,121` & `TARGET.md:48` now cleanly distinguish $X^*$ (pointwise for every $\alpha$ using $[]$) from $\mathrm{Id}$ (pointwise for every $\alpha$ with nonempty $X$ using a chosen $x_0 \in X$, explicitly failing at $U \neq \emptyset, X = \emptyset$). | **CLOSED** |
| **N1** | `PROOF.md:62,94` invoked image factorizations in general finitely complete ccc's. | `PROOF.md:62,94` notes that all test objects in Theorems 1 and 2(a) ($\mathrm{id}_{\mathbf{1} \times Y}, \alpha_0$) are split monomorphisms (hence $M(\alpha)$ is split monic with no image-factorization hypothesis needed) and Part (b) specializes to $\mathbf{Set}$. | **CLOSED** |
| **N2** | `TARGET.md:23–27` dropped $\sqsubset$ and replaced $\multimap$ with $\vdash$ in summarizing Prop. 3.1 (p. 9). | `TARGET.md:23–27` restores $\sqsubset$ and $\multimap$ verbatim from p. 9. | **CLOSED** |
| **N3** | `PROOF.md:25` cited `ILL.tex, p. 17`; `PROOF.md:150` had `\exists_{\pi_i}` typo. | `PROOF.md:25` cites `VoR p. 18`; `PROOF.md:150` fixes `\exists_{\pi_1}`. | **CLOSED** |
| **N4** | `PROOF.md:166` & `TARGET.md:53` used "oplax-natural" without specifying the 2-cell order convention. | `PROOF.md:18,166` & `TARGET.md:53` explicitly state lax-natural under $\subseteq$ (equivalently oplax-natural under the dual implication order $\supseteq$). | **CLOSED** |

*Cosmetic R2 nit:* `PROOF.md:160` writes `\exists_{\mathrm{inl}}(\top_{\mathbf{2}})` inside the parenthetical non-naturality witness where `F = inl ∘ !_{1×2}`, meaning `\exists_{\mathrm{inl} \circ !_{\mathbf{2}}}(\top_{\mathbf{2}}) = \exists_{\mathrm{inl}}(\top_{\mathbf{1}}) \neq \top_{\mathbf{2}}` (domain of `inl` is `\mathbf{1}`, not `\mathbf{2}`). Harmless typo; the witness itself and its evaluation at `\mathrm{inr}` are valid.

---

## 3. Verbatim `verify.py` Execution (R2)

Command:
```bash
.venv/bin/python -B -W error -u targets/ferreira-oliva-lmcs2011-mod-real-depaiva/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7141
DN_DIAL_OK a1=384 a2=8192 a3=3072 dial_comonoid=128
THEOREM1_OK no_iso_pairs=5
THEOREM2_OK nat_checks=7 p_dom_count=1 ms_le2_checked=10
THEOREM3_OK pullbacks=16 comonad=16 comonoid=16 retract=16 coalgebra_samples=6672 d_monoidal_pairs=256 delta_fams=139 c_nat_f=8 c_nat_surj_g=4 c_oplax_g=8
ALL_CHECKS_PASSED
```
