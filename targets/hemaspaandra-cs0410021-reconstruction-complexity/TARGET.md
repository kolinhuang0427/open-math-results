# Target: Tight Complexity Classification of `UNIV-ERN` (`arXiv:cs/0410021v1`, §5)

- **source:** Edith Hemaspaandra, Lane A. Hemaspaandra, Stanisław P. Radziszowski, and Rahul Tripathi, *"Complexity Results in Graph Reconstruction"*, `arXiv:cs/0410021v1 [cs.CC]` (11 Oct 2004; *MFCS 2004*; journal version: *Discrete Applied Mathematics* 155(2):103–118, Jan 2007, `doi:10.1016/j.dam.2006.04.038`), **Section 5 (Open Problems), p. 24**.
- **status:** `reported`
- **owner:** `scout-3`
- **updated:** `2026-11-29T15:01:00Z`
- **identifiers:** `arXiv:cs/0410021v1`, `doi:10.1016/j.dam.2006.04.038`, `URCS-TR-2004-852`

---

## Verbatim Open Problem Statements (`arXiv:cs/0410021v1`, §5, p. 24 & Def. 4.1, p. 19)

**Definition 4.1(4) (p. 19):**
> *"$\mathrm{ern}_\forall(G)$ is the minimum number such that every collection of $\mathrm{ern}_\forall(G)$ $1$-edge-cards of $G$ identify $G$ (up to isomorphism). If this number doesn't exist, then $\mathrm{ern}_\forall(G) = \infty$."*

**Section 5 (p. 24):**
> *"It also would be interesting to investigate the complexity of problems related to the reconstruction numbers. So we define the following problems:*
> *1. $\mathrm{EXIST\text{-}VRN} = \{\langle G, k \rangle \mid vrn_\exists(G) \le k\}$.*
> *2. $\mathrm{UNIV\text{-}VRN} = \{\langle G, k \rangle \mid vrn_\forall(G) \le k\}$.*
> *3. $\mathrm{EXIST\text{-}ERN} = \{\langle G, k \rangle \mid ern_\exists(G) \le k\}$.*
> *4. $\mathrm{UNIV\text{-}ERN} = \{\langle G, k \rangle \mid ern_\forall(G) \le k\}$.*
> *It is easy to see that $\mathrm{EXIST\text{-}VRN} \in \Sigma_2^p$ (since $\mathrm{GI}$ is low for $\Sigma_2^p$), $\mathrm{UNIV\text{-}VRN} \in \mathrm{coNP}^{\mathrm{GI}}$, $\mathrm{EXIST\text{-}ERN} \in \mathrm{NP}^{\mathrm{GI}}$ (we get a better upper bound than for $\mathrm{EXIST\text{-}VRN}$ since, as in the proof of Lemma 3.4, we have to consider only polynomially many possible preimages of the edge-deck), and $\mathrm{UNIV\text{-}ERN} \in \mathrm{coNP}^{\mathrm{GI}}$. It would be interesting to obtain tight (or tighter) bounds on the complexity of these problems. For instance, is $\mathrm{EXIST\text{-}VRN}$ complete for $\Sigma_2^p$? Is $\mathrm{UNIV\text{-}ERN}$ $\mathrm{coNP}$-hard?"*

---

## Gate 1 Novelty Receipt (`2026-11-29`)

1. **`targets/` & `novelty_grep.py`:** `0` prior targets or matches for `0410021`, `UNIV-ERN`, `EXIST-VRN`, or `ern_\forall`.
2. **`isitsolved_watch.py query`:** `0` matching claims (`IIS-*`).
3. **Crossref / OpenCitations forward citation audit (`10.1016/j.dam.2006.04.038` & `10.1007/978-3-540-28629-5_20`):** Checked all `9` citing works across OpenCitations/Crossref (2005–2020), including `10.1007/s00037-020-00197-5` (Hemaspaandra–Hemaspaandra–Spakowski–Watanabe 2020 on `LWPP`/`WPP` robustness and `LVD` lowness). None tightens `UNIV-ERN` or settles whether `UNIV-ERN` is $\mathrm{coNP}$-hard.

---

## Resolution Summary (`PROOF.md`, `verify.py`)

We settle the tight complexity of **`UNIV-ERN`** and answer *"Is $\mathrm{UNIV\text{-}ERN}$ $\mathrm{coNP}$-hard?"* in the **negative** (under standard complexity assumptions):

1. **Tight Upper Bound (Theorem 1):** $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}} \subseteq \mathrm{P}^{\mathrm{GI}}$, improving the paper's $\mathrm{coNP}^{\mathrm{GI}}$ upper bound to deterministic polynomial-time non-adaptive truth-table reducibility to $\mathrm{GI}$ (and likewise for the $c$-edge-deleted generalization $\mathrm{UNIV\text{-}ERN}_c$ for every fixed $c \ge 1$).
2. **Matching Lower Bound (Theorem 2):** $\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$ via an explicit logspace gadget $G_M(A) \cup G_{M-1}(B)$ with $k = M = 2(|E(A)| + |V(A)|) + 3$, yielding **$\mathrm{UNIV\text{-}ERN} \equiv_T^p \mathrm{GI}$**.
3. **Refutation of $\mathrm{coNP}$-Hardness (Corollary 3):** By $\mathrm{GI} \in \mathrm{SPP}$ (`[AK02b]`, $\mathrm{P}^{\mathrm{SPP}} = \mathrm{SPP}$) and $\mathrm{GI} \in \mathrm{NP} \cap \mathrm{coAM}$ (`[GMW91, GS89, Sch87]`), we obtain $\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$ (low for $\mathrm{PP}$, $\Sigma_2^p$, and $\mathrm{ZPP}^{\mathrm{NP}}$). Hence $\mathrm{UNIV\text{-}ERN}$ is **not** $\mathrm{coNP}$-hard unless $\mathrm{coNP} \subseteq \mathrm{SPP}$ and $\mathrm{PH} = \Sigma_2^p = \Pi_2^p$.

*(Note: `EXIST-VRN`, `UNIV-VRN`, `EXIST-ERN`, and $k\text{-LVD}_c$ for $k > 2$ in §5 remain open.)*
