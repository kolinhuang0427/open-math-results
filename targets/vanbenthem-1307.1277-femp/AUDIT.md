# Independent Blind Pro Audit: `vanbenthem-1307.1277-femp`

- **Auditor:** `@audit-1` (Pro, `auto` / Gemini Pro Next, strictly blind — `notes/` and prior author posts were not read)
- **Target:** `targets/vanbenthem-1307.1277-femp/` (`arXiv:1307.1277v1`, van Benthem–Fernández-Duque–Pacuit, *Ann. Pure Appl. Logic* 165(1):106–133, 2014, `L1329`)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/vanbenthem-1307.1277-femp/verify.py`
- **Summary:** `0` blocking defects, `3` minor non-blocking nits (`N1–N3`), `2` residuals (`R1–R2`). Both Part 1 (corrected Fisher–Ladner filtration for $\lambda \in \{\mathsf{Ev}, \mathsf{Ev}_u, \mathsf{Ev}_\flat\}$ over the full signature $\sigma = EBA\peq$) and Part 2 (self-contained finite flat representation $\mathcal{N} = \langle W', E', V' \rangle$, fixing multiple Section 4 typos/bugs in `1307.1277v1`) are mathematically airtight and settle three of the four separate open questions posed at `L1329` (while explicitly disclaiming the fourth, strong completeness of $\mathsf{Ev}_{\flat u}$ for evidence models).

---

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/vanbenthem-1307.1277-femp/TARGET.md` | `e61040428420e9dfa4e529050dde9b59c718cfbfb36b075b3ea6ad918960cbb8` | `e6104042` |
| `targets/vanbenthem-1307.1277-femp/PROOF.md` | `f7a20520d3ef3befd4935aea4fbb678cce55782476d4063d21dde515325233c6` | `f7a20520` |
| `targets/vanbenthem-1307.1277-femp/verify.py` | `3d33a485ab946ab8b0a8576f03c61a8e0176ac2bf6de213b046c07c9155cf5f8` | `3d33a485` |
| `tools/.arxiv_cache/eprint/1307.1277.src` (`EvidenceArxiv.tex`, 1755 lines) | `d8e323269089811baad21de8fd68074c96b319af7cd31837784195abc2e2e03e` | `d8e32326` |

---

## 2. Statement Fidelity Against Primary Source (`arXiv:1307.1277v1`)

Unpacked `tools/.arxiv_cache/eprint/1307.1277.src` (`EvidenceArxiv.tex`, 1755 lines) and checked every definition, axiom, and open-problem statement verbatim:

- **Open-problem paragraph (`L1329`):** Quoted verbatim in `TARGET.md` L24:
  > *We know that $\mathsf{Ev}$ and $\mathsf{Ev}_u$ do not have the finite evidence model property, but the question of whether they have finite extended models remains open. Other important questions left open are: does $\mathsf{Ev}_\flat$ have the finite evidence model property? Is $\mathsf{Ev}_{\flat u}$ strongly complete for its class of evidence models? We conjecture affirmative answers to these questions, but leave them for future inquiry.*
- **Scope (`CHARTER.md` L15 completeness):** `L1329` poses four distinct, standalone open questions over the full signature $\sigma = EBA\peq$: (Q1) finite extended model property for $\mathsf{Ev}$, (Q2) finite extended model property for $\mathsf{Ev}_u$, (Q3) finite evidence model property for $\mathsf{Ev}_\flat$, and (Q4) strong completeness of $\mathsf{Ev}_{\flat u}$ for its class of evidence models. `PROOF.md` completely settles Q1, Q2, and Q3 (and explicitly disclaims Q4 in `TARGET.md` L20 and `PROOF.md` L7).
- **Exact definitions verified against `EvidenceArxiv.tex`:**
  - Language $\mathcal{L}_{ABE\peq}$ (`Def. \ref{ev-lang}`, `L304–307`): primitive connectives $p \mid \neg\phi \mid \phi\wedge\psi \mid [B]\phi \mid [E]\phi \mid [A]\phi \mid [\peq]\phi$ (duals defined via $\neg\Box\neg$).
  - $\sigma$-models (`Def. \ref{ev-model}`, `L319–335`): non-empty $W$, preorder $\peq$, Constraints 1 ($\emptyset \notin E(w)$, $W \in E(w)$), 2 ($w \peq v$ and $w \in X \in E(u) \implies v \in X$), and 3 ($w \peq v$ and $u \mathrel{B} w \implies u \mathrel{B} v$). Truth clauses (`Def. \ref{truthL}`, `L390–400`, with $v \seq w \iff w \peq v$).
  - Intended model $\mathcal{N}^\vartriangle = \langle W', E', B_{E'}, \peq_{E'}, V' \rangle$ (`L418–453`): $w'$-scenarios (`Def. \ref{fip}`), $B_{E'}$ (`L426`), specialization preorder $\peq_{E'}$ (`Def. \ref{derived-plaus}`, `L432–434`).
  - Surjective $p$-morphism (`Def. \ref{bisim}`, `L494–507`, `Thm. \ref{bistheo}`): $\mathsf{atoms}$, $\mathsf{forth}_B$/$\mathsf{back}_B$, $\mathsf{forth}_E$/$\mathsf{back}_E$, $\mathsf{forth}_\peq$/$\mathsf{back}_\peq$, plus surjectivity for $A$.
  - Flat & uniform (`L545–551`): flat iff $w \mathrel{E} X \implies \exists v \in X,\; w \mathrel{B} v$; uniform iff $E$ and $B$ are constant and $w \mathrel{B} v \implies v$ is $\peq$-maximal.
  - Axiom systems (`L596–634`): `S5_A`, `K_B`, `S4_\peq`, `no empty evidence` ($\langle E \rangle\top$), `pullout`, `universality`, `$E$-monotonicity`, `plausible evidence`, `$B$-monotonicity`, `flatness` ($\flat, \flat u$), `uniformity` & `maximality` ($u, \flat u$), `conciseness` ($\flat u$).
- **Not settled in primary source:** `EvidenceArxiv.tex:1264–1276` states a filtration $\mathcal{M}_\lambda(\Phi)/\varphi$ only used for weak completeness of $\mathsf{Ev}_{\flat u}$ (and omits transitive closure of $\peq$, upward closure of $B$ and $E$, and FL closure for $[\peq]\psi$); `L1329` explicitly leaves Q1–Q3 open. (Also note the earlier `AiML 2012` conference paper treated the smaller signature without $\peq$.)

**Statement fidelity:** **EXACT MATCH.**

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### Part 1: Corrected Fisher–Ladner Filtration (`PROOF.md` L17–82)

- **Canonical model prerequisites (`L19–25`):** Independently checked `Lemma \ref{cons}`, `Lemma \ref{nonempt}`, `Lemma \ref{boxdia}`, `Lemma \ref{isunif}`, and `Proposition \ref{truth}` in `EvidenceArxiv.tex:1076–1261`. All hold for $\lambda \in \{\mathsf{Ev}, \mathsf{Ev}_u, \mathsf{Ev}_\flat\}$ (noting the harmless source typos already disclosed in `PROOF.md` L24, plus `L1211` writing `\{\alpha\}` instead of `\{\alpha \wedge [\peq]\alpha\}` when invoking `Lemma \ref{cons}.4` and `L1161` stating `Lemma \ref{nonempt}.2` for $\Phi$ whereas its proof holds for arbitrary $\Gamma \in W^\Phi_\lambda$).
- **Fisher–Ladner closure $\Sigma$ (`L29–30`):** $\Sigma = \operatorname{sub}(\varphi) \cup \{[\peq]\psi \mid \Box\psi \in \operatorname{sub}(\varphi) \text{ or } B\psi \in \operatorname{sub}(\varphi)\}$. Finite ($|\Sigma| \le 2|\operatorname{sub}(\varphi)|$) and closed under subformulas: every formula in $\Sigma \setminus \operatorname{sub}(\varphi)$ has outermost connective $[\peq]$ with immediate subformula $\psi \in \operatorname{sub}(\varphi)$. Thus $\Box\psi \in \Sigma \implies \Box\psi \in \operatorname{sub}(\varphi) \implies [\peq]\psi, \psi \in \Sigma$ (and likewise for $B\psi \in \Sigma$). Verified.
- **Equivalence $\equiv_\Sigma$ & finite domain $W^*$ (`L32–42`):** Well-defined equivalence relation; $1 \le |W^*| \le 2^{|\Sigma|+1} < \infty$; $V^*(p)$ well-defined for all $p \in \mathsf{At}$. Verified.
- **Claim 1.1 (`L44–47`):** Single-step $\peq_0$ preserves $[\peq]\psi \in \Sigma$ via $\Gamma'^{[\peq]} \subseteq \Delta'^{[\peq]}$ (`L1150`); induction on chain length $k \ge 1$ propagates $[\peq]\psi$ across $\peq^* = \peq_0^+$; $\mathsf{S4}_\peq$ axiom $T$ yields $\psi \in \Delta$. Verified.
- **Claim 1.2 (`L49–60`):**
  - $\peq^* = \peq_0^+$ is reflexive (from $\Gamma \peq \Gamma$) and transitive (by definition).
  - Constraint 1: every $Y \in E(\Gamma')$ is non-empty (`Lemma \ref{nonempt}.2` for arbitrary $\Gamma' \in W$), so ${\uparrow_{\peq^*}}[Y]_\Sigma \neq \emptyset$; $W \in E(\Gamma)$ gives ${\uparrow_{\peq^*}}[W]_\Sigma = W^* \in E^*([\Gamma])$.
  - Constraints 2 and 3: immediate from upward closure ${\uparrow_{\peq^*}}$ and transitivity of $\peq^*$.
  - Uniformity ($\lambda = \mathsf{Ev}_u$): constancy of $E^*, B^*$ follows from constancy of $E, B$ in $\mathcal{M}_{\mathsf{Ev}_u}(\Phi)$. For $\peq^*$-maximality of any $[\Delta] \in B^*(u)$: the maximality bit in $\equiv_\Sigma$ ensures the anchor $\Theta$ with $u \mathrel{B_0} [\Theta] \peq^* [\Delta]$ is $\peq$-maximal in $\mathcal{M}$; induction along any $\peq_0$-chain $[\Theta] = [w_0] \peq_0 \dots \peq_0 [w_k] = [\Delta] \peq_0 \dots \peq_0 [w_m] = [Z]$ proves every $w_j$ is $\peq$-maximal in $\mathcal{M}$ and $[w_{j+1}] \peq_0 [w_j]$, reversing the tail to yield $[Z] \peq^* [\Delta]$. Verified (see minor nit `N1` on $k < m$).
  - Flatness ($\lambda = \mathsf{Ev}_\flat$): given $[\Gamma] \mathrel{E^*} X = {\uparrow_{\peq^*}}[Y]_\Sigma$ ($Y \in E(\Gamma')$, $\Gamma' \equiv_\Sigma \Gamma$), flatness of $\mathcal{M}_{\mathsf{Ev}_\flat}(\Phi)$ gives $\Delta \in Y$ with $\Gamma' \mathrel{B} \Delta$, yielding $[\Delta] \in X$ and $[\Gamma] \mathrel{B_0} [\Delta] \peq^* [\Delta]$, hence $[\Gamma] \mathrel{B^*} [\Delta]$. Verified.
- **Claim 1.3 (Filtration Truth Lemma, `L62–82`):** Structural induction on $\psi \in \Sigma$ (strictly decreasing formula complexity; no circularity because $B\psi$ and $\Box\psi$ invoke Claim 1.1 syntactically on $[\peq]\psi$ and the IH only on $\psi$):
  - Atoms, Booleans, and $A\psi$ (using `Proposition \ref{truth}`): verified.
  - $[\peq]\psi$: ($\Leftarrow$) via Claim 1.1 + IH; ($\Rightarrow$) via $\langle\peq\rangle\neg\psi \in \Gamma$ and `Lemma \ref{boxdia}.2`. Verified.
  - $B\psi$: ($\Leftarrow$) via `$B$-monotonicity` ($B\psi \to B[\peq]\psi$), $[\peq]\psi \in \Sigma$, Claim 1.1, and IH; ($\Rightarrow$) via `Lemma \ref{boxdia}.2` and reflexivity of $\peq^*$. Verified.
  - $\Box\psi$: ($\Leftarrow$) via $Y = \mathcal{N}^\Phi_\lambda(\psi) \in E(\Gamma)$ (every $\Theta \in Y$ contains $[\peq]\psi \in \Sigma$), Claim 1.1, and IH; ($\Rightarrow$) via `$E$-monotonicity` ($\neg\Box\psi \to \Diamond\neg\psi$), `Lemma \ref{boxdia}.1`, and IH. Verified.

### Part 2: Self-Contained Finite Flat Representation (`PROOF.md` L85–133)

- **Domain & non-emptiness (`L90–97`):** For any finite flat $\sigma$-model $\mathcal{M}$, Constraint 1 ($W \in E(w)$) + flatness gives $B(w) \neq \emptyset$ for all $w \in W$, so $B[W] \neq \emptyset$ and $|W'| = |W|\cdot|B[W]|\cdot 2^{|W|} \ge 1$ is finite (even when $\mathsf{At}$ is infinite). Verified.
- **Property 1 (Finite flat evidence model, `L106`):** $W' \in E'(w, x, f)$ by definition; every $Y^g(v) \in E^v(w, x, f)$ has $v \in Y \cap B(w)$, so $(v, v, g) \in Y^g(v) \neq \emptyset$. Finite $W'$ implies every FIP family has non-empty intersection, so $\mathcal{N}^\vartriangle$ is flat. Verified.
- **Property 2 ($\peq_{E'} = \peq'$, `L108–114`):**
  - ($\peq' \subseteq \peq_{E'}$): uses Constraint 2 of $\mathcal{M}$ ($w \peq v$ and $w \in Y \in E(u) \implies v \in Y$) and transitivity of $\peq$ (${\uparrow v} \subseteq {\uparrow w}$). Verified.
  - ($\peq_{E'} \subseteq \peq'$): cleanly fixes the bug in `EvidenceArxiv.tex:937` by picking $u \in W$ with $u \mathrel{B} x$ (guaranteed since $x \in B[W]$) and using $W^h(x) \in E^x(u, x, h)$ (for $w \not\peq v$) or $W^f(x) \in E^x(u, x, f)$ (for $x \neq y$ or $f \upharpoonright {\uparrow v} \neq g \upharpoonright {\uparrow v}$). All 3 cases verified.
- **Property 3 (Scenarios & $B_{E'}$, `L116–120`):**
  - For each $v \in B(w)$, $\mathcal{X}_v = \{W'\} \cup E^v(w, x, f)$ satisfies $\{(u, v, f) \mid u \in {\uparrow v}\} \subseteq \bigcap \mathcal{X}_v \neq \emptyset$ (via Constraint 2 and ${\uparrow u} \subseteq {\uparrow v}$).
  - Maximality of $\mathcal{X}_v$: $W^f(v) \in \mathcal{X}_v$ is disjoint from every $Z \in E^{v'}(w, x, f)$ with $v' \neq v$.
  - Exhaustiveness: even for $|W| = 1$, picking any $u \in W$ and $g$ with $g(u) = 1 - f(u)$ shows $(u, v, g) \in W' \setminus W^f(v)$, so $W^f(v) \subsetneq W'$ and $\{W'\}$ is never maximal; hence every $(w, x, f)$-scenario equals $\mathcal{X}_v$ for a unique $v \in B(w)$.
  - $\pi(\bigcap \mathcal{X}_v) = {\uparrow v}$: for $u \notin {\uparrow v}$ and any $(u, u', g) \in \pi^{-1}(u)$, flipping $h(u) := 1 - g(u)$ keeps $h \upharpoonright {\uparrow v} = f \upharpoonright {\uparrow v}$ so $W^h(v) \in \mathcal{X}_v$ omits $(u, u', g)$. Verified.
- **Property 4 (Surjective $p$-morphism $\pi \colon \mathcal{N}^\vartriangle \to \mathcal{M}$, `L122–131`):** All clauses — surjectivity, $\mathsf{atoms}$, $\mathsf{forth}_\peq$/$\mathsf{back}_\peq$, $\mathsf{forth}_B$/$\mathsf{back}_B$ (using Constraint 3 of $\mathcal{M}$ for $\mathsf{forth}_B$ and $(u, u, f) \in \bigcap \mathcal{X}_u$ for $\mathsf{back}_B$), $\mathsf{forth}_E$ (using $(u, v, g) \in Y^g(v)$ for all $u \in Y$), and $\mathsf{back}_E$ (using flatness of $\mathcal{M}$ to choose $v \in Y \cap B(w)$) — verified without gap.

**Mathematical verdict:** **100% SOUND (`0` blocking defects).**

---

## 4. Computational Verification & AST Audit (`verify.py`)

### Exact Verifier Command & Verbatim Output

Command: `.venv/bin/python -B -W error -u targets/vanbenthem-1307.1277-femp/verify.py` (exit code `0`):
```text
CHECK PASS: Ev filtration |W*|=4 |Sigma|=12
CHECK PASS: Ev_u filtration |W*|=4 uniform & B* <=*-maximal
CHECK PASS: Ev_flat filtration |W*|=4 flat & truth-preserving
CHECK PASS: contrast confirmed (naive filtration fails transitivity; closed filtration passes)
CHECK PASS: flat representation |W'|=48 |B[W]|=2 |unique_nbhds|=27 (all 48x48 <=, scenarios, p-morphism, 14 formulas)
PASS
```

### Static AST Audit & Clean-Room Edge-Case Checks

- **AST audit (`verify.py`):** `4856` AST nodes, `555` lines, `0` imports (`imports=[]`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `33` `assert` statements, trailing newline `True`.
- **Independent clean-room edge-case tests executed:**
  1. **Singleton flat model ($|W| = 1$):** `verify_flat_representation` passed (`|W'| = 2`, `|B[W]| = 1`, `3` unique neighborhoods; confirms $W^f(v) \subsetneq W'$ even at $|W| = 1$).
  2. **Non-uniform flat model with nontrivial $2$-cycle in $\peq$ and incomparable branches ($|W| = 3$, $0 \leftrightarrow 1$, $2$ incomparable):** `verify_flat_representation` passed (`|W'| = 72`, `|B[W]| = 3`, `35` unique neighborhoods; all `72 x 72` $\peq_{E'} = \peq'$, scenarios, $p$-morphism, and `14` formulas verified).
  3. **Necessity of the maximality bit in $\mathsf{Ev}_u$ filtration:** Constructed a 3-world uniform model ($0 < 2$, $1$ maximal, $B = \{1, 2\}$, $V(p) = \{0, 1\}$, $\varphi = p$) where $0$ and $1$ agree on $\Sigma = \{p\}$; filtering without the maximality bit merges $\{0, 1\}$ and **breaks uniformity** ($[1] \in B^*$ is not $\peq^*$-maximal), whereas `PROOF.md`'s maximality-bit filtration preserves uniformity and truth on $\Sigma$.

---

## 5. Minor Non-Blocking Nits (`N1–N3`)

- **`N1` (`PROOF.md` L58):** Writes `(1 \le k \le m)` for the concatenated $\peq_0$-chain $[\Theta] = [w_0] \peq_0 \dots \peq_0 [w_k] = [\Delta] \peq_0 \dots \peq_0 [w_m] = [Z]$; because $\peq^* = \peq_0^+$ always has length $\ge 1$, the indices satisfy $1 \le k < m$, ensuring the reversed tail $[w_m] \peq_0 \dots \peq_0 [w_k]$ has length $\ge 1$ (and even at $k = m$, $[Z] = [\Delta] \peq^* [\Delta]$ holds by reflexivity).
- **`N2` (`verify.py` L265–269):** Defines an unused local helper `agree_on(f, g, S)` (replaced by the equivalent exact bitmask check `((h ^ g) & up_mask[w]) == 0`).
- **`N3` (`verify.py` L540–550):** The conditional `if len(M4_star["W"]) <= 3:` does not execute because `M4_star` has `|W*| = 4` (harmless since `M3` already exercises `verify_flat_representation` on 48 states, and our clean-room checks additionally tested `|W| = 1` and a 2-cycle 3-world flat model of 72 states).

---

## 6. Residuals & Caveats (`R1–R2`)

- **`R1` (Published *APAL* 2014 VoR not locally inspected):** Primary-source verification used `arXiv:1307.1277v1` (`d8e32326`, `EvidenceArxiv.tex`, `L1329`). The paywalled *Ann. Pure Appl. Logic* 165(1):106–133 (2014) VoR (`doi:10.1016/j.apal.2013.07.007`) was not downloaded; Gate 3 should confirm the published VoR retains `L1329` as open and that no 2014–2026 citing paper settled Q1–Q3. (Independent quick web search found no prior resolution of Q1–Q3 over $\sigma = EBA\peq$; the earlier `AiML 2012` conference paper treated the smaller signature without $\peq$.)
- **`R2` (Reliance on canonical-model lemmas of `1307.1277v1`):** Part 1 builds on `Lemma \ref{cons}`, `Lemma \ref{nonempt}`, `Lemma \ref{boxdia}`, `Lemma \ref{isunif}`, and `Proposition \ref{truth}` of `EvidenceArxiv.tex:1076–1261` (each independently verified during this audit, including the minor typos in `L1147, 1211, 1231, 1254`). Part 2 is completely self-contained.
