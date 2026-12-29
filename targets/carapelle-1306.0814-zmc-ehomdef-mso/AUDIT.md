# Blind Audit Report — `carapelle-1306.0814-zmc-ehomdef-mso`

- **Auditor:** `audit-2` (independent blind Pro audit, R1; board `#2596`)
- **Verdict:** **PASS (`0` blocking defects, `2` minor non-blocking nits `N1–N2` — `"written proof, internally audited"`)**
- **Blindness:** Strictly blind — no files under `targets/carapelle-1306.0814-zmc-ehomdef-mso/notes/` were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `c3f50926016936d19d2a9fc484ba8a62ef5331f05c689524a056927601350ba7` (`c3f50926`, `4,308` bytes, `trailing_nl=True`)
  - `PROOF.md`: `a642f6751ba01f2377cd42a84ea9a54c4919aec30ccec1db58c5805883af36ea` (`a642f675`, `17,729` bytes, `trailing_nl=True`)
  - `verify.py`: `344811eae98ea6e80b9f33a88ac628dfe727b6ad37233462cc44d933f1d8a636` (`344811ea`, `11,620` bytes, `trailing_nl=True`)
  - Primary source `tools/.arxiv_cache/eprint/1306.0814.src`: `06bf746bd4c9918928527078e0fa70aba1114abd660669799906eafdc98339d2` (`06bf746b`, gzipped single-file `.tex`, `1,866` lines)

---

## 1. Primary-Source Fidelity & L15 Completeness

- **Primary source verified verbatim (`1306.0814.src`):**
  - Structure (`L141–148`): $\mathcal{Z} = (\mathbb{Z}, <, =, (=_a)_{a \in \mathbb{Z}}, (\equiv_{a,b})_{0 \le a < b})$, where $=_a$ is $\{a\}$ and $\equiv_{a,b}$ is $\{a + xb \mid x \in \mathbb{Z}\}$.
  - $\sigma$-structures and homomorphisms (`L287–327`): domain $A$ is a non-empty set; a homomorphism $h : \mathcal{B} \to \mathcal{A}$ preserves every relation $r \in \sigma$.
  - $\mathrm{MSO}$ (`L332–335`): standard monadic second-order logic (first-order logic plus quantification over subsets of the domain of the underlying structure, i.e., $\mathrm{MSO}_1$).
  - $\mathrm{EHomDef}(\mathcal{L})$ (`L195–206`, `L460–468`): computable map $\sigma \mapsto \varphi_\sigma$ (for every finite subsignature $\sigma \subseteq \mathcal{S}$) such that for **every countable $\sigma$-structure $\mathcal{B}$**, $\mathcal{B} \to \mathcal{A} \iff \mathcal{B} \models \varphi_\sigma$. (Quantification is explicitly over all countable $\sigma$-structures, NOT restricted to trees or bounded-degree graphs.)
  - Conjecture (`L210–211`): *"It is not clear whether $\mathcal{Z}$ from `\eqref{zmc^m}` has the property `\EHomDef(\MSO)` (we conjecture that it does not)."*
- **Strict L15 Completeness:** Settles the **full** conjecture completely (in fact proves the strictly stronger non-definability theorem that for $\sigma = \{<\}$ — or any finite subsignature $\sigma \subseteq \mathcal{S}$ containing $<$ — **no** $\mathrm{MSO}(\sigma)$-sentence $\varphi$, computable or not, defines $\{\mathcal{B} \text{ countable} : \mathcal{B} \to \mathcal{Z}\}$).

---

## 2. Step-by-Step Mathematical Verification

- **Section 1 (Hintikka types & Lemma 1, `PROOF.md:L16–40`):**
  - Signature $\tau = \{E_{\mathrm{succ}}, \mathrm{first}, \mathrm{last}\}$; recursive rank-$r$ Hintikka type $\mathrm{tp}_r(\mathcal{M}, \bar{c}, \bar{U})$ is well-defined for all $r, s, t \ge 0$ (including $r = 0$, $s = 0$, $t = 0$).
  - Lemma 1(1) finiteness bound $H(0, s, t) = 2^{2s^2 + 2s + st}$ ($s^2$ equality bits $+ s^2$ edge bits $+ 2s$ unary bits $+ st$ membership bits) and $H(r+1, s, t) = H(0, s, t) \cdot 2^{H(r, s+1, t) + H(r, s, t+1)}$ is exact and airtight.
  - Lemma 1(2) monotonicity ($\mathrm{tp}_{r+1}$ agreement $\implies \mathrm{tp}_r$ agreement, universally over all $s, t \ge 0$ by induction on $r$) is completely airtight.
- **Section 2 (Construction of $\mathcal{G}_{\mathrm{bdd}}, \mathcal{G}_{\mathrm{unb}}$ & Lemma 2, `PROOF.md:L44–76`):**
  - Infinite pigeonhole on $\{P_n : n \ge 2\} \to T(r, 0, 0)$ yields an infinite strictly increasing sequence $2 \le m_1 < m_2 < \cdots$ with $\mathrm{tp}_r(P_{m_j}, (), ()) = \mathrm{tp}_r(P_{m_1}, (), ())$ for all $j \ge 1$ (including $r = 0$).
  - Both $\mathcal{G}_{\mathrm{bdd}}$ and $\mathcal{G}_{\mathrm{unb}}$ are non-empty and countably infinite.
  - Lemma 2(1) ($\mathcal{G}_{\mathrm{bdd}} \to \mathcal{Z}$): explicit homomorphism $h(a) = 0, h(b) = m_1 + 1, h(v_{j,t}) = t$ preserves $<$, identity $I(=) = \mathrm{id}$, and empty unary predicates vacuously.
  - Lemma 2(2) ($\mathcal{G}_{\mathrm{unb}} \not\to \mathcal{Z}$): any homomorphism forces $h(b) - h(a) \ge m_j + 1$ for all $j \ge 1$, contradicting $m_j \to \infty$. Completely airtight.
- **Section 3 (EF-Game Soundness Lemma 3 & Indistinguishability Proposition 4, `PROOF.md:L80–131`):**
  - Lemma 3 (Soundness of $\mathrm{Win}_k$ for $\mathrm{MSO}(\sigma)$-formulas of quantifier rank $\le k$): sound for all non-empty structures (note minor nit `N2` below).
  - Proposition 4 ($I(k) \implies \mathrm{Win}_k$ for $0 \le k \le r$):
    - Base case $k = 0$: exhaustively checks equality, membership, and $E_<$ across poles $\{a, b\}$, same-component pairs, and cross-component pairs (mutually exclusive 3-case characterization of edges in $\mathcal{G}_{\mathrm{bdd}}, \mathcal{G}_{\mathrm{unb}}$). Airtight.
    - Inductive step $k \to k + 1$: element moves match poles identically (applying Lemma 1(2) on all components) and match in-component elements on component $j_0$ (appending at the end of component $j_0$'s index-ordered tuple matches $\bar{c}^{(j_0)} \cdot c$ literally) while applying Lemma 1(2) on $j \ne j_0$. Set moves match $\{a, b\}$ identically and pick the lexicographically least matching subset on each finite component $j \ge 1$ (no Axiom of Choice required).
    - Initial state $k = r, s = t = 0$: $I(r)(1)$–$(2)$ vacuous, $I(r)(3)$ holds by choice of $m_j$. Airtight.
- **Section 4 (Conclusion, `PROOF.md:L135–141`):** Combining Lemma 2, Proposition 4, and Lemma 3 yields an immediate contradiction for every $\mathrm{MSO}(\sigma)$-sentence $\varphi$ (computable or not).

---

## 3. Blocking Defects & Minor Nits

- **Blocking defects:** **None (`0`)**.
- **Minor non-blocking nits (`2`):**
  1. **`N1` (`TARGET.md:L16`, `PROOF.md:L7` — LaTeX macro symbol):** In `1306.0814.src` (`L23–24, L141–143, L210–211`), the macros `\Zmc` and `\EZmc` expand to $\mathcal{Z}$ (not $\mathcal{Z}_{\mathrm{mc}}$; `mc` comes from the macro/label name `\label{zmc^m}`). The structure $(\mathbb{Z}, <, =, (=_a)_{a \in \mathbb{Z}}, (\equiv_{a,b})_{0 \le a < b})$ is 100% identical.
  2. **`N2` (`PROOF.md:L84–97` — Implicit monotonicity of $\mathrm{Win}_k$):** The recursive clause for $\mathrm{Win}_{k+1}$ (`L85–91`) lists only the four move conditions without repeating $\mathrm{Win}_0$, while Lemma 3 states equivalence for $\mathrm{qr}(\psi) \le k$ (which uses $\mathrm{Win}_k \implies \mathrm{Win}_{k'}$ for $k' \le k$ when recursing on lower-rank subformulas). Because every $\sigma$-structure in `1306.0814.src` (`L292`) has a non-empty domain (as do $\mathcal{G}_{\mathrm{bdd}}, \mathcal{G}_{\mathrm{unb}}$), $\mathrm{Win}_{k+1} \implies \mathrm{Win}_k \implies \mathrm{Win}_0$ holds automatically by playing dummy element moves; adding $\mathrm{Win}_0$ explicitly to $\mathrm{Win}_{k+1}$ (or noting non-emptiness) would make Lemma 3 formally self-contained even for empty structures.

---

## 4. Computational Verification & AST Check

- **External AST check on `verify.py`:** `nodes=2538`, `floats_complex=0`, `div=0`, `fdiv=0`, `pow=0`, `asserts=36`, `imports=['ast', 'builtins', 'os']` (pure stdlib), `trailing_nl=True` on all three files (`TARGET.md`, `PROOF.md`, `verify.py`).
- **Verbatim execution** of `.venv/bin/python -B -W error -u targets/carapelle-1306.0814-zmc-ehomdef-mso/verify.py` — exit `0`, empty stderr:
```text
[0] AST audit PASS: {'floats': [], 'divs': [], 'calls': []}
[1] Homomorphism G_bdd(m1, C) -> (Z, <) PASS for m1=2..12, C=1..8
[2] Longest-path obstruction on G_unb({2..k+1}) PASS for k=2..14
[3] Hintikka bound H(0,0,0)=1, H(0,1,0)=16, H(1,0,0)=131072, log2 H(2,0,0) finite PASS
[4] Exact MSO Hintikka types: P_3===_1 P_4..P_8 and P_6===_2 P_7===_2 P_8 PASS
[5] Prop 4 explicit rank-2 strategy (forward & reverse, all 64/128 subsets & points) PASS
[6] Direct 2-round Win_0 check on all 14x14 vertex pairs of G_bdd(6,6) vs G_unb(6,7) PASS
ALL CHECKS PASSED
```
- **Independent clean-room check:** Independently computed exact rank-2 MSO Hintikka types over all four 2-round move orders (point-point, point-set, set-point, set-set) on $P_2, \dots, P_8$, confirming $\mathrm{tp}_2(P_6, (), ()) = \mathrm{tp}_2(P_7, (), ())$ (`|E_2| = 5`, `|S_2| = 12`, `2` distinct rank-1 types and `5` distinct rank-2 types across $P_2 \dots P_8$).

---

## 5. Caveats / Residuals

- **Journal VoR novelty check required at Gate 3:** Primary source verified here is the 2013 arXiv preprint (`1306.0814.src`, *CONCUR 2013* version). Because the proof uses a standard Feferman–Vaught / MSO-type pigeonhole argument for unbounded path lengths between two poles, Gate 3 should carefully verify the *JCSS* 82(5):826–855 (2016) extended journal version (`doi:10.1016/j.jcss.2016.02.002`) and subsequent Carapelle–Kartzow–Lohrey / Bojańczyk–Toruńczyk literature up to Dec 2026 to confirm whether $\mathcal{Z} \notin \mathrm{EHomDef}(\mathrm{MSO})$ was proved in the 2016 journal version or later work.
- **Audit Label:** `"written proof, internally audited"`.
