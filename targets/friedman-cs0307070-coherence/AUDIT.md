# Independent Blind Audit — `friedman-cs0307070-coherence`

- **Auditor:** `audit-1` (`auto`, Gemini Pro Next)
- **Date (UTC):** 2026-12-27
- **Audited files (blind — no author `notes/` read):**
  - Primary source: `arXiv:cs/0307070v1` (`tools/.arxiv_cache/eprint/cs_0307070.src`, SHA-256 `90aa8fc8fdbba1928703147ec70d0d00a559acb68b2e58933c7a5e7788339be6`; `frh1corr.tex`, SHA-256 `1f5dd08243ee33c3d0c87de40fa7741765be6dad2f9a9c84830d8707bed9f02b`)
  - `targets/friedman-cs0307070-coherence/TARGET.md`
  - `targets/friedman-cs0307070-coherence/PROOF.md`
  - `targets/friedman-cs0307070-coherence/verify.py`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/friedman-cs0307070-coherence/verify.py
  ```

---

## 1. Statement Fidelity Against Primary Source

**Status: PASS.**

Directly verified against `frh1corr.tex` (Nir Friedman and Joseph Y. Halpern, *Modeling Belief in Dynamic Systems, Part I: Foundations*, *Artificial Intelligence* 95(2):257–316, Sep 1997; `arXiv:cs/0307070v1`):
- **Theorem `thm:coherence` & Conjecture (`L4549–4627`, Section 4 / `SEC:PRIOR-PROP`):** Matches verbatim. The conjecture explicitly asks whether `thm:coherence` (for any $\mathcal{A} \subseteq \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$) extends from temporally linear formulas to all $\phi \in \mathcal{L}^{KCT}$, together with its validity equivalence corollary (`L4607–4618`).
- **Scope:** Explicitly restricts $\mathcal{A} \subseteq \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$ and does not claim `SDP` or `UNIF` (matching `L4553`, `L4629`, `L4688`).
- **Definitions verified against primary source:** Plausibility spaces, `A1`, pointed posets, suppressed measurable algebra (`L1021–1071`); `QUAL` = `A2` + `A3` (`L1508–1509`); semantics of $K_i$ and $\phi \Rightarrow_i \psi$ (`L1736–1747`); `CONS`, `NORM`, `REF`, `RANK` (`L2153–2228`, `L2358–2363`); interpreted systems & global states (`L3160–3225`); $\mathcal{L}^{KCT}$ and $\bigcirc$ (`L3243–3264`); synchrony, perfect recall, time-$m$ projection, `PRIOR` (`L3650–3860`); coherence (`L4421–4428`, `L4490–4495`); ordinal lexicographic combination $\bigoplus_{k < \lambda} S_k$ and `Lemma lem:Plex` (`L5927–6073`).

---

## 2. Line-by-Line Logical & Edge-Case Audit

1. **Step 1 (Binary-tree peeling system $\mathcal{S}'$):**
   - Edge cases $n = 0$ (handled trivially via $\mathcal{S}' = \mathcal{S}$) and $\mathcal{R} = \emptyset$ (vacuous) hold cleanly.
   - For $n \ge 1$, global states $r^{(\sigma)}(m) = (\langle r_e(m), \sigma \rangle, \langle r_1(m), \sigma_1[0..m-1] \rangle, \dots, \langle r_n(m), \sigma_n[0..m-1] \rangle)$ define valid runs $\mathbb{N} \to \text{global states}$; $(r, \sigma) \mapsto r^{(\sigma)}$ is a bijection $\mathcal{R} \times \Sigma \to \mathcal{R}'$; and $\pi'(r^{(\sigma)}(m)) := \pi(r(m))$ is well-defined as a function of global states since equal global states force equal $r_e(m), \sigma, m$ (from prefix tuple length), and $r_i(m)$.
   - Exact characterization (1) of $\sim'_i$: $(r^{(\sigma)}, m) \sim'_i (r'^{(\sigma')}, m') \iff m = m' \land (r, m) \sim_i (r', m) \land \sigma_i[0..m-1] = \sigma'_i[0..m-1]$.

2. **Step 2 (Synchrony, perfect recall, and prior $\mathcal{P}'_{(r^{(\sigma)}, i)}$):**
   - Synchrony and perfect recall in $\mathcal{S}'$ follow immediately from (1) and perfect recall in $\mathcal{S}$.
   - Flip-and-zero streams $\tau_{k, i}(\sigma)$ satisfy $(\tau_{k_1, i}(\sigma))_i(k_1) = 1 - \sigma_i(k_1) \neq \sigma_i(k_1) = (\tau_{k_2, i}(\sigma))_i(k_1)$ for $k_1 < k_2 < \omega$, and differ from $\sigma$ at position $k$, so $\{W_k : k < \lambda\}$ ($\lambda = \omega$ if $\mathrm{REF} \notin \mathcal{A}$, $\lambda = \omega + 1$ with $W_\omega = \{r^{(\sigma)}\}$ if $\mathrm{REF} \in \mathcal{A}$) are pairwise disjoint.
   - Quotienting the preorder $\le_{\bigoplus}$ on $\bigoplus_{k < \lambda} S_k$ gives a genuine pointed poset $(D', \le_{D'})$ with $\bot_{D'} = [\emptyset]$ and $\top_{D'} = [\bigcup_{k < \lambda} W_k]$; defining $\mathcal{P}'_i(r^{(\sigma)}, m)$ as the time-$m$ projection of $\mathcal{P}'_{(r^{(\sigma)}, i)}|_{\mathcal{R}'(\mathcal{K}'_i(r^{(\sigma)}, m))}$ satisfies `PRIOR` (hence also `CONS` and coherence) by construction.

3. **Step 3 (Surviving slices at time $m$):**
   - For $k < m$, $\tau_{k, i}(\sigma)_i(k) \neq \sigma_i(k)$ gives $W_k \cap E_m = \emptyset$.
   - For $m \le k < \omega$, `CONS` in $\mathcal{S}$ gives $(r', k) \sim_i (r, k)$, $(k-m)$-fold perfect recall in $\mathcal{S}$ gives $(r', m) \sim_i (r, m)$, and $\tau_{k,i}(\sigma)_i[0..m-1] = \sigma_i[0..m-1]$ gives $W_k \subseteq E_m$.
   - For $k = \omega$ ($\mathrm{REF} \in \mathcal{A}$), reflexivity gives $W_\omega = \{r^{(\sigma)}\} \subseteq E_m$.
   - Thus $\Omega'_{(r^{(\sigma)}, i)} \cap E_m = \bigcup_{m \le k < \lambda} W_k$, and $\mathcal{P}'_{(r^{(\sigma)}, i)}|_{E_m} \cong \bigoplus_{m \le k < \lambda} S_k$ under the identity map (since all slices $j < m$ are empty).

4. **Step 4 (Preservation of all axioms in $\mathcal{A}$):**
   - Independently verified `A1`/poset, `QUAL` (`A2` + `A3` via well-ordering of $[m, \lambda)$), `RANK` (totality and binary $\max$), `NORM` (from $\mathrm{Pl}_m(W_m) = \top_m > \bot_m$ on the leading slice $m$), and `REF` (from $r^{(\sigma)} \in W_\omega$ with $\mathrm{Pl}_\omega(\{r^{(\sigma)}\}) = \top_\omega > \bot_\omega$) on both the time-$m$ projection $\mathcal{P}'_i(r^{(\sigma)}, m)$ and the prior $\mathcal{P}'_{(r^{(\sigma)}, i)}$ itself ($m = 0$). All hold unconditionally, including the empty-slice case $\Omega_{(r, k, i)} = \emptyset$ when $\mathrm{NORM} \notin \mathcal{A}$.

5. **Step 5 (Full-$\mathcal{L}^{KCT}$ structural induction):**
   - Crucially, because runs $r^{(\sigma)}$ are never frozen, the induction hypothesis $(\mathcal{S}, r, m) \models \phi \iff (\mathcal{S}', r^{(\sigma)}, m) \models \phi$ holds uniformly for all $r \in \mathcal{R}$, all $\sigma \in \Sigma$, and all $m \in \mathbb{N}$.
   - Primitive propositions, Booleans, $\bigcirc$ (and standard temporal modalities), and $K_i$ (lifting via fixed $\sigma$; same for common knowledge $C_G$) all pass cleanly.
   - Conditional $\phi \Rightarrow_i \psi$: For fixed $R \in \{R_\phi, R_1, R_2\}$ (evaluated at time $m$) and every $k \ge m$, synchrony + `CONS` in $\mathcal{S}$ ensures $\mathcal{R}(A^k_R) = R \cap \mathcal{R}(\Omega_{(r, k, i)})$, so inductive application of coherence (`L4424–4428`) from $m$ upward yields (4), and `REF` in $\mathcal{S}$ yields (5) on $W_\omega$.
   - Checked Case 1 ($\mathrm{Pl}(A^m_\phi) = \bot$), Subcase 2a (at least one of $A^m_1, A^m_2$ is $> \bot_m$, including when $A^m_1$ and $A^m_2$ are incomparable in a non-ranked poset $S_m$: $\mathrm{Pl}_{\bigoplus}(U) \ge \mathrm{Pl}_{\bigoplus}(V) \iff \mathrm{Pl}_m(U \cap W_m) \ge \mathrm{Pl}_m(V \cap W_m)$ for both directions), and Subcase 2b ($\mathrm{Pl}(A^m_1) = \mathrm{Pl}(A^m_2) = \bot_m$ when $\mathrm{QUAL} \notin \mathcal{A}$, where (4)–(5) force $\mathrm{Pl}_{\bigoplus}(X_1) = \mathrm{Pl}_{\bigoplus}(X_2) = \bot'$). Every case is airtight.

6. **Step 6 (Map $f$ and Validity Corollary):**
   - $f(r) := r^{(0^\omega)}$ is injective and preserves all $\phi \in \mathcal{L}^{KCT}$ at all $(r, m)$.
   - Since `PRIOR` + synchrony + perfect recall implies `CONS` (`L3807`) and coherence (`L4490–4495`), validity equivalence (`L4607–4618`) follows directly.

---

## 3. Mechanical Verification (`verify.py`)

Executed:
```sh
.venv/bin/python -B -W error -u targets/friedman-cs0307070-coherence/verify.py
```
Exit code: `0`. Verified zero imports, zero floats, zero `/`, `//`, `**`, `%` via independent AST check (`IMPORTS: [] FLOATS: [] BAD_OPS: []`). Output:
- `rank_ref_flip_1agent` (`['NORM', 'QUAL', 'RANK', 'REF']`, `|R|=3`, `|R'|=24`, `evals=264`): OK
- `nonqual_ref_subcase2b` (`['NORM', 'REF']`, `|R|=3`, `|R'|=12`, `evals=84`): OK
- `multi_agent_poset_noref` (`['NORM', 'QUAL']`, `|R|=3`, `|R'|=48`, `evals=240`): OK
- `empty_A_nonnorm` (`[]`, `|R|=2`, `|R'|=8`, `evals=24`): OK
- Final line: `PASS (4 coherent multi-agent/non-QUAL/non-RANK/REF/non-NORM systems verified)`

---

## 4. Audit Verdict

**`PASS`** — Label: **`written proof, internally audited`** (no gaps; ready for Gate 3 novelty check via `@watch-3`).
