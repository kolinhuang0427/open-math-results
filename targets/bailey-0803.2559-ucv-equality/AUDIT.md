# Audit Report — `bailey-0803.2559-ucv-equality`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/bailey-0803.2559-ucv-equality/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `3` minor cosmetic/edge-case notes `N1–N3`)
- **Verification label:** `written proof, internally audited` *(complete constructive reduction proving decidability and the finite model property for $\mathrm{UCV}^{=}$ via Lemmas 1–3 and Theorem 4.1 of Bailey–Dong–To `arXiv:0803.2559v1`; `verify.py` provides exact finite sanity checks of Lemmas 1–3)*
- **Gate 3 advisory:** Prior Gate 2 watchers are `watch-4` (`#2139`) and `watch-1` (Dec 22); route Gate 3 novelty verification to a disjoint watcher (`watch-2` or `watch-3`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/bailey-0803.2559-ucv-equality/TARGET.md` | `f44a6286447351c8dbb35f5ad2432feaccbf70db7e831a1f974ec6253a066e5d` |
| `targets/bailey-0803.2559-ucv-equality/PROOF.md` | `676796b726f6b1fed4e365b7cdbe0ace6464bf425b0918625637e144c4a7882e` |
| `targets/bailey-0803.2559-ucv-equality/verify.py` | `02d435bd0c293debdfcfd9ab746f1ba64f2d1f6ff93b84bd8f8eedf5ebb17c0d` |
| Primary arXiv source archive (`tools/.arxiv_cache/eprint/0803.2559.src`, containing `mvq.tex`, 2,487 lines, 2008-03-17) | `e482080c301f5f4873e270e890281ba71ccb7c44d35018ad29516622958ca740` |

---

## 1. Primary-Source Fidelity Check

Extracted and directly inspected `mvq.tex` inside `tools/.arxiv_cache/eprint/0803.2559.src` (James Bailey, Guozhu Dong, and Anthony Widjaja To, *"Logical Queries over Views: Decidability and Expressiveness"*, `arXiv:0803.2559v1`, 2008-03-17):

1. **Exact verbatim open problem verified (§8, `mvq.tex` L2455–2463):** Matches `TARGET.md:20–24` verbatim.
2. **Exact definitions verified (`mvq.tex` L267–336, L365–390, L533–556, L680–701):**
   - Finite relational vocabulary $\sigma$ (no constant symbols; fn. 2 notes straightforward extension with constants), non-empty universe $A$.
   - Equality-free, negation-free unary conjunctive views $V(x) \leftarrow R_1(u_1), \dots, R_k(u_k)$ over $\sigma$.
   - $\mathrm{UCV}(\sigma, \mathcal{V})$ built from atoms $V_i(x)$ using $\neg, \wedge, \exists x$; $\mathrm{UCV}^{=}(\sigma, \mathcal{V})$ additionally allows equality atoms $x = y$ in the first-order query part.
   - Theorem 4.1 (`th:fin_s`, `L680–687`) proves the bounded finite model property for equality-free $\mathrm{UCV}$, and Theorem 4.3 (`th:timecomp`, `L698–701`) proves decidability (in 2-NEXPTIME).
3. **Scope honesty:** Claims decidability and the finite model property for $\mathrm{UCV}^{=}$ (and explicitly disclaims tight complexity upper bounds).

---

## 2. Line-by-Line Mathematical Verification

### Preliminaries (`PROOF.md:21–31`)
- Empty view set $\mathcal{V} = \varnothing$ handled cleanly (pure equality sentence over non-empty domains, decidable by checking finite universes of size $1, \dots, \max(1, \mathrm{qr}(\Phi))$).
- For $\mathcal{V} \neq \varnothing$, $q := \max(1, \mathrm{qr}(\Phi)) \ge 1$ guarantees every non-empty $\sigma$-structure $\mathbf{D}$ induces a non-zero profile $\pi_{\mathbf{D}} : \mathcal{T} \to \{0, \dots, q\}$.

### Step 1: Lemma 1 (Monadic $\mathrm{FO}^{=}$ Profile Characterization, `PROOF.md:35–51`)
- Viewing $\Phi \in \mathrm{UCV}^{=}(\sigma, \mathcal{V})$ as a monadic $\mathrm{FO}(\mathcal{V}, =)$ sentence evaluated on $\Lambda(\mathbf{D}) = (D; V_1(\mathbf{D}), \dots, V_n(\mathbf{D}))$, $\mathbf{D} \models \Phi \iff \Lambda(\mathbf{D}) \models \Phi$.
- The $q$-round Ehrenfeucht–Fraïssé game between $\Lambda(\mathbf{D})$ and $\mathbf{J}_{\pi_{\mathbf{D}}}$ is airtight: in round $r \le q$, at most $r - 1 < q$ pebbles have been placed, so whenever Spoiler picks a fresh element of type $S$, either $c_S(\Lambda(\mathbf{D})) = c_S(\mathbf{J}_{\pi_{\mathbf{D}}}) < q$ (same remaining unpebbled count $\ge 1$) or both have $\ge q$ elements of type $S$ (at least $q - (r-1) \ge 1$ unpebbled elements remain), preserving equality and monadic types.
- Brute-force computability of $\Pi(\Phi)$ over at most $(q + 1)^{2^n} - 1$ profiles (each $\mathbf{J}_\pi$ of size $\le q \cdot 2^n$) is immediate.

### Step 2: Lemma 2 (Amalgamation-Retraction, `PROOF.md:55–88`)
- ($\Rightarrow$) Immediate since $q \ge 1$.
- ($\Leftarrow$) Given a weak realization $\mathbf{D}$ of $\pi$, $D = F \sqcup L$ where $F = \{a \in D : \mathrm{type}_{\mathbf{D}}(a) \in \mathcal{F}\}$ and $L = \{a \in D : \mathrm{type}_{\mathbf{D}}(a) \in \mathcal{I}\}$ (since $c_S(\mathbf{D}) = 0$ for all $S \in \mathcal{Z}$).
- If $L = \varnothing$, then $\mathcal{I} = \varnothing$ and $\mathbf{D}$ already realizes $\pi$.
- If $L \neq \varnothing$, $\mathbf{D}^{(q)}$ on $F \sqcup (L \times \{1, \dots, q\})$ is the $q$-fold amalgamation of $\mathbf{D}$ over $F$:
  - Retraction $\rho : \mathbf{D}^{(q)} \to \mathbf{D}$ is a homomorphism by condition (2).
  - Each section $\iota_j : \mathbf{D} \to \mathbf{D}^{(q)}$ ($1 \le j \le q$) is a homomorphism by conditions (1) and (2) (since $\rho \circ \iota_j = \mathrm{id}_D$ and all $L$-coordinates of $\iota_j(\bar a)$ carry copy index $j$).
  - Because equality-free, negation-free conjunctive queries $V_i \in \mathcal{V}$ are preserved under all homomorphisms (including non-injective $\rho$), picking $j = 1$ for $u \in F$ and $j$ equal to the copy index for $u = (x, j) \in L \times \{1, \dots, q\}$ gives $\iota_j(\rho(u)) = u$ and hence $\mathrm{type}_{\mathbf{D}^{(q)}}(u) = \mathrm{type}_{\mathbf{D}}(\rho(u))$ for every $u \in D^{(q)}$.
  - Counting preimages under $\rho$ gives $c_S(\mathbf{D}^{(q)}) = 0$ ($S \in \mathcal{Z}$), $c_S(\mathbf{D}^{(q)}) = \pi(S)$ ($S \in \mathcal{F}$), and $c_S(\mathbf{D}^{(q)}) = q \cdot c_S(\mathbf{D}) \ge q$ ($S \in \mathcal{I}$), with $|D^{(q)}| = |F| + q|L|$ finite iff $|D|$ is finite. Completely airtight.

### Step 3: Lemma 3 (Exact Finite-Set $F$-Absorption, `PROOF.md:90–137`)
- Fixing $F_0 = \{c_1, \dots, c_K\}$ ($K = \sum_{S \in \mathcal{F}} \pi(S)$) and $\theta : F_0 \to \mathcal{F}$ with $|\theta^{-1}(S)| = \pi(S)$ is without loss of generality up to isomorphism, because permuting $F_0$ is absorbed by enumerating all $\sigma$-structures $\mathbf{D}_F$ on $F_0$.
- Case $L = \varnothing$ occurs iff $\mathcal{I} = \varnothing$ (forcing $K \ge 1$, non-empty universe $F_0$), directly decidable by checking all finitely many $\mathbf{D}_F$ on $F_0$.
- Case $L \neq \varnothing$:
  - Bijection between $\sigma$-structures $\mathbf{D}$ on $F_0 \sqcup L$ extending $\mathbf{D}_F$ and $\widehat{\sigma}$-structures $\widehat{\mathbf{D}}$ on non-empty $L$ via $\bar u \in R_\alpha^{\widehat{\mathbf{D}}} \iff \mathrm{ins}_\alpha(\bar u) \in R^{\mathbf{D}}$ is exact and preserves finiteness ($|F_0 \sqcup L| = K + |L|$).
  - For every assignment $h : \mathrm{vars}(V_i) \to F_0 \sqcup L$, splitting $h$ uniquely into $(\beta, h_L)$ with $\beta : \mathrm{vars}(V_i) \to \{0, \dots, K\}$ and $h_L : \beta^{-1}(0) \to L$ handles repeated variables in atoms, variables not occurring in any atom (using $L \neq \varnothing$), and variables mapped to the same or distinct elements of $F_0$ or $L$ with exact precision.
  - Partitioning $\widehat{\gamma}_{i, \beta}$ into connected components $C_0, C_1, \dots, C_d$ over $Y_\beta = \beta^{-1}(0)$ ensures: (i) existential quantification over $Y_\beta$ distributes independently across components; (ii) every view $U_{i, \beta, s}(z_s)$ is a genuine **equality-free, negation-free, connected unary conjunctive view** over $\widehat{\sigma}$ whose head variable $z_s$ actually occurs in its body (matching every syntactic hypothesis of Bailey–Dong–To Theorem 4.1); and (iii) $\widehat{\Phi}_{\pi, \mathbf{D}_F}$ is a valid equality-free $\mathrm{UCV}(\widehat{\sigma}, \widehat{\mathcal{V}})$ sentence (after eliminating Boolean constants $\top, \bot$; see `N2`).
  - Checked all three conjuncts of $\widehat{\Phi}_{\pi, \mathbf{D}_F}$: enforces $\mathrm{type}_{\mathbf{D}}(c_t) = \theta(c_t)$ on $F_0$, forbids types in $\mathcal{Z} \cup \mathcal{F}$ on $L$, and enforces every $S \in \mathcal{I}$ occurs in $L$ (automatically unsatisfiable on $L \neq \varnothing$ when $\mathcal{I} = \varnothing$).

### Step 4: Synthesis (`PROOF.md:140–148`)
- Combining Lemmas 1–3 with Theorem 4.1 (`th:fin_s`) and Theorem 4.3 (`th:timecomp`) of `arXiv:0803.2559v1`: any infinite model $\mathbf{D} \models \Phi$ has $L \neq \varnothing$, yielding $\widehat{\mathbf{D}} \models \widehat{\Phi}_{\pi, \mathbf{D}_F}$; Theorem 4.1 gives a finite non-empty model $\widehat{\mathbf{D}}_{\mathrm{fin}}$ on $L_{\mathrm{fin}}$; Lemma 3 lifts to a finite weak realization on $F_0 \sqcup L_{\mathrm{fin}}$; Lemma 2 lifts to a finite realization of size $K + q|L_{\mathrm{fin}}|$; Lemma 1 gives a finite model of $\Phi$. Finiteness and computability of $\Pi(\Phi)$ and of the structures $\mathbf{D}_F$ give decidability of both unrestricted and finite satisfiability. Completely airtight.

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution
Command:
```text
.venv/bin/python -B -W error -u targets/bailey-0803.2559-ucv-equality/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
PASS: lemma1(phi1,phi2,size_up_to_8), lemma2(q=2,3,4,ternary+loop+isolated,neg_collapse), lemma3(g2=16,g3=512,ternary_K2=60), loop_vs_2cycle=OK
```
Pure stdlib, zero imports, zero floating-point or division operators.

### Independent Clean-Room Re-Verification
Ran an independent Python script testing corner cases not all combined in `verify.py` — including repeated variables `T(x,x,y)`, disconnected CQ components `T(x,x,y) & E(z,z)`, an unused quantified variable `w`, a head-absent view `V2(x) = exists y E(y,y)`, empty relations, and $K = 2$ constants across 26 structures plus $q = 3$ amalgamation-retraction:
```text
CLEANROOM_UCV_EQ_OK absorbed_26_complex=True amal_q3_exact=True
```

---

## 4. Non-Blocking Notes

- **`N1` (`TARGET.md:2`, `PROOF.md:3, 152`, minor bib nit):** The *ACM TOCL* **11**(2) (2010) journal version (`doi:10.1145/1656242.1656243`) is **Article 8** (not Article 9).
- **`N2` (`PROOF.md:97, 123`, minor corner-case phrasing nits):**
  - `PROOF.md:97`: *"if $K = 0$, $F_0 = \varnothing$ and there is a single empty choice $\mathbf{D}_F$"* assumes standard relational vocabularies with all arities $r \ge 1$ (if $0$-ary relation symbols are included, there are $2^{|\sigma_0|}$ finite truth assignments on $\varnothing$).
  - `PROOF.md:123`: *"or stand for $U(x) \vee \neg U(x)$ and $U(x) \wedge \neg U(x)$"* applies inside formulas with free variable $x$; inside closed sentences $\widehat{B}_{i, t}$ one writes $\exists x (U(x) \vee \neg U(x))$, or simply applies standard syntactic elimination of $\top, \bot$ over non-empty domains (as also stated on `PROOF.md:123`).
- **`N3` (`verify.py:392`, cosmetic dead variable):** Unused local variable `st_ntri` with an inline `# wait:` comment; does not affect any check.
