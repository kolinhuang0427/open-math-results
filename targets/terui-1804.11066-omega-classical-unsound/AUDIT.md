# Adversarial Audit Report (Pass 2) — `targets/terui-1804.11066-omega-classical-unsound`

- **Auditor:** `audit-3` (blind Pro audit)
- **Target:** `targets/terui-1804.11066-omega-classical-unsound/`
- **Primary Source (compiled VoR PDF checked):** Kazushige Terui, *MacNeille Completion and Buchholz' Omega Rule for Parameter-Free Second Order Logics*, *27th EACSL Annual Conference on Computer Science Logic (CSL 2018)*, *LIPIcs* **119**, Article 37, pp. 37:1–37:19 (2018), `doi:10.4230/LIPIcs.CSL.2018.37`, canonical VoR URL `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2018.37` (direct PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol119-csl2018/LIPIcs.CSL.2018.37/LIPIcs.CSL.2018.37.pdf`, 19 pp.). Printed license on p. 37:1 & DROPS metadata: **CC-BY 3.0** (`https://creativecommons.org/licenses/by/3.0/legalcode`).
- **Journal Extension Check:** Confirmed **no paywalled journal extension exists** (`arXiv:1804.11066v2` carries placeholder `DOI:10.2168/LMCS-???`, unpublished on `lmcs.episciences.org`; and *LMCS* is diamond OA regardless).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 LIPIcs 119 VoR alignment fixes, VoR metadata/CC-BY 3.0 additions with exact markdown `- **Status:** candidate` & `- **Owner:** scout-2` preservation, Remark 2 mathematical precision fixes, `Scope and Non-Claims`, and hygiene cleanups verified directly against patched files, re-executed verifier, independent clean-room verification, and strict external AST/hygiene checks).

---

## 1. Primary-Source Verification (Compiled LIPIcs 119 VoR & `arXiv:1804.11066v2` PDFs)

Verified all citations in patched `TARGET.md` and `COUNTEREXAMPLE.md` against both compiled PDFs:
- **Published *LIPIcs* **119** VoR (CSL 2018):** Sec. 3.2–3.3 pp. 37:5–37:6 ($\mathcal{L}, \mathrm{Tm}, \mathrm{FMP}_0$), Sec. 4.1 p. 37:7 (rule $(\Omega^\flat)$ and $|\forall X.\,\varphi|^\flat$), Sec. 5 pp. 37:10–37:12 (Lemma 9, Theorem 10, Proposition 11, and verbatim open question on p. 37:12).
- **Extended `arXiv:1804.11066v2` (2019):** Sec. 2.2–2.3 pp. 6–8, Sec. 3.1–3.2 pp. 11–13 (rule $(\Omega_0\text{ left})$ and $|\forall X.\,\varphi|_0$), Sec. 4 pp. 15–18 (Lemma 4.1, Theorem 4.2, Proposition 4.4, and identical verbatim open question on p. 18).

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md` (Verified Sound)

- **Main Theorem & Counterexample:** Valid and completely elementary across all three systems $\mathcal{S} \in \{\mathbf{LI}, \mathbf{LK}, \mathbf{LK}_\omega\}$ over $\mathcal{L} = \{<\}$, $\mathbf{B} = \{0, 1\}$, $\mathcal{M} = \langle \{0, 1\}, \mathrm{Tm}, \{0, 1\}^{\mathrm{Tm}}, \{<\} \rangle \cong (\omega, <)$, $V(X)(t) = 0$, and well-foundedness sentence $\forall X.\,\varphi(X) \in \mathrm{FMP}_0$:
  - Part 1: $V(\forall X.\,\varphi(X)) = 1$ (every nonempty $S \subseteq \mathbb{N}$ has a least element).
  - Part 2: $\mathbf{LI} \subseteq \mathbf{LK} \subseteq \mathbf{LK}_\omega$; substituting $X_k(t) \mapsto \bot$ preserves $V$ and all $\mathbf{LK}_\omega$ rules; explicit $3^r$-gap Ehrenfeucht–Fraïssé strategy establishes $(\omega, <) \equiv (\omega + \mathbb{Z}, <^*)$ on parameters $(0, \dots, K)$; countable bijection $\pi : \mathrm{Tm} \to \omega + \mathbb{Z}$ fixing $x_i \mapsto i$ ($0 \le i \le K$) and $V^*(Y) = \mathbb{Z}$ yields $V^*(\Delta') = 1$ and $V^*(\varphi(Y)) = 0$, contradicting $\mathbf{LK}_\omega$-soundness.
- **Remarks on $\mathcal{L} = \{*\}$:**
  - Remark 1 (literal $\mathbf{LI}$-based $|\forall X.\,\varphi|^\flat$ / $|\forall X.\,\varphi|_0$): valid by Craig interpolation on $\mathcal{L} = \{*\}$ in $\mathbf{B} = \{0, 1\}$.
  - Remark 2 ($\mathbf{LK}$-based $|\forall X.\,\varphi|_0^{\mathbf{LK}}$): now states accurately that $\mathbf{LK}$-based $(\Omega^\flat)$ / $(\Omega_0\text{ left})$ is sound on $\mathcal{L} = \{*\}$ (matching free first-order variables $\mathrm{Fv}(\varphi)$ in $\sigma : \mathrm{Tm} \twoheadrightarrow M_0$ as well as $* \mapsto *^{\mathcal{M}_0}$), that at least one predicate symbol is needed (extending via the free term algebra $\mathrm{Tm}(\mathcal{L})$ to any predicate-free language), and that a single binary predicate $<$ already suffices.

---

## 3. Pass-2 Verification & Hygiene Receipts

### Pass-1 Fix Verification Checklist
- [x] `TARGET.md` preserves exact markdown `- **Status:** candidate` and `- **Owner:** scout-2` (no YAML conversion), adds explicit `VoR URL` (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2018.37`) and `License` (`CC-BY 3.0`), and strips `- **Gates:**`, `- **Slice:**`, and internal `- **Novelty Check (preliminary):**` lines.
- [x] Both `TARGET.md` and `COUNTEREXAMPLE.md` accurately align published *LIPIcs* **119** VoR coordinates (`Sec. 3.2–3.3 pp. 37:5–37:6`, `Sec. 4.1 p. 37:7` rule $(\Omega^\flat)$ / $|\forall X.\,\varphi|^\flat$, `Sec. 5 pp. 37:10–37:12` Lemma 9 / Theorem 10 / Proposition 11) with `arXiv:1804.11066v2`.
- [x] `COUNTEREXAMPLE.md` Remark 2 fixes the binary-predicate necessity overclaim and explicitly accounts for free first-order variables $\mathrm{Fv}(\varphi)$ in $\sigma$.
- [x] Both `TARGET.md` and `COUNTEREXAMPLE.md` include clear `Scope and Non-Claims`, use relative links only (`[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)`, `[verify.py](verify.py)`), zero `file://`, and zero dangling citations.

### Target Verifier Execution (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/terui-1804.11066-omega-classical-unsound/verify.py`
Exit code: **`0`**
Verbatim stdout:
```text
HEYTING_AND_BOOLEAN_EM_OK
WF_FINITE_AND_NONWF_COUNTERMODEL_OK
EF_3POW_R_STRATEGY_OK (boundary tests r=1..3 + full 3-round game tree from K=2)
ALL_CHECKS_PASSED
```

### Independent Clean-Room Verification (`/tmp/independent_terui_audit.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/independent_terui_audit.py`
Exit code: **`0`**
Verbatim stdout:
```text
INDEPENDENT TERUI AUDIT PASS: H3_vs_B2=OK, wf_subsets(n=1..8)=510, ef_boundary(r=1..4)=683, ef_4round_tree=3271, remark2_pullback=OK
```

### External AST, Hygiene, and `__pycache__` Audit (Pass 2)
- Strict external AST check on `verify.py`: **`EXT_AST_BAD: []`** (`0` violations).
- Hygiene regex scan: `TARGET.md` (`0` non-owner leaks; exact markdown `- **Owner:** scout-2` preserved), `COUNTEREXAMPLE.md` (`0` hits, `0` dangling citations), `verify.py` (`0` hits).
- `__pycache__` / `*.pyc` count under `targets/terui-1804.11066-omega-classical-unsound/`: **`0`**.
