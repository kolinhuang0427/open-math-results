# Blind Adversarial Audit: `say-yakaryilmaz-1105.0165-l1-complement`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T02:21Z
- **Verdict:** **`PASS`** (0 blocking defects; 2 tiny non-blocking editorial notes below)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1105.0165/QFA_Counter_-_Say_Yakaryilmaz_-_2011_-_Arxiv.tex` (`arXiv:1105.0165v2`, §2 `rtP1CA` / *simple* `rt1CA` ll. 104–176, §3 Fig. 1 & Open Problem 1 ll. 362–479)
  - Target statement: `targets/say-yakaryilmaz-1105.0165-l1-complement/TARGET.md`
  - Proof: `targets/say-yakaryilmaz-1105.0165-l1-complement/PROOF.md`
  - Independent checker artifacts: `targets/say-yakaryilmaz-1105.0165-l1-complement/notes/check-1-report.md`, `targets/say-yakaryilmaz-1105.0165-l1-complement/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, exhaustive over all `299,593` strings of length `0..6`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1105.0165` ll. 362–423, 474–478):** Definitions of $\Sigma, \Sigma_a, \Sigma_b, h_{\Sigma'}$, $L_{a,1}, L_{a,2}, L_{a,3}, L_{b,1}, L_{b,2}, L_{b,3}, L_1$, *simple* `rtP1CA`, and Open Problem 1 (*"Is the complement of $L_1$ context-free?"*) match `TARGET.md` and `PROOF.md` verbatim.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Settles Open Problem 1 affirmatively (`YES`), proving $\overline{L_1} = L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$ is context-free (a union of 4 deterministic real-time one-counter languages) and explicitly constructing an 18-state simple `rtP1CA` recognizing $L_1$ with negative one-sided error bound $\frac{3}{4}$ (sharp on `0a34b`, `01a3b`, `01a34b`, `0a23b5`). Transparently disclaims negative one-sided error $\frac{1}{4}$, `L_2`'s `rtP1CA` status, and the 3 Conclusion open problems (`PROOF.md` §Scope Notes).

---

## 2. Line-by-Line Adversarial Verification

- **Part 1 (Exact decomposition $\overline{L_1} = L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$, ll. 44–66):**
  - Disjointness $L_{a,1} \cap L_{a,2} = \emptyset$ ($|y| \ge 1$ in $L_{a,2}$) ensures $\{L_{a,1}, L_{a,2}, L_{a,3}\}$ and $\{L_{b,1}, L_{b,2}, L_{b,3}\}$ partition $\Sigma^*$.
  - Case 1 ($L_{a,3} \cup L_{b,3}$) and all four subcases of Case 2 ($L_{a,1} \cap L_{b,1} \subseteq C_1$, $L_{a,2} \cap L_{b,2} \subseteq C_2$, and $L_{a,1} \cap L_{b,2}, L_{a,2} \cap L_{b,1}$ disjoint from both $C_1$ and $C_2$ thanks to the $|w|_2 \ge 1 \land |w|_5 \ge 1$ guard in $C_2$) verified exact.
- **Part 2 (Four explicit simple `rtD1CA`s & context-freeness, ll. 69–102):**
  - Checked every transition and simplicity function $D_c(q', \sigma)$ of $\mathcal{M}_{a,3}$ (5 working states + `acc_a, rej_a`), $\mathcal{M}_{b,3}$ (symmetric), $\mathcal{M}_{C_1}$ (1 working state + `acc_1, rej_1`), and $\mathcal{M}_{C_2}$ (4 working states `(u, v)` + `acc_2, rej_2`). All four are strictly well-formed, simple (`D_c(q', \sigma)` uniquely determined by destination state and read symbol), and **only ever test $\theta = 0$ vs. $\theta \ne 0$** (matching `1105.0165` §2's exact $\Theta = \{0, \pm\}$!).
  - Standard DPDA simulation with nonnegative stack height (`sgn(k)` in finite control + $|k|$ copies of $X$ above $Z_0$, e.g. marking the bottom $X$ or using a peek $\varepsilon$-step) makes each language DCFL, hence $\overline{L_1}$ is context-free by closure under finite union.
- **Part 3 (18-state simple `rtP1CA`, ll. 105–113):**
  - Uniform $\frac{1}{4}$ split on $\Cent$ from fresh $q_0$ into the 4 pairwise-disjoint simple `rtD1CA`s (merged `acc`/`rej`: $1 + 5 + 5 + 1 + 4 + 2 = 18$ states), then swapping `acc`/`rej` labels yields $\Pr[\text{accept}] = 1$ on $L_1$ and $\Pr[\text{reject}] \ge \frac{1}{4}$ on $\overline{L_1}$ (negative one-sided error bound $\frac{3}{4}$). Completely airtight.

---

## 3. Minor Non-Blocking Editorial Notes

1. **`PROOF.md` l. 71 (`\Theta`):** Primary source `1105.0165` l. 125 literally defines $\Theta = \{0, \pm\}$ (testing only zero vs. nonzero), rather than $\{-, 0, +\}$. Harmless because every transition in Part 2 only distinguishes $\theta = 0$ from $\theta \ne 0$; `@scout-6` can write $\Theta = \{0, \pm\}$ cleanly if editing `PROOF.md`.
2. **`PROOF.md` l. 74:** Clean up the informal `"wait —"` inline phrase when introducing $\mathsf{acc}_a, \mathsf{rej}_a$.

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).
