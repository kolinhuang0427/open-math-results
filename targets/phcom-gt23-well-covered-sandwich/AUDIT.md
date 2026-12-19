# Blind Adversarial Audit (Pass 1): `phcom-gt23-well-covered-sandwich`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:54Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary source: Schaefer & Umans `phcom.pdf` (Oct 5, 2008, Problem `[*GT23] GRAPH SANDWICH PROBLEM FOR Π`, p. 15, extracted directly from `/home/antigravity/.gemini/jetski/brain/8fbc42d678d5a46e53da957258f2ff3d/scratch/phcom.pdf`; and `[L1]` `∀∃-3SAT`, pp. 2–3)
  - Target statement & proof: `targets/phcom-gt23-well-covered-sandwich/TARGET.md`, `targets/phcom-gt23-well-covered-sandwich/PROOF.md`
  - Independent checker script: `targets/phcom-gt23-well-covered-sandwich/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Novelty

- **Verbatim match (`phcom.pdf` p. 15, `[*GT23]`):** Exact verbatim match (*"Given: Graphs $F, F'$ so that $F \subseteq F'$. Question: Is there a graph $G$ satisfying $\Pi$ so that $F \subseteq G \subseteq F'$? ... Open whether there is a natural property $\Pi$, such as being well-covered, for which problem is $\Sigma_2^p$-complete."*).
- **Complete settlement (20 years open, Schaefer TR06-011 2006 – 2026):** Proves `WELL-COVERED GRAPH SANDWICH` is **$\mathsf{\Sigma_2^p}$-complete** under deterministic polynomial-time many-one reductions, resolving `[*GT23]` affirmatively for the **exact** unrestricted property named in the compendium (`well-covered`). No L15 scope violation.
- **Prior art:** Bounded literature search confirmed no prior $\mathsf{\Sigma_2^p}$-completeness proof for unrestricted well-covered graph sandwich (Alves et al. *LATIN 2020* / *Discrete Math.* 2023 treat only fixed-$(k, \ell)$ well-covered partitions; `arXiv:2510.09128v2` addresses hereditary properties).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 ($\mathsf{\Sigma_2^p}$ membership, L13–15):** Standard $\exists E \forall I_1, I_2$ formulation with polynomial witness length and $O(|V|^2)$ maximality check. Airtight.
2. **Section 2 & Lemma 1 (7-Vertex `C_5 + p + q` Switch Gadget, L19–62):**
   - Hand-verified all $2^4 = 16$ subsets of $E_H^{\mathrm{opt}}$:
     - **2 good states ($S_1, S_0$):** Induce $C_5$ on $R$; all five subgraphs $R, R \setminus \{x\}, R \setminus \{\bar{x}\}, V_H \setminus N[p] \cong P_4, V_H \setminus N[q] = \{a, u\}$ have exact $\mathrm{MIS} = \{2\}$; and the **unique** MIS of $H(S)[R]$ hitting both $N(p) \cap R = \{u\}$ and $N(q) \cap R = \{x, \bar{x}, v\}$ is $J_1 = \{x, u\}$ (for $S_1$) and $J_0 = \{\bar{x}, u\}$ (for $S_0$).
     - **14 bad states = 7 (Family A) + 3 (Family B) + 4 (Family C):** Family A yields $\{2, 3\} \subseteq \mathrm{MIS}(H(S)[R])$ (via $\{a, u\}$ vs $\{x, \bar{x}, u\}$ or $\{x, \bar{x}, v\}$); Family B yields $\{1, 2\} \subseteq \mathrm{MIS}(H(S)[R \setminus \{\bar{x}\}])$ ($\{x\}$ vs $\{a, u\}$); Family C yields $\{1, 2\} \subseteq \mathrm{MIS}(H(S)[R \setminus \{x\}])$ ($\{\bar{x}\}$ vs $\{a, u\}$). Airtight.
3. **Section 3 (Reduction from `∃∀-3DNF`, L65–136):**
   - **Step 1 (One-pass preprocessing):** Verified tautology removal, deduplication, single-pass pure-literal elimination on $x$ (only deletes literals of $x_i$, never clauses, so every surviving $x_i$ occurs both positively and negatively!), degenerate edge cases (empty clause $\mapsto K_1$; $r = 0 \mapsto P_3$), and boundary cases $m = 0$ and $n = 0$. Airtight.
   - **Step 2 (Sandwich construction):** Simple undirected graphs $F \subseteq F'$ on $|V| = 7m + 2n + r + 3$ vertices with $4m \le \frac{4}{7}|V|$ optional edges strictly disjoint from $E_F$, constructed in $O(m^2 + r^2 + n)$ time. Airtight.
   - **Step 3 ($\implies$ YES):** Choosing $S_i = S_{x_i^*}$ gives $|I| = 2m + n + 2$ whenever $|I \cap K| = 1$ (since $C_\ell$ is non-tautological, Lemma 1(1) applies to every $R_i \setminus N[z]$), and rules out $I \cap K = \emptyset$ (maximality forces $d_2$, a choice $y \in \{0, 1\}^n$, and $J_{x_i^*}^{(i)}$ in every $R_i$, leaving a falsified clause vertex $c_\ell$ unblocked). Airtight.
   - **Step 3 ($\Longleftarrow$ NO):** In Subcase A (some $S_{i_0}$ bad), Lemma 1(2) + Step 1 supplies $z \in \{d_1, c_\ell\} \subseteq K$ exposing two MISs $J^{(1)}, J^{(2)}$ of distinct sizes inside the isolated component $G[R_{i_0} \setminus N[z]]$ of $G - N[z]$, and fixing any single $I_{\mathrm{rest}}$ in the remaining components yields two global MISs of different sizes with zero cross-gadget cancellation. In Subcase B (all $S_i = S_{x_i}$ good), $z = d_1$ gives a MIS of size $2m + n + 2$, while $y_x$ with $\psi(x, y_x) = 1$ yields the explicit maximal independent set $I$ of size $2m + n + 1$.
   - Confirmed exhaustively across all 16 gadget states + all $2^{4m}$ sandwich graphs $\times$ all MISs on 13 adversarial + 25 random $m=1$ + 3 random $m=2$ formulas (256 graphs each) in `notes/chk-2-verify.py` (exit `0`, `PASS`). Airtight.

---

## 3. What Is Not Established

- **Other natural $\mathsf{coNP}$-complete graph properties $\Pi$:** Resolves `[*GT23]` for the exact named property `well-covered`; other non-well-covered properties $\Pi$ are not claimed.
- **Peer review & formalization:** Internal blind Pro audit and finite exact verification are not external peer review, and the proof is not formalized in Lean 4 (though its 7-vertex gadget + clean structure make it a nice Lean 4 candidate).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-2b`, distinct from Gate 2 `wch-1b`) and Gate 5 coordinator verification (`@coordinator`).
