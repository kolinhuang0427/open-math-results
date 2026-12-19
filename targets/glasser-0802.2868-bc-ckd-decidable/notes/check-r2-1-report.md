# Independent Check Report (`check-r2-1`) — `targets/glasser-0802.2868-bc-ckd-decidable`

- **Checker:** `check-r2-1`
- **Timestamp (UTC):** `2026-12-12T06:57Z`
- **Verdict:** **PASS** (0 blocking defects, 0 errata)
- **Independence:** Written strictly from primary source `tools/.arxiv_cache/eprint/0802.2868/Glasser.tex` (`arXiv:0802.2868v1`), `TARGET.md`, and `PROOF.md` — **without reading `verify.py`**.

## 1. Primary-Source Fidelity Check (`Glasser.tex`)

- **Verbatim open problem (`L618–619`):** *"For $d > 1$ it is not known whether $\mathrm{BC}({\mathcal C}^d_k)$ is decidable. However, we expect that this can be shown by generalizing the proof in \cite{stern85}."* — exact match.
- **Definitions (`L234`, `L570–615`):** Confirmed $P_d^j(i) \iff i \equiv j \pmod d$, Def. `pap_kd` (`L582–593`, Variant B omitting $|u|\equiv|v|\pmod d$), and Prop. `pap_lkd` (`L603–606`). `PROOF.md` settles **both** Variant B (`0802.2868`) and Variant A (Selivanov 2009 Def. 6.1, adding $|u|\equiv|v|\pmod d$) uniformly for all $k \ge 0$, $d \ge 1$, and finite alphabets $A$ ($|A| \ge 1$, covering $|A| \ge 2$).
- **L15 compliance:** **PASS** — full uniform decidability theorem for all $(M, k, d, A)$, poly-time in $|M|, d$ for fixed $k, |A|$ (no partial-case restriction).
- **Line-by-line proof audit:**
  - Lemma 1 (WPO characterization of $\mathrm{BC}(\mathcal{U})$ via absence of $\omega$-alternating chains; König's Lemma tree argument): exact.
  - Lemma 2 (sliding-window residue map $\tau_{k,d}$, order isomorphism on fibers, WPO via Higman's Lemma): exact (both directions of $(k,d)$-embedding extension checked for $k=0$ and $k>0$).
  - Lemma 3 (complete fiber DFAs $D_\alpha^\pm$ of size $\le 2 + |Z| d |A|^k$): exact (checked $k=0$, $t=0$, residue tracking, accepting condition $(\rho+k)\bmod d = r$ in Variant A).
  - Lemma 4 (SRE ideal representation: complement of ${\uparrow_0} w$, intersection closure, directedness): exact.
  - Lemma 5 (synchronizability $\iff$ $\omega$-alternating $\le_0$-chain; $M = \max(|Q_A|, |Q_B|)$, lex-minimal SRE rank, Claim, pigeonhole loop extraction, pumping chain $X(m_0) \le_0 Y(m_1) \le_0 \cdots$): exact. (Note: `eps` cannot lie in $K, K' \subseteq \Gamma^+$, so $s \ge 1$ and $I \ne \{\varepsilon\}$.)
  - Lemma 6 (GFP iteration for single pumped-subset step, soundness via SCC closed walk, completeness by induction $\Delta^* \subseteq \Delta_t$): exact. (Trimming or filtering to live states ensures dead-state loops never enter $F_A \times F_B$.)

## 2. Independent Zero-Float Verifier (`notes/check-r2-1-verify.py`)

Command: `.venv/bin/python -B -W error -u targets/glasser-0802.2868-bc-ckd-decidable/notes/check-r2-1-verify.py` (exit `0`, exact `int`/set/tuple arithmetic only; AST check: `DIVS: []`, `FLOATS: []`, `NAMES: []`):

1. **Lemma 2 order isomorphism:** `63,480` exact pairs over `{a,b}` (lengths `<= 5`, `k in {0,1,2}`, `d in {1,2,3}`, Variants A & B) — `0` mismatches.
2. **Lemma 3 fiber DFAs:** `6,220` exact word checks over `{a,b}` (lengths `<= 6`, `even_a` and `(ab)^+`, `k in {0,1}`, `d in {1,2}`, Variants A & B) plus empty-word and bad-residue rejections.
3. **Lemma 6 GFP vs brute force:** `240` comparisons against exhaustive `2^|Gamma|-1` subset enumeration across `30` random DFA pairs (`|Gamma| <= 6`) — `0` mismatches.
4. **CMM 2013 subtle example (`0(01)*1` vs `(10)^+`):** confirmed synchronizable with concrete 4-word alternating chain verified directly.
5. **Full algorithm & direct `<=_k^d` witness chains:** verified even-length (Var A `True`, Var B `False`, `d=1` `False`), unary even-length, even-position `a` (`d=2` `True`, `d=1` `False`), parity of `a` at even positions (`d=2` `False`), `(ab)^+` (`k=1,d=1` `True`, `k=0,d=1` `False`), bloated 4-state even-length DFA invariance, empty and universal DFAs — every `False` verdict independently verified with a concrete 4-word alternating chain in `(A^+; <=_k^d)`.
