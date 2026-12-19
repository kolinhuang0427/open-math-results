# Blind Audit Report: `bodirsky-2510.09128-sp-csp-undecidable`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary sources `arXiv:2510.09128v2` and `arXiv:1903.11932v4` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against both primary sources:

1. **Bodirsky & Guzmán-Pro, *"A CSP approach to Graph Sandwich Problems"*, `arXiv:2510.09128v2` (`GSP_arxiv_update.tex`, Dec 10, 2026):**
   - **Definitions (`L570–629, L750–753`):** twins = false twins ($uv \notin E, N_G(u) = N_G(v)$), blow-ups, split blow-ups, and point-determining graphs (no pair of twins; `Forb(F)` preserved under blow-ups for point-determining `F`).
   - **Proposition 3 (`prop:SP->CSP`, `L669–680`):** For a nonempty class $\mathcal{C}$ of finite graphs, $\mathrm{SP}(\mathcal{C}) = \mathrm{CSP}(V, B, R)$ for some $2$-edge-coloured graph $(V, B, R)$ $\iff$ $\mathrm{SP}(\mathcal{C}) = \mathrm{CSP}(H^*) = \mathrm{injCSP}(H^*)$ for some graph $H$ $\iff$ $\mathcal{C}$ is hereditary, has the JEP, and is preserved under split blow-ups.
   - **§10 Open Problem 2 (`L2309`):** *"Is there an algorithm that decides for a given finite set of finite graphs whether the graph sandwich problem for the class $\mathcal{C}$ of $\mathcal{F}$-free graphs is a CSP? Braunfeld showed that given a finite set of finite graphs $\mathcal{F}$, it is undecidable whether the class of $\mathcal{F}$-free graphs has the JEP; hence, by our results, it suffices to verify that the undecidability result of Braunfeld works when restricted to point determining graphs."*
2. **Braunfeld, *"The undecidability of joint embedding and joint homomorphism for hereditary graph classes"*, *DMTCS* 21 (2019), `arXiv:1903.11932v4`:**
   - Verified §§3–4 (`L390–733`): $11$ non-dummy predicates ($O^0, O^1, P'^0, P'^1, G^0, G^1, T^1, C_1, C_2, C_3, C_4$) plus $1$ dummy colour ($k = 12$), wheel antichain $G_i = W_{2i+5}$ ($n_i = 2i+5 \ge 7$), $\wedge$/$\vee$ encoding, $\mathcal{H}_1, \mathcal{H}_2$, completion lemma (`L682`), and transfer lemma (`lemma:transfer`, `L701`).
   - Verified that `PROOF.md`'s constraint (12) genuinely closes a real triangle-freedom edge case in Braunfeld `L730`: Braunfeld's constraints (5)–(6) do not forbid an edge $t E t'$ between two $T^1$-vertices of the same type $j$ belonging to distinct tile sets $h, h' \in G^1$, which would create a triangle $(g, t, t')$ in $C$ if $h$ and $h'$ share the coordinates of $g$. Constraint (12) forbids same-type $T^1$–$T^1$ edges and non-dummy $K_3$'s without touching the dummy colour $k = 12$, preserving all hypotheses of Braunfeld's completion/transfer lemmas.
3. **Scope Honesty:** `TARGET.md` honestly excludes Question 1 ($\mathsf{NP}$-intermediate $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$), Question 3 (tractability problem), and restricting $\mathcal{F}$ to *connected* point-determining graphs (since `c:8` introduces disconnected forbidden graphs).

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Lemma 1.2 (`L14–29`) | False-Twin Collapse Lemma: $\overline{G}$ point-determining, induced in $G$, $\pi_G \circ \alpha$ induced for PD $H$, $G \in \mathrm{Forb}(\mathcal{F}) \iff \overline{G} \in \mathrm{Forb}(\mathcal{F})$, blow-up invariance | **PASS.** Every part is airtight. In particular, adding a false twin $u'$ to $u$ never merges distinct $\sim_G$-classes and preserves existing classes identically, so $\overline{G'} \cong \overline{G}$ holds strictly. |
| §1 Lemma 1.3 (`L31–53`) | Distinguishing-Vertex Lemma: $\mathcal{H}_1^{\mathrm{pd}+}(K, R) = \mathcal{H}_1^{\mathrm{pd}}(K, R) \cup \mathcal{E}(K)$ consists of PD graphs, matches $\mathcal{H}_1(K, R)$ on PD host graphs, and embeds $\mathcal{H}_1(K, R)$ | **PASS.** Checked all 6 vertex-pair cases in $F_{v, S}$ (`L41–49`): every distinct pair in $V(K) \cup \{x, w\}$ has distinct neighborhoods. In (2), when $F = G[H \cup \{x\}]$ fails PD, the unique twin pair is $\{x, v\}$ ($v \in H$), and a distinguishing vertex $w \in V(G) \setminus (H \cup \{x\})$ (existing since $G$ is PD) produces an induced copy of $F_{v', S} \in \mathcal{E}(K)$ after swapping $x \leftrightarrow v$ if $wv \in E(G)$. Completely rigorous. |
| §2 Braunfeld + Patch (12) & Lemma 2.1 (`L57–98`) | Constraint (12) preserves $A^*, B^* \in \mathcal{G}_\mathcal{T}^*$, joint embedding $C \in \mathcal{G}_\mathcal{T}^*$, and Braunfeld Lemma 4.8/4.9 hypotheses; all graphs in $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ and $\widehat{\mathcal{C}_k}$ are PD with $\ge 8$ vertices | **PASS.** Verified $A^*, B^*$ are triangle-free with only consecutive-type edges inside each $T^1$-path; any new triangle $(g, t, z)$ in $C$ uses a new edge from $z$ to one of $\{g, t\}$, forcing $z$ to be non-dummy ($z \in G^0$ violating (10) or $z \in T^1$ of type $\theta_*(g)$ violating (12)), which also rules out any new copy of $G_i$ (even containing dummy vertices!) since every edge of $W_{2i+5}$ lies in a triangle. Verified PD of $W_{2i+5}$ ($n_i \ge 7 > 4$), $\widehat{H}$ (all 4 cases), and $\mathcal{H}_2$ (shared hub deg $\ge 14 > 3$, disjoint rims of size $\ge 7$). |
| §3 Theorem 3.1 (`L103–120`) | Point-determining JEP undecidability ($\mathrm{JEP}(\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})) \iff \mathrm{JEP}(\mathrm{Forb}(\mathcal{F}_\mathcal{T}))$) | **PASS.** $(\star)$ and $(\star\star)$ follow directly from Lemma 1.3(2)–(3) and Lemma 2.1(1). ($\Leftarrow$): collapse $A, B \to \overline{A}, \overline{B} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T})$, jointly embed in $C \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}) \subseteq \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$, blow up each $z \in V(C)$ to independent set $I_z$ of size $s(z)$ to embed $A, B$ as induced subgraphs of $\widetilde{C} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ (Lemma 1.2(4)). ($\Rightarrow$): for $A, B \in \mathcal{G}_\mathcal{T}^*$, $\widehat{A}, \widehat{B} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}) \subseteq \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ embed in $C \in \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$; collapsing gives $\widehat{A}, \widehat{B} \hookrightarrow \overline{C} \in \mathrm{Forb}(\mathcal{F}_\mathcal{T})$ (Lemma 1.2(2) + Lemma 2.1(2) + $(\star)$), whence Braunfeld's completion $\overline{C}^+ \in \widehat{\mathcal{G}_\mathcal{T}^*}$ gives $\vee(\overline{C}^+) \in \mathcal{G}_\mathcal{T}^*$ embedding $A, B$. |
| §3 Theorem 3.2 (`L121–128`) | Undecidability of whether $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$ is a CSP (answers `2510.09128v2` §10 Q2) | **PASS.** For every $\mathcal{T}$, $\mathcal{C} = \mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ is nonempty ($K_1 \in \mathcal{C}$ since $|V(F)| \ge 8$), hereditary, and preserved under blow-ups (hence split blow-ups). By Proposition 3 (`prop:SP->CSP`, also cleanly re-proved inline in `L125`), $\mathrm{SP}(\mathcal{C})$ is a CSP iff $\mathcal{C}$ has the JEP, which is undecidable by Theorem 3.1. |

*Minor non-blocking citation/notation notes (zero impact on mathematical validity):*
1. `PROOF.md` L8 cites "Remark 1" of `2510.09128v2` for twins/point-determining; in `GSP_arxiv_update.tex`, Remark 1 is L582 (`rmk:injCSP`), while twins are defined at L586–588 and point-determining at L750–751.
2. `PROOF.md` L6, L59, L62, L65 cite `arXiv:1903.11932v2` and use separate lemma numbers 4.4–4.9 & Thm 4.11, whereas the exact line numbers (`L683, L696, L728, L730`) and labels (`lemma:transfer`) match the published *DMTCS* 2019 `arXiv:1903.11932v4` (where definitions and lemmas share a single counter: Lemmas 4.5, 4.7, 4.8, 4.10, 4.13, 4.14 and Theorem 4.17).
3. `PROOF.md` L81 states Lemma 2.1(2) for $H \in \mathcal{C}_k^*$ while its proof applies verbatim to all single-coloured $H \in \mathcal{C}_k$ (as explicitly noted in L97).

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_bodirsky.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 1.2:** Verified quotient point-determination and exact blow-up invariance $\overline{G'} = \overline{G}$ on $150$ random graphs + iterative twin blow-ups.
- **Lemma 1.3:** Exhaustively checked all $1{,}024$ distinguishing extensions $F_{v, S} \in \mathcal{E}(W_7)$ and all $5{,}120$ extensions $F_{v, S} \in \mathcal{E}(W_9)$ (100% strictly point-determining, all intersecting rim), plus all $254$ graphs in $\mathcal{H}_1(W_7, R_1)$ (confirming ONLY the $8$ exact twin extensions are non-PD).
- **Lemma 2.1:** Verified all $78$ free joins in $\mathcal{H}_2$ ($1 \le i \le j \le 12$) and $30$ diverse $\widehat{H}$ graphs (including twin-heavy/disconnected/wheel bases) are strictly point-determining with $\ge 8$ vertices.
- **Constraint (12):** Exhaustively verified across $176$ valid two-factor configurations that Braunfeld's cross-factor edges create **zero** triangles under constraints (10) + (12).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/bodirsky-2510.09128-sp-csp-undecidable/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (pure stdlib `int`, zero floats).

---

## 5. Verdict

**Verdict: PASS.** The proof completely and unconditionally establishes point-determining JEP undecidability (Theorem 3.1) and answers Open Problem 2 of Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2` §10 L2309) in the negative (Theorem 3.2), while also closing the minor triangle-freedom edge case in Braunfeld (`arXiv:1903.11932` L730).
