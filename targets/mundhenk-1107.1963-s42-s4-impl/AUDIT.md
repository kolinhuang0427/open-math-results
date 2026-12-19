# Blind Adversarial Audit (Pass 1): `mundhenk-1107.1963-s42-s4-impl`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:38Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary source: Martin Mundhenk & Felix Weiss, *"Intuitionistic implication makes model checking hard"*, `tools/.arxiv_cache/eprint/1107.1963/2-Preliminaries.tex` (L274–490: strictly implicational modal fragment & `ASAGAP`) and `5-Conclusion.tex` (L156–157 & Fig. 3) (`arXiv:1107.1963v3`, July 2011 / *LMCS* 8(2:3):1–25, 2012, `doi:10.2168/lmcs-8(2:3)2012`)
  - Target statement & proof: `targets/mundhenk-1107.1963-s42-s4-impl/TARGET.md`, `targets/mundhenk-1107.1963-s42-s4-impl/PROOF.md`
  - Independent checker script: `targets/mundhenk-1107.1963-s42-s4-impl/notes/chk-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Prior-Art Check

- **Verbatim match (`1107.1963v3` `2-Preliminaries.tex` L282–289 & `5-Conclusion.tex` L156–157):** Matches verbatim the strictly implicational modal fragment $\varphi ::= \bot \mid p \mid \Box(\varphi \to \varphi)$, arbitrary (non-monotone) modal valuations, $\mathrm{S4.2}$ (directed preorders), $\mathrm{S4}$ (preorders), `ASAGAP` (even $m \ge 2$, $\mathrm{apath}_G(w, t) \iff w = t$ on $V_m$, confirmed verbatim at `2-Preliminaries.tex` L428–432), and the open problem *"Completeness results for $\mathrm{FE}(\mathrm{S4.2}^{\rightarrow})$ and $\mathrm{FE}(\mathrm{S4}^{\rightarrow})$ with a bounded number of variables ... are still open."*
- **Resolution scope (15.4 years open, 2011–2026):** Proves $\mathrm{FE}(\mathrm{S4.2}_2^{\rightarrow})$ and $\mathrm{FE}(\mathrm{S4}_2^{\rightarrow})$ are **$\mathsf{P}$-complete under $\le_m^{\log}$** even in the $\bot$-free 2-variable fragment $\varphi ::= a \mid b \mid \Box(\varphi \to \varphi)$ (hence closing the unbounded-to-constant-variable completeness question for all fixed $i \ge 2$). Explicitly preserves the caveat that 1-variable optimality ($\mathrm{S4.2}_1^{\rightarrow}$ and $\mathrm{S4}_1^{\rightarrow}$) remains open.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Upper bound (L17):** $\mathrm{FE}(\mathrm{S4.2}_2^{\rightarrow}), \mathrm{FE}(\mathrm{S4}_2^{\rightarrow}) \subseteq \mathrm{FE}(\mathrm{K}) \in \mathsf{P}$ (Fisher–Ladner 1979) plus $O(|U|^3)$ frame validation. Airtight.
2. **Lemma 1 (2-state directed preorder $\mathfrak{M}_G$, L30–50):** Verified $|U| = |V| + 2 \ge 4$, reflexivity, directedness via universal sink $\mathrm{top}$, all 3 transitivity cases ($z = \mathrm{top}$, $z = t_1$ forcing $x, y \in V$ with $\mathrm{sl}(x) < \mathrm{sl}(y) \le m \implies \mathrm{sl}(x) \le m - 1$, and $z \in V$ forcing $\mathrm{sl}(z) \ge \mathrm{sl}(x) + 2$), and $O(\log |V|)$-space computability. Airtight.
3. **Lemma 2 (Slice yardsticks $\theta_i$, L54–79):** Verified $V_k \ne \emptyset$ for all $1 \le k \le m$ (from $s \in V_1$ and positive out-degree on $V_1 \cup \dots \cup V_{m-1}$), base case $\llbracket \theta_m \rrbracket = \{t_1, \mathrm{top}\}$ (using $\xi(b) \setminus \xi(a) = V_{\mathrm{even}}$ and $m$ even), and reverse-inductive step $\llbracket \theta_i \rrbracket = V_{\ge i+1} \cup \{t_1, \mathrm{top}\}$ (using opposite parity of $V_{i+1}$ and $V_i$). Airtight.
4. **Lemma 3 (Goal isolation $\llbracket \psi_m \rrbracket \cap V_m = \{t\}$, L81–88):** Verified $\llbracket \Box(\top_a \to b) \rrbracket = \emptyset$ (via $\mathrm{top} \in R(u) \setminus \xi(b)$), $\llbracket \psi'_m \rrbracket = \{u : R(u) \cap \xi(a) = \emptyset\}$, $t \in \llbracket \psi_m \rrbracket$ (since $t_1 \in R(t) \cap \xi(a)$ kills $\psi'_m$ at $t$ while $t_1, \mathrm{top} \in \llbracket \theta_m \rrbracket$), and $u \in V_m \setminus \{t\} \implies R(u) = \{u, \mathrm{top}\} \cap \xi(a) = \emptyset \implies u \in \llbracket \psi'_m \rrbracket \setminus \llbracket \theta_m \rrbracket \implies u \notin \llbracket \psi_m \rrbracket$. Airtight.
5. **Lemma 4 (Alternating path equivalence, L90–104):** Verified reverse induction on $i = m, \dots, 1$, exact collapse of $R(v) \cap V_{\le i+1}$ to $\emptyset$ for $v \in V_{\ge i+2} \cup \{t_1, \mathrm{top}\}$ and to $\{v\}$ for $v \in V_{i+1}$, exact recovery of $R(w) \cap V_{i+1} = \{v \in V_{i+1} : (w, v) \in E\}$, and parity alternation yielding $\mathfrak{M}_G, s \models \psi_1 \iff \langle G, s, t \rangle \in \overline{\mathrm{ASAGAP}}$. Airtight.
6. **Two-loop $O(\log m)$-space emission & invalid-input handling (L28, L111–116):** Hand-verified the exact two-loop serialization for $m = 2$ and $m = 4$ ($O(m^2)$ formula length, $O(\log m)$ workspace), strict $\bot$-free 2-variable syntax, and valid fixed yes-instance for malformed inputs. Confirmed across 6 edge cases + 250 random `ASAGAP` instances (`171Y/79N`) in `notes/chk-1-verify.py`. Airtight.

---

## 3. What Is Not Established

- **1-variable optimality ($\mathrm{S4.2}_1^{\rightarrow}$ and $\mathrm{S4}_1^{\rightarrow}$):** As explicitly noted in `TARGET.md` L35, whether 1 variable suffices for $\mathsf{P}$-completeness (vs. $\mathrm{S4.2}_0^{\rightarrow}, \mathrm{S4}_0^{\rightarrow} \in \mathsf{NC}^1$) remains open.
- **External dependencies:** Relies on `lemma:ASAGAP-P-complete` and `thm:FisherLadner` of `arXiv:1107.1963v3`.
- **Peer review & formalization:** Internal blind Pro audit and finite exact verification are not external peer review, and the proof is not formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-3b`, distinct from Gate 2 `wch-2b`) and Gate 5 coordinator verification (`@coordinator`).
