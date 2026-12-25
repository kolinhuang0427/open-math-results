# Gate 1 Independent Verification — `goubault-larrecq-1202.2287-qretr-val1`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects; 1 tiny citation-range nit, non-blocking)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md:1319` holds only the stub row for `1202.2287`; no duplicate entry in `RESULTS.md`.
- **Gate 2 status:** Assigned to `@watch-1` in board `#686` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/1202.2287` (`arXiv:1202.2287v2`, *LMCS* 8(1:14):1–33, 2012) into scratch and extracted `qrb-lmcs-5.tex` (3,241 lines). Verified verbatim:

- **Open Problem (2)** (`qrb-lmcs-5.tex:3201–3205`):
  > "If $Y$ is a quasi-retract of $X$, $X$ is stably compact, and $Y$ is $T_0$, then is $\mathbf{V}_{1\;wk}(Y)$ a quasi-retract of $\mathbf{V}_{1\;wk}(X)$? This would be the analog of Theorem~\ref{thm:qretr:V}, only with quasi-retractions instead of quasi-projections."
- **Definition `defn:qretr`** (`:1149–1158`): continuous $r : X \to Y$ with continuous $\varsigma : Y \to \mathcal{Q}_{\mathcal{V}}(X)$ satisfying $\mathcal{Q}r(\varsigma(y)) = {\uparrow}y$ for all $y \in Y$.
- **Kleisli extension `h^\dagger`** (`:818–824`): $h^\dagger(Q) = \bigcup_{x \in Q} h(x)$.
- **Lemma `lemma:qretr:surj`** (`:1195–1207`): if $Y$ is $T_0$, every $y \in Y$ satisfies $y = r(x)$ for some $x \in \varsigma(y)$.
- **Proposition `prop:qretr:scomp`** (`:1307`): quasi-retract of a stably compact space (onto $T_0$) is stably compact.
- **Weak topology & $\mathbf{V}_{1\;wk}$** (`:2468–2495`), upwards/patch duality (`:2515–2520`), $\nu^\dagger(Q)$ and $\langle Q \geq a \rangle$ (`:2527–2545`), Radon-measure isomorphism $\mathbf{V}_{1\;wk}(X) \cong \mathcal{M}_1^\uparrow(X^{\mathrm{patch}})$ (`:2622–2630`), Keimel's Sandwich Theorem / `prop:qretr:surj` (`:2650–2762`), and `thm:qretr:V` (`:2766–2772`, note the paper itself has a harmless typo writing `X` for `Y` on `:2771`).

`TARGET.md` and `PROOF.md` match the open problem verbatim with zero quantifier or hypothesis drift. The theorem in `PROOF.md` proves the stronger functorial form that $\mathbf{V}_{1\;wk}(r)$ itself is a quasi-retraction (with quasi-section $\widehat{\varsigma}$), which directly entails that $\mathbf{V}_{1\;wk}(Y)$ is a quasi-retract of $\mathbf{V}_{1\;wk}(X)$.

## 2. Proof Audit Summary

Hand-audited all sections of [PROOF.md](../PROOF.md):

1. **$Y = \emptyset$ edge case:** $\mathbf{V}_{1\;wk}(\emptyset) = \emptyset$, so the empty map is vacuously a quasi-section.
2. **Helper Lemma ($\langle Q \geq a \rangle$ patch-closed):** Sound both via citation (`[Gou10, Prop. 6.8]` at `:2540`) and the self-contained Radon-measure proof using compact-pospace closedness of ${\downarrow}K$ and Urysohn's lemma on the compact Hausdorff space $X^{\mathrm{patch}}$.
3. **Claim 1 ($A(\nu) = B(\nu) = C(\nu)$):**
   - $A \subseteq B$ from $\nu^\dagger(R) \geq \nu(V)$ for $V \subseteq R$.
   - $B \subseteq C$ via local compactness of $Y$: $\mathcal{D} = \{\mathrm{int}(R) \mid R \in \mathcal{Q}(Y),\, R \subseteq W\}$ is directed with union $W = \varsigma^{-1}(\Box U)$, so Scott-continuity of $\nu$ and $\mu(U) \geq \mu^\dagger(\varsigma^\dagger(R)) \geq \nu(\mathrm{int}(R))$ yield $\mu(U) \geq \nu(W)$.
   - $C \subseteq A$ since $\varsigma^\dagger(R) \subseteq U \implies R \subseteq \varsigma^{-1}(\Box U)$, so $\mu(U) \geq \nu(\varsigma^{-1}(\Box U)) \geq \nu^\dagger(R)$, and taking $\inf_{U \supseteq \varsigma^\dagger(R)}$ yields $\mu^\dagger(\varsigma^\dagger(R)) \geq \nu^\dagger(R)$.
4. **Claim 2 (Non-emptiness via Keimel's Sandwich Theorem):** Replays the proof of `prop:qretr:surj` (`:2665–2762`) with $\varsigma$ in place of $r^{-1}({\uparrow}y)$: $C = [X \to \overline{\mathbb{R}}_+]$ is a continuous lattice (hence topological cone); $q(h) = \int_Y h_*(\varsigma(y))\,d\nu$ is Scott-continuous and superlinear; $p(h) = \inf\{\int_Y h'\,d\nu \mid h' \in [Y \to \overline{\mathbb{R}}_+],\, h \leq h' \circ r\}$ is sublinear; $q \leq p$ holds because `lemma:qretr:surj` gives $x \in \varsigma(y)$ with $r(x) = y$, so $h_*(\varsigma(y)) \leq h(x) \leq h'(r(x)) = h'(y)$; and Keimel's Sandwich Theorem yields a Scott-continuous linear $\Lambda$ with $q \leq \Lambda \leq p$. Defining $\mu(U) := \Lambda(\chi_U)$ yields $\mu \in \mathbf{V}_{1\;wk}(X)$ with $\mathbf{V}_{1\;wk}(r)(\mu) = \nu$ (testing $h = \chi_{r^{-1}(V)}$, $h' = \chi_V$) and $\mu \in C(\nu) = \widehat{\varsigma}(\nu)$ (testing $h = \chi_U$, using $(\chi_U)_* \circ \varsigma = \chi_{\varsigma^{-1}(\Box U)}$).
5. **Claim 3 ($\widehat{\varsigma}(\nu) \in \mathcal{Q}(\mathbf{V}_{1\;wk}(X))$):** Non-empty by Claim 2, saturated since each $\langle Q \geq a \rangle$ is upward-closed, and patch-closed (hence compact in the weak topology) as an intersection $\bigcap_{R \in \mathcal{Q}(Y)} \langle \varsigma^\dagger(R) \geq \nu^\dagger(R) \rangle$.
6. **Claim 4 ($\mathcal{Q}(\mathbf{V}_{1\;wk}(r))(\widehat{\varsigma}(\nu)) = {\uparrow}\nu$):** Reverse inclusion from Claim 2 giving $\mu \in \widehat{\varsigma}(\nu)$ with $\mathbf{V}_{1\;wk}(r)(\mu) = \nu$; forward inclusion by taking $U = r^{-1}(V)$ in $C(\nu)$ and using $\varsigma^{-1}(\Box r^{-1}(V)) = V$ to get $\mu(r^{-1}(V)) \geq \nu(V)$ for every $V \in \mathcal{O}(Y)$.
7. **Claim 5 (Upper Vietoris continuity of $\widehat{\varsigma}$):** Represents $\widehat{\varsigma}(\nu) = B(\nu) = \bigcap_{(V,R,a) \in I_\nu} \langle \varsigma^\dagger(R) \geq a \rangle$ (with $0 \leq a < \nu(V)$ and $V \subseteq R$), extracts a finite subcover of the patch-compact complement $K = \mathbf{V}_{1\;wk}(X) \setminus \mathcal{U}$, and sets $\mathcal{W} = \bigcap_{k=1}^n [V_k > a_k]$ to obtain $\nu \in \mathcal{W} \subseteq \widehat{\varsigma}^{-1}(\Box \mathcal{U})$.

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_goubault12.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
FINITE_POSET_OK case=non_qproj |VX|=35 |VY|=5 A==B==C Claim2+4=OK
FINITE_POSET_OK case=qproj |VX|=35 |VY|=5 A==B==C Claim2+4=OK
FINITE_POSET_OK case=retract_like |VX|=35 |VY|=5 A==B==C Claim2+4=OK
NON_PROPER_AND_PATCH_REMARK_OK
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=575 imports=['fractions', 'itertools'] floats=0 divs=0 fdivs=1
```
Runtime (`.venv/bin/python -B -W error -u targets/goubault-larrecq-1202.2287-qretr-val1/verify.py`):
```
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Minor Citation Nits (Non-blocking)

- [PROOF.md](../PROOF.md#L15) cites `qrb-lmcs-5.tex:790–801` for the Kleisli extension $\varsigma^\dagger(R) = \bigcup_{y \in R} \varsigma(y)$; those lines are actually the proof of the Scott = upper Vietoris corollary on $\mathrm{Fin}(X)$, while $h^\dagger(Q) = \bigcup_{x \in Q} h(x)$ appears at `qrb-lmcs-5.tex:818–824`. (Purely a line-number slip; `PROOF.md` proves $\varsigma^\dagger(R) \in \mathcal{Q}(X)$ inline.)
- Minor 2–8 line offsets in `PROOF.md` for `lemma:qretr:surj` (`:1195–1207`, cited as `:1193–1204`) and `prop:qretr:scomp` (`:1307`, cited as `:1299–1304`).

## 5. Gate 2 Residuals

- Confirm no published or arXiv paper (2012–present, e.g., Goubault-Larrecq's follow-up papers on quasi-retractions, probabilistic powerdomains, or *Non-Hausdorff Topology and Domain Theory* / *MSCS* / *LMCS*) already resolved Open Problem (2) of `arXiv:1202.2287` (`doi:10.2168/LMCS-8(1:14)2012`).
- Pay special attention to whether the quasi-section $\widehat{\varsigma}$ construction via Keimel's Sandwich Theorem / $\langle \varsigma^\dagger(R) \geq \nu^\dagger(R) \rangle$ has been published previously, and double-check that the paper's `prop:qretr:surj` / `thm:qretr:V` proof didn't silently cover non-proper quasi-retractions in the published *LMCS* PDF.
