# Blind Pro R1 Audit: `madelaine-1210.6893-single-binary`

- **Auditor:** `audit-3` (independent Pro R1, strictly blind — `notes/` and prior board messages unread)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Blocking Issues:** `0`
- **Cosmetic / Minor Nits:** `4` (`N1–N4`, non-blocking)
- **Primary Source Verified:** `arXiv:1210.6893v1` (Florent R. Madelaine & Barnaby D. Martin, *On the Complexity of the Model Checking Problem*, submitted Oct 25, 2012; single arXiv version), local cache `tools/.arxiv_cache/eprint/1210.6893.src` (`MMtetra.tex:3593–3603`, `Proposition~\ref{prop:hard}` `MMtetra.tex:3619–3626`, `Theorem~\ref{tetrachotomy}` `MMtetra.tex:2645–2686`, `Proposition~\ref{prop:easy-L}` `MMtetra.tex:3607–3618`, and `§2.1`/`§2.4` `MMtetra.tex:622–630, 1041–1128`).

## 1. File Provenance (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/madelaine-1210.6893-single-binary/TARGET.md` | `fba2f9218a8ff30b8e3996f4bb157d8061ebb68c3d2cff06db1b57deb26700ac` |
| `targets/madelaine-1210.6893-single-binary/PROOF.md` | `98a51b318fab12492f00c485206fddf9b6465b56860a8379cd66e7d076725bbf` |
| `targets/madelaine-1210.6893-single-binary/verify.py` | `7240298c92014e43eb7813fa7b40bbc385c44e96d64424edf404ff4f281eb44f` |
| `tools/.arxiv_cache/eprint/1210.6893.src` | `c8a4be784d188f2edd7ed5bf881e75194d99ff707ac0027f589a91629a85c017` |

## 2. Verbatim Statement Fidelity & L15 Completeness

- **Verbatim quote check:** `TARGET.md:L14` reproduces `MMtetra.tex:3593–3603` word-for-word (including `"principle result"` and `"(the unaries are for convenience, but it is not clear whether a single binary suffices)"`), and accurately summarizes `Proposition~\ref{prop:hard}` (`MMtetra.tex:3619–3625`).
- **Structure/signature conventions:** By `MMtetra.tex:622–630`, finite $\sigma$-structures over a single binary predicate $\sigma = \{R\}$ are arbitrary finite domains $D$ with $R \subseteq D \times D$ (directed graphs with self-loops allowed), and complements are set-theoretic $R^{\overline{\mathcal{D}}} = D^2 \setminus R^{\mathcal{D}}$ including self-loops. The definitions of shop, preservation ($\shE(\mathcal{D})$), `A`-shop, `E`-shop, and $\{u\}$-$\{x\}$-shop in `PROOF.md` §1 match `MMtetra.tex:1041–1128, 2641–2644, 3607–3618` exactly.
- **`CHARTER.md` L15 completeness:** **Fully satisfied.** The proof completely settles the open question of `MMtetra.tex:3601–3603` for the exact fixed signature $\sigma = \{R\}$ (one binary predicate, zero unary predicates): all four decision questions in `Proposition~\ref{prop:hard}` (`in NP`, `NP-complete`, `in co-NP`, `co-NP-complete`) are $\mathsf{NP}$-complete, `"is PSPACE-complete?"` is $\mathsf{coNP}$-complete, and the four-way meta-problem is $\mathsf{NP}$-hard (and $\mathsf{coNP}$-hard). No restricted subcase or partial progress is substituted for the full question. (Restrictions to loopless or symmetric/undirected binary relations were not asked in the primary source and are not claimed.)
- **Journal VoR check note for G3:** `TARGET.md` notes the published 2018 journal version (*SIAM J. Comput.* 47(3):769–797, `doi:10.1137/140965715`) could not be fetched directly at screening time; disjoint Gate 3 (`excl. G2 watch-1`) should verify whether the 2018 VoR or author preprints left §Meta-Problem's single-binary question open.

## 3. Adversarial Proof Audit (`PROOF.md`)

Every lemma, preprocessing step, edge family, and implication was checked from first principles:

1. **Lemma 1 (Smooth `E`-shop characterization):** Airtight.
   - $(\Leftarrow)$ $f(x) = \{c, x\}$ is total, surjective, has $f^{-1}(c) = D$, and preserves $R$ on all four pairs $(x,y),(c,y),(x,c),(c,c)$ whenever $c \in \mathrm{InUniv}(\mathcal{D}) \cap \mathrm{OutUniv}(\mathcal{D})$.
   - $(\Rightarrow)$ Surjectivity + smoothness directly force $(c, b) \in R$ and $(a, c) \in R$ for all $a, b \in D$.
2. **Lemma 2 (Complement duality):** Airtight. For any shop $f$, $f^{-1}$ is a shop (`MMtetra.tex:1066`), contrapositive preservation gives $f \in \shE(\mathcal{D}) \iff f^{-1} \in \shE(\overline{\mathcal{D}})$, and $f(u) = D \iff (f^{-1})^{-1}(u) = D$ exchanges `A`-shops and `E`-shops.
3. **§2 Preprocessing & Digraph $\mathcal{D}_G$ (`|D| = |V| + 8`):** Airtight.
   - Replacing loopy $G$ with $K_4$, deleting isolated vertices, and replacing edgeless loopless graphs (including $V = \emptyset$) with $K_2$ runs in polynomial time, preserves $3$-colorability in every degenerate case, and guarantees $G$ is loopless, $|E_G| \ge 1$, and $\delta(G) \ge 1$.
   - Independent computation of $\mathrm{Out}(x)$ and $\mathrm{In}(x)$ from edge families (1)–(8) confirms exact reversal symmetry $\tau = (t\ s)(a\ w)$ (fixing $u, 0, 1, 2$ and $V$), $\mathrm{Out}(t) = \{t, 0, 1, 2\}$, $\mathrm{In}(s) = \{s, 0, 1, 2\}$, and $R \cap \{0, 1, 2\}^2 = \{(i, j) : i \neq j\}$.
4. **Claim 1 ($\mathrm{InUniv} = \{t\}$, $\mathrm{OutUniv} = \{s\}$, smooth, no `E`-shop):** Airtight. Every $x \in D$ has $(s, x), (x, t) \in R$; $(t, y) \notin R$ for $y \notin \{t, 0, 1, 2\}$, $(x, s) \notin R$ for $x \notin \{s, 0, 1, 2\}$, and $(i, i) \notin R$ for $i \in \{0, 1, 2\}$. Thus $\mathrm{InUniv} \cap \mathrm{OutUniv} = \{t\} \cap \{s\} = \emptyset$, so Lemma 1 eliminates all `E`-shops.
5. **Claim 2 ($\mathcal{D}_G$ has an `A`-shop $\iff$ $G$ is $3$-colorable):** Airtight.
   - $(\Leftarrow)$ Direct check on all eight families (1)–(8) confirms $f(u)=D, f(a)=f(t)=\{t\}, f(w)=f(s)=\{s\}, f(i)=\{i\}, f(v)=\{c(v)\}$ is a preserving `A`-shop.
   - $(\Rightarrow)$ Every $u' \neq u$ is cleanly refuted: $u' \in \{t, s\}$ via self-loop $(u', u') \in R$ vs $(t, s) \notin R$; $u' \in \{0, 1, 2\}$ via bidirectional $K_3$ edge forcing $f(j) = \{t\} = \{s\}$; $u' \in V$ via $\delta(G) \ge 1$ forcing $f(v') = \{t\} = \{s\}$; $u' \in \{a, w\}$ via `PROOF.md`'s chain to a loop on $\{0, 1, 2\}$ (and even more directly via the self-loops $(a, a), (w, w) \in R$). At $u' = u$, $(u, a)$ and $(w, u)$ force $f(a)=\{t\}, f(w)=\{s\}$, whence $(a, v)$ and $(v, w)$ trap $\emptyset \neq f(v) \subseteq \mathrm{Out}(t) \cap \mathrm{In}(s) = \{0, 1, 2\}$ for every $v \in V$, and any selection $c(v) \in f(v)$ is a proper $3$-coloring of $G$.
6. **§5 Main Theorem:** Airtight via `Theorem~\ref{tetrachotomy}`, `Proposition~\ref{prop:easy-L}`, Claims 1–2, and Lemma 2 on $\mathcal{D}_G$ and $\overline{\mathcal{D}_G}$.

## 4. Verification Command, AST Audit & Clean-Room Stress Tests

- **Exact command executed verbatim:**
  ```bash
  .venv/bin/python -B -W error -u targets/madelaine-1210.6893-single-binary/verify.py
  ```
  **Result:** Exit `0`, empty stderr, `OK: all 9 digraph reductions passed exhaustive A-shop/E-shop verification.`
- **External AST audit of `verify.py`:** Zero imports (`imports=[]`), `0` float/complex literals, `0` `/`, `0` `//`, `0` `**`, `13` assertions, trailing newline present. Line-by-line review confirms `has_A_shop_at` is an exact sound-and-complete solver (the singleton-outside-center reduction is provably lossless).
- **Independent clean-room verification (`CLEAN_ROOM_MADELAINE_ALL_OK`):**
  1. Brute-forced **all `512/512` 3-vertex digraphs $\times$ all `265` shops** (including all multi-valued non-singleton shops), confirming Lemma 1, Lemma 2, and exact losslessness of the singleton-outside-center reduction with zero discrepancies.
  2. Independently built preprocessing + $\mathcal{D}_G$ + reversal symmetry check + direct `{u}-{x}`-shop check + **direct non-complemented `E`-shop search** across **33 graphs** (empty, 1 & 3 isolated vertices, `K2+iso`, `K4+iso`, self-loop, `K3+loop`, `C4`, `C7`, `W4`, Moser spindle, Petersen, triangle-free 4-chromatic Grötzsch $M_4$ with $|D|=19$, and 20 random graphs on 6–9 vertices) — 33/33 matched $3$-colorability with unique center $u$, no `E`-shop on $\mathcal{D}_G$, no `A`-shop on $\overline{\mathcal{D}_G}$, and no `{u}-{x}`-shop on either.
  3. **Negative ablation checks:** confirmed that omitting isolated-vertex deletion creates a spurious `A`-shop at the isolated vertex on $K_4 \sqcup \{v_0\}$, and omitting the self-loops $(a, a), (w, w)$ creates spurious `A`-shops at $a, w$ on $K_4$. Both ingredients in `PROOF.md` are strictly necessary.

## 5. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md:L116` — `$O(|D|^2)$` shop verification bound):** Echoing `MMtetra.tex:3604`, `PROOF.md` writes that edge preservation of a guessed shop is verified in $O(|D|^2)$ time. That bound holds literally when guessing a *singleton-outside-$u$* `A`-shop (or complement-dual `E`-shop) with precomputed $\mathrm{InUniv}/\mathrm{OutUniv}$, whereas verifying an arbitrary multi-valued shop takes $O(|D|^3)$–$O(|D|^4)$ in standard RAM/TM models; either way verification is polynomial-time and $\mathsf{NP}$/$\mathsf{coNP}$ membership is unaffected.
- **`N2` (`PROOF.md:L103–104` — $u' \in \{a, w\}$ proof length):** Both chains in L103–104 are completely valid, though because $(a, a), (w, w) \in R$, $u' \in \{a, w\}$ is already refuted in one line by the same self-loop argument as $u' \in \{t, s\}$.
- **`N3` (`PROOF.md:L122–123`, `TARGET.md:L37` — 4-way $\mathsf{coNP}$-hardness & implicit complexity-class separation):** Under the 1-query reduction convention of `MMtetra.tex:3675–3681`, $\mathcal{D}_G$ alone already implies both $\mathsf{NP}$-hardness (`NP-complete`) and $\mathsf{coNP}$-hardness (`PSPACE-complete`) of the 4-way meta-problem (while $\overline{\mathcal{D}_G}$ is needed specifically for `"in coNP?"` and `"coNP-complete?"`). Also, matching `MMtetra.tex:3619–3637`, complexity-class phrasing relies on standard separations ($\mathsf{L} \neq \mathsf{NP}$, $\mathsf{NP} \neq \mathsf{coNP}$, $\mathsf{NP} \neq \mathsf{PSPACE}$), whereas the algebraic tetrachotomy-class formulation (`Case I/II/III/IV`) holds unconditionally.
- **`N4` (`verify.py:L211–225`, `TARGET.md`):** `verify.py`'s `has_E_shop_at` uses Lemma 2 complement duality rather than direct `E`-shop search and omits degenerate preprocessing / triangle-free 4-chromatic tests (all covered in our clean-room audit above); `TARGET.md` omits a SHA-256 table.
