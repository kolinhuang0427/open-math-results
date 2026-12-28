# Independent Pro Audit — `bes-lmcs2008-msor-automata-counterpart` (R2)

**Target:** `targets/bes-lmcs2008-msor-automata-counterpart/`
**Audited files:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (blind audit; `notes/` was not read)
**Primary source verified:** Alexis Bès, *"An Application of the Feferman–Vaught Theorem to Automata and Logics for Words over an Infinite Alphabet"*, *Logical Methods in Computer Science* **4**(1:8), 2008, pp. 1–23 (`doi:10.2168/LMCS-4(1:8)2008`, `lmcs:1202`). Independently downloaded VoR PDF (`305,323` bytes, `23` pages, SHA-256 `c8503cf8cac34679a52c4a7c4532be3e270a5d9e41e0829b6479d99a0d0e3e54`, exact match) and verified §§1–3 (pp. 3–8) and §§6–7 (pp. 19–22, §7 p. 21 verbatim open problem).

**Verdict:** **PASS**
**Label:** `written proof, internally audited`
**Exact verification command:** `.venv/bin/python -B -W error -u targets/bes-lmcs2008-msor-automata-counterpart/verify.py`

---

## R2 Verification of All R1 Fixes

Every single gap identified in R1 has been cleanly resolved in `PROOF.md`:

1. **R1 Gap 1 (`PROOF.md` L134):** Removed inline draft self-correction (`...? No—...`) in Theorem 3.1 ($\Leftarrow$) and stated the read-write guard retention cleanly. Verified.
2. **R1 Gap 2 (`PROOF.md` L93 & Cor. 2.2):** Replaced closed-guard deletion for $S_{\mathrm{fin}} = \emptyset$ with a purely syntactic ordinary $\mathcal{M}$-automaton $\mathcal{A}_\emptyset$ (with a start-bit flag for $p_{\mathrm{pre}}$ on letter $0$ and unary transition guard $\gamma(x) :\equiv \Psi_{p_{\mathrm{pre}}} \land \phi(x) \land \Psi_{p_{\mathrm{post}}}$), making the Theorem 2.1 ($\Leftarrow$) translation uniformly effective without $\mathrm{FO}(\mathcal{M})$ oracle queries. Verified.
3. **R1 Gap 3 (`PROOF.md` L137, Remark 3.2):** Explicitly handled the empty word $\varepsilon$ on $\Sigma^*$ ($\Sigma \neq \emptyset$) in Theorem 3.1 ($\Leftarrow$) via the disjunct $\neg\exists y(y = y)$ iff some simple $\varepsilon$-path $p \in \mathcal{P}_\varepsilon$ from $(q_0, \emptyset)$ ($q_0 \in I$) to $(q_f, S)$ ($q_f \in T$) satisfies $\mathcal{M}_\# \models \exists \vec{z} \in \Sigma\, \Psi_p(\vec{z})$, noting effective reduction to $\mathrm{FO}(\mathcal{M})$. Verified.
4. **R1 Gap 4 (`PROOF.md` L17, L106, L134, L147, L148–152):** Fixed broken `Remark 3.3` reference to `Remark 3.2`; replaced mixed-sort subscripts with $\theta_{F_{\mathrm{eq}, j}}$ ($F_{\mathrm{eq}, j}(v_1, \dots, v_r, v) :\equiv (v_j = v)$) and $\theta_{v_1 \neq v_2}$; explicitly confirmed transposition $\pi = (a^* \leftrightarrow k + 1)$ preserves trailing non-writing $\varepsilon$-transitions in Theorem 4.1. Verified.

---

## Summary of Audited Mathematics & Verification Receipt

- **Exact three-level hierarchy on $\Sigma^+$:**
  $$\mathrm{WO}(\mathcal{M}) \;\subsetneq\; \mathrm{WO}_\varepsilon^c(\mathcal{M}) \;\equiv\; \mathrm{MSO}_R^+(\mathcal{M}) \;\subsetneq\; \mathrm{WO}_\varepsilon(\mathcal{M}) \;\equiv\; \exists_\Sigma\text{-}\mathrm{MSO}_R^+(\mathcal{M}),$$
  with effective emptiness reduction to $\mathrm{FO}(\mathcal{M})$ for both $\mathrm{WO}_\varepsilon^c$ and $\mathrm{WO}_\varepsilon$ (Corollary 2.2, Theorem 3.1), strict separations via $L_{\mathrm{last}}$ on $(\omega; =)$ (Theorem 4.1) and $L_{\mathrm{disj}}$ on the `WS1S`-interpretable structure $(\mathbb{N} \sqcup \mathcal{P}_{\mathrm{fin}}(\mathbb{N}); A, B, P)$ (Theorem 4.2), and non-closure under complement for all three classes via $L_{\mathrm{rep}} / L_{\mathrm{dist}}$ (Proposition 4.3). All proofs verified airtight.
- **Target `verify.py` (R2 run, zero-float pure-stdlib AST-audited):**
  - Command: `.venv/bin/python -B -W error -u targets/bes-lmcs2008-msor-automata-counterpart/verify.py`
  - Exit code: `0`
  - Raw stdout:
    ```text
    AST_SELF_AUDIT=PASS nodes=2952
    CHECK_2=PASS words=340 ex63_x_xp_exact=True
    CHECK_3=PASS words=780 auto_checks=26
    CHECK_4=PASS words=340 anchor_checks=553
    CHECK_5=PASS rep_words=340 dist_cases=99
    CHECK_6=PASS ablations=2
    CHECK_7=PASS ws1s_enc_disjoint=True pairs=64
    ALL_CHECKS_PASSED
    PASS
    ```

---

## Scope & Caveats Confirmed Accurate

- Completely settles the first open paragraph of Bès *LMCS* 2008 §7 p. 21 (automata counterpart for $\mathrm{MSO}_R^+(\mathcal{L})$).
- Accurately disclaims the second open paragraph of §7 p. 21 (other decidable fragments via restrictions on $F$), infinite words / trees (§7 p. 22), and notes the $\Sigma^+$ vs. $\Sigma^*$ empty-word distinction (Remark 2.3); not externally peer-reviewed or Lean-formalized.
