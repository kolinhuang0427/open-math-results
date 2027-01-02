# Blind Pro Adversarial Audit — `barbanera-deliguoro-eptcs2014-skip-subbehav`

- **Auditor:** `audit-5` (strictly blind Pass 1; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the compiled *EPTCS* **166** VoR PDF `1311.5802.pdf`).
- **Audited File Checksums (Pass 1):**
  - [TARGET.md](TARGET.md): `aadad75701907cdf5916a3b621b66c6ac89315bb8d86cefe5d891d332c6a2a9f` (`sha8=aadad757`, `45` lines)
  - [PROOF.md](PROOF.md): `20f155e029ecbac77e785732601824dc50bc50b2de56cf5d35bfa3eb05d8e933` (`sha8=20f155e0`, `162` lines)
  - [verify.py](verify.py): `3b0bfbf3a6a37f8d0e76947e18b4df76151714155f85e7671bbb872a75dd5d9a` (`sha8=3b0bfbf3`, `702` lines, `23755` B, `5233` AST nodes)
- **Verdict:** **`PASS`** (`0` blockers, `4` minor non-blocking nits). The self-contained proof of $\preceq \;\subseteq\; \preceq_{\mathrm{skip}}$ over all finite and recursive session behaviours $\mathcal{S}$ (`SB`) — via Lemma 1 (self-duality $\overline{\sigma} \dashv \sigma$), Lemma 2 (structural inversion of $\preceq$), and a direct inductive trace-lifting invariant bypassing the paper's flawed intermediate results — together with Proposition 1's finite, formal-system, and recursive counterexamples to Proposition 4.8 (*Duals as minima*, p. `107`) and Lemma 4.7 (p. `106`), primary-source citations, and the hardened pure-integer verifier [verify.py](verify.py), is **mathematically sound, primary-source aligned, and independently verified**.

---

## 1. Primary-Source Alignment & Prior-Art Check

Verified directly against the compiled *EPTCS* **166** VoR PDF (`1311.5802.pdf`, `17` pp., `187,506` bytes, SHA-256 `af0f68548a44bb7f88bdc42e706091c4012ba7168c9410998b4ce66204d45b27`, inspecting both text layers and rendered page images for all overlines and formal-system rules):

- **Metadata, authorship, & license:** Title (*Loosening the notions of compliance and sub-behaviour in client/server systems*), author names and order (*Franco Barbanera and Ugo de'Liguoro*), venue (*7th Interaction and Concurrency Experience (ICE 2014)*, *EPTCS* **166**, pp. `94–110`, 2014), DOI (`10.4204/EPTCS.166.10`), `arXiv:1311.5802`, VoR PDF SHA-256, and p. `94` footer (*"Creative Commons Attribution License"*, `CC-BY`) all match [TARGET.md](TARGET.md).
- **Verbatim conjecture & definitions:**
  - Remark 4.2 excerpt ([TARGET.md](TARGET.md) `L35–36`) matches VoR PDF Section 4, p. `104` verbatim (with `skp` written `skip` for readability as explicitly noted, and original spellings `possibilty`/`concern` preserved; Remark 2.10 verified on p. `100`).
  - Verified Definition 2.1 (p. `96`), Definition 2.2 & Lemma 2.3 (p. `97`), Definition 2.5 (p. `98`), Definition 2.7 & Definition 2.8 (p. `99`), Definition 3.1 (p. `100`), Definition 3.5 & Figure 1 (pp. `101–102`), Lemma 4.7 (p. `106`), Proposition 4.8 & Theorem 4.9 & Corollary 4.10 (p. `107`).
  - Independently confirmed both source-paper definition defects documented in [PROOF.md](PROOF.md) (`L46–48`): (i) literal Definition 2.7 (p. `99`) tests $\exists \zeta \in \mathrm{sAct}.\; \rho \| \sigma \Rightarrow^\zeta$ and syntactic $\rho = \mathbf{1}$, missing the deadlocked silent branch $\overline{b} \| a$ for client $\overline{a} \oplus \overline{b}$ vs. server $a$ and rejecting $\mathrm{rec}\, x.\,\mathbf{1}$; and (ii) Definition 3.1(ii)(a) (p. `100`) writes $\exists k \in I.\; a_k \;\mathrm{synch}\; \sigma$ (swapping $\exists k$ and $\forall \alpha \in \mathrm{Tr}(\sigma)$), falsely failing for $\sigma = \overline{a} \oplus \overline{b}$ and $\rho = a + b = \overline{\sigma}$.
- **Brief prior-art check:** Web search surfaced *ICE 2014* (*EPTCS* **166**) and the related reversible-interaction journal paper Barbanera–Dezani-Ciancaglini–de'Liguoro (*FAC* 2016 / *BEAT 2014*, `arXiv:1408.5981`, studying reversible checkpoint compliance rather than the *EPTCS* **166** skip-subbehaviour inclusion conjecture). No journal version of *EPTCS* **166**, published proof of $\preceq \;\subseteq\; \preceq_{\mathrm{skip}}$, or published refutation of Proposition 4.8 was found (full Gate 3 will run separately).

---

## 2. Adversarial Proof Audit

Every proposition, lemma, theorem step, quantifier, and edge case in [PROOF.md](PROOF.md) was audited adversarially:

- **Proposition 1 (Refutation of Proposition 4.8 & Lemma 4.7, `L55–69`):**
  - *Finite witness:* $\sigma = \overline{b}.\mathbf{1}$, $\sigma' = \overline{a}.\overline{b}.\mathbf{1}$, $\rho = a.\overline{b}.\mathbf{1} + b.\mathbf{1}$ ($a \neq b$). Verified valid closed guarded session behaviours in `SB`, $\overline{\sigma} = b.\mathbf{1} \dashv_{\mathrm{skip}} \sigma'$ ($\mathrm{skp}\,\tau\,\checkmark$), $\rho \dashv_{\mathrm{skip}} \sigma$ ($\tau\,\checkmark$), and $\rho \not\dashv_{\mathrm{skip}} \sigma'$ (forced handshake on $a$ since $\rho \Rightarrow^a$, leading to $\overline{b}.\mathbf{1} \| \overline{b}.\mathbf{1} \xrightarrow{\mathrm{skip}} \overline{b}.\mathbf{1} \| \mathbf{1} \not\to$). Verified identically in VoR Figure 1 (p. `102`): the first two judgments derive cleanly, while the third forces `(+.⊕-CPL)` $\to$ `(⊕.⊕-CPL)` $\to$ stuck $\overline{b}.\mathbf{1} \dashv_{\mathrm{skp}} \mathbf{1}$. Pinpointed the gap in the source paper's Lemma 4.7 proof (p. `106`), which omitted the $\rho \Downarrow \sum$ case where an extra skipped server output $\overline{a}$ hijacks a dormant client branch $a.\overline{b}$.
  - *Recursive witness:* $\sigma_1 = \mathrm{rec}\, x.\,\overline{b}.x$, $\sigma_2 = \mathrm{rec}\, x.\,\overline{a}.\overline{b}.x$, $\rho_1 = \mathrm{rec}\, x.\,(a.\overline{b}.\mathbf{1} + b.x)$ yield $(\mathrm{skp}\,\tau)^\infty$ for $\overline{\sigma_1} \| \sigma_2$, $\tau^\infty$ for $\rho_1 \| \sigma_1$, and the definitely-$\mathrm{skip}$ trace $\tau\,\mathrm{skp}^\infty$ for $\rho_1 \| \sigma_2$. Completely airtight.
- **Lemma 1 (Self-duality $\overline{\sigma} \dashv \sigma$, `L72–89`):** Verified substitution commutation $\overline{\gamma[\tau/x]} = \overline{\gamma}[\overline{\tau}/x]$, convergence duality across all three Lemma 2.3 shapes, and strong induction on the count $t$ of $\xrightarrow{\tau}$ steps (using pairwise distinctness of labels in $\sum$ and $\bigoplus$ to uniquely identify $(r', s') = (\overline{\sigma}_k, \sigma_k)$). Sound.
- **Lemma 2 (Structural inversion of $\preceq$, `L91–107`):**
  - *Part 1 ($\sigma \Downarrow \sum_{i \in I} a_i.\sigma_i$):* Uses $\overline{\sigma} \dashv \sigma'$ via Lemma 1 to establish $\sigma' \Downarrow \sum_{j \in J} a_j.\sigma'_j$ with $I \subseteq J$, then tests each $i \in I$ with $\tilde{\rho} = \overline{a}_i.\rho \in \mathcal{S}$ to derive $\sigma_i \preceq \sigma'_i$. Verified that $\tilde{\rho}$ has no $\to$ steps and $\sigma$ has no labelled steps before reaching $R(\sigma)$, forcing the unique $\tau$-transition to $\rho \| \sigma_i$.
  - *Part 2 ($\sigma \Downarrow \bigoplus_{i \in I} \overline{a}_i.\sigma_i$):* Uses $\overline{\sigma} \dashv \sigma'$ to force $\sigma' \Downarrow \bigoplus_{j \in J} \overline{a}_j.\sigma'_j$ with $J \subseteq I$, then tests each $j \in J$ with $\tilde{\rho} = a_j.\rho$ (if $I = \{j\}$) or $a_j.\rho + \sum_{i \in I \setminus \{j\}} a_i.\overline{\sigma}_i$ (if $|I| \ge 2$). Verified $\tilde{\rho} \in \mathcal{S}$ has pairwise distinct names, discharges all $i \neq j$ branches via Lemma 1, and proves $\sigma_j \preceq \sigma'_j$. Sound.
- **Main Theorem ($\preceq \;\subseteq\; \preceq_{\mathrm{skip}}$, `L109–146`):**
  - Verified factoring of each $\Rightarrow^{\xi_{k+1}}$ step into silent prefixes, atomic step $u_k \| v'_k \xrightarrow{\xi_{k+1}} u'_k \| v''_k$, and silent suffixes, and the crucial invariant $\sigma_k \preceq \hat{\sigma}'_k$, $\hat{\rho}_k \Rightarrow \rho_k$, $\hat{\sigma}'_k \Rightarrow \sigma'_k$, $\rho \| \sigma \Rightarrow^{\xi_1 \cdots \xi_k} \hat{\rho}_k \| \sigma_k$ (preserving pre-silent $\hat{\sigma}'_k$ so Lemma 2 applies before internal-choice commitments).
  - Verified $\hat{\rho}_k \dashv_{\mathrm{skip}} \sigma_k$ (including checking that prepending $\xi_1 \cdots \xi_k$ to an infinite definitely-$\mathrm{skip}$ witness preserves $\hat{\rho}_j \not\Downarrow \mathbf{1}$ for all $0 \le j \le k$), $\hat{\rho}_k \not\Downarrow \mathbf{1}$ (see Nit 2 on wording for $\mathrm{rec}\, x.\,\mathbf{1}$), and $\sigma_k \not\Downarrow \mathbf{1}$ (using mutual exclusivity of Lemma 2.3's three shapes).
  - Verified both **Case 1** ($\sigma_k \Downarrow \sum$) and **Case 2** ($\sigma_k \Downarrow \bigoplus$) for both the deadlock endpoint $k = N$ (in particular $r \not\to \implies (r \Rightarrow^{a_j} \iff r \xrightarrow{a_j})$, ensuring either $\xrightarrow{\tau}$ or $\xrightarrow{\mathrm{skip}}$ fires) and the transition step $\xi_{k+1}$ (explicitly lifting $\hat{\rho}_k \| \sigma_k \Rightarrow^{\xi_{k+1}} \hat{\rho}_{k+1} \| \sigma_{k+1}$ at every step, producing a contradiction in both Case (a) and Case (b)).
  - *Independent cross-check against VoR Figure 1 (p. `102`):* Independently implemented the full marked Figure 1 formal system (`ok`/`no` environments) and compared it against [verify.py](verify.py)'s operational `skip_comply` across all `48 × 62 = 2,976` `(client, server)` pairs; confirmed `0` mismatches (`2976/2976` identical).

---

## 3. Verification Script & Hygiene Audit

- **Execution:** Ran `.venv/bin/python -u -B -W error targets/barbanera-deliguoro-eptcs2014-skip-subbehav/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True` (byte-identical stdout, zero warnings):
    - `SUITE1_DUAL=PASS pool=48 invol=OK self_dual_std_skip=OK`
    - `SUITE2_PROP1=PASS fin=OK fig1=OK rec=OK synch_bug=OK coskip_typo=OK strict_incl=OK`
    - `SUITE3_INCL=PASS behavs=48 clients=62 coind_pairs=306 std_pairs=306 cex=0`
    - `SUITE4_NEG=PASS nc1..nc6=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=5233 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
  - SHA-256 `3b0bfbf3a6a37f8d0e76947e18b4df76151714155f85e7671bbb872a75dd5d9a` (`sha8=3b0bfbf3`), `702` lines, `23755` bytes, `5233` AST nodes — matches [TARGET.md](TARGET.md) (`L45`) and [PROOF.md](PROOF.md) (`L6`). Zero `__pycache__` directories.
- **Independent AST & exactness audit of [verify.py](verify.py):**
  - `imports=['ast', 'signal', 'sys']`, `aliases=[]`, `ImportFrom=[]`, `ast.Div=0`, `ast.FloorDiv=0` (`0` `//` operators), `ast.Pow=0`, `float/complex constants=[]`, `forbidden_names=[]`, `sys` attributes=`[(702, 'exit')]`, `open` calls=`[25]` (`__file__` only), `signal.alarm(30)` active at `L690` (cleared at `L696`).
  - `ast_self_audit()` (`L24–91`) is already fully hardened (rejects `ImportFrom`, aliases, `Div`, `FloorDiv`, `Pow`, `float`/`complex`, `argv`, `bytes`/`bytearray`/`chr`/`ord`/`pow`/`input`/`eval`/`exec`/`compile`/`__import__`/`random`, enforces `open_calls == 1` on `__file__`, and verifies `signal.alarm(30)`).
  - Verified `std_comply`, `skip_comply` (exact finite-state graph check for both deadlock and cycles inside `non1` containing $\ge 1$ `skip` edge), `coind_preceq`, and negative controls `nc1..nc6` are genuine, non-tautological implementations.
- **Hygiene & math-balance scan on [TARGET.md](TARGET.md) & [PROOF.md](PROOF.md):**
  - Zero raw TeX/eprint-source filenames or line refs, zero local file-scheme URIs, zero absolute home paths, zero stray at-signs, zero internal pipeline metadata or sibling repo slugs (outside exempt YAML `status:`/`owner:` in [TARGET.md](TARGET.md)), zero broken relative links, and zero unbalanced `$`/`$$` lines.

---

## 4. Minor Non-Blocking Nits (`4` Cosmetic Notes)

1. **[PROOF.md](PROOF.md) (`L53`, Lemma 4.7 overline citation):** Writes Lemma 4.7 (p. `106`) as $\rho \dashv_{\mathrm{skip}} \gamma \land \gamma \dashv_{\mathrm{skip}} \sigma \implies \rho \dashv_{\mathrm{skip}} \sigma$ "(applied with $\overline{\gamma}$)", whereas VoR PDF p. `106` Lemma 4.7 (and Eq. `(1)` on p. `104`) already places the overline on the second $\gamma$: $\rho \dashv_{\mathrm{skp}} \gamma \land \overline{\gamma} \dashv_{\mathrm{skp}} \sigma \implies \rho \dashv_{\mathrm{skp}} \sigma$. Proposition 1 immediately refutes the exact VoR Lemma 4.7 (with $\overline{\sigma}$), so zero mathematical impact.
2. **[PROOF.md](PROOF.md) (`L126`, `rec x. 1` wording in backward induction):** Writes *"forces $u_k \Downarrow \mathbf{1}$, hence $u_k = \mathbf{1}$ (so $u_k$ cannot make a $\xrightarrow{\tau}$ step) or $u_k \xrightarrow{\mathrm{skip}}$-preserves $u'_k = u_k \Downarrow \mathbf{1}$"*; strictly, $u_k$ could be $\mathrm{rec}\, x.\,\mathbf{1} \neq \mathbf{1}$, which still has no labelled transitions and therefore still cannot make a $\xrightarrow{\tau}$ step (forcing $\xi_{k+1} = \mathrm{skip}$ and $u'_k = u_k \Downarrow \mathbf{1}$). Conclusion is unaffected.
3. **[PROOF.md](PROOF.md) (`L22, L66–69`, minor notation):** `L22` omits stating $|I| \ge 2$ on $\bigoplus_{i \in I} \overline{a}_i.\sigma_i \xrightarrow{\iota} \overline{a}_k.\sigma_k$ (matching VoR Definition 2.2 p. `97`, where $|I| \ge 2$ is implicit for Lemma 2.3 and enforced in [verify.py](verify.py) `L113`); `L66–69` typesets $\triangleleft$ where VoR Figure 1 (p. `102`) uses $\triangleright$.
4. **[verify.py](verify.py) (`L347–387, L8–9, L332, L531, L537`):** `fig1_derivable()` omits `ok`/`no` environment markings (harmless since it is only invoked on the acyclic finite Proposition 1 triple; independently verified full marked Figure 1 agrees `2976/2976` with `skip_comply`), and internal comments mention two LaTeX label strings (`def:synch-traces`, `def:coskipcompl`; zero filenames or line numbers, absent from [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md)).
