# Gate 1 Independent Verification — `carapelle-1306.0814-zmc-ehomdef-mso`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Primary-Source Restatement Check
Checked against `tools/.arxiv_cache/eprint/1306.0814.src` (gzipped TeX, *CONCUR 2013* / *JCSS* 82(5):826–855, 2016):
- **Definition of $\mathrm{EHomDef}(\mathcal{L})$ (`L195–205`, `L460–467`):** matches verbatim (computable $\sigma \mapsto \varphi_\sigma$ such that for every countable $\sigma$-structure $\mathcal{B}$, $\mathcal{B} \to \mathcal{A} \iff \mathcal{B} \models \varphi_\sigma$). Confirmed `Example ex2` (`L476`) treats $=$ as an ordinary binary relation not even required to be identity, so interpreting $I(=)$ as identity and $I(=_a) = I(\equiv_{a,b}) = \emptyset$ is valid.
- **Verbatim conjecture (`L210–211`):** matches identically (*"It is not clear whether $\mathcal{Z}_{\mathrm{mc}}$ from \eqref{zmc^m} has the property $\mathrm{EHomDef}(\mathrm{MSO})$ (we conjecture that it does not)."*).
- **No local duplicate:** `targets/*1306.0814*` contains only this directory; no `1306.0814` or `EHomDef` hit in `INDEX.md` or `RESULTS.md`.

## 2. Line-by-Line Proof Audit
- **Lemma 1 (Finiteness and monotonicity of Hintikka types):** **SOUND.**
  - Signature $\tau = \{E_{\mathrm{succ}}, \mathrm{first}, \mathrm{last}\}$. At $r=0$, Boolean table has $s^2 + s^2 + 2s + st = 2s^2 + 2s + st$ bits, giving $|T(0,s,t)| \le H(0,s,t) = 2^{2s^2+2s+st}$.
  - At $r+1$, triple in $T(0,s,t) \times \mathcal{P}(T(r,s+1,t)) \times \mathcal{P}(T(r,s,t+1))$ gives $H(r+1,s,t) = H(0,s,t)\cdot 2^{H(r,s+1,t)+H(r,s,t+1)}$.
  - Monotonicity $\mathrm{tp}_{r+1} = \mathrm{tp}_{r+1} \implies \mathrm{tp}_r = \mathrm{tp}_r$ by straightforward induction on $r$.
- **Lemma 2 (Homomorphism separation for $\mathcal{G}_{\mathrm{bdd}}$ vs $\mathcal{G}_{\mathrm{unb}}$):** **SOUND.**
  - Infinite pigeonhole on $\{\mathrm{tp}_r(P_n, (), ()) : n \ge 2\} \subseteq T(r,0,0)$ extracts $2 \le m_1 < m_2 < \cdots$ sharing the same rank-$r$ type.
  - Both $\mathcal{G}_{\mathrm{bdd}}$ and $\mathcal{G}_{\mathrm{unb}}$ are countably infinite.
  - $\mathcal{G}_{\mathrm{bdd}} \to \mathcal{Z}_{\mathrm{mc}}$ via $h(a)=0$, $h(b)=m_1+1$, $h(v_{j,t})=t$ ($1 \le t \le m_1$).
  - $\mathcal{G}_{\mathrm{unb}} \not\to \mathcal{Z}_{\mathrm{mc}}$ because every $j \ge 1$ forces $h(b) - h(a) \ge m_j + 1$, unbounded.
- **Lemma 3 (Soundness of $\mathrm{Win}_k$ for $\mathrm{MSO}(\sigma)$-formulas of quantifier rank $\le k$):** **SOUND.** Standard structural induction over atomic formulas, $\neg, \vee, \wedge, \exists x, \exists X$.
- **Proposition 4 ($\mathrm{Win}_r(\mathcal{G}_{\mathrm{bdd}}, (), (); \mathcal{G}_{\mathrm{unb}}, (), ())$):** **SOUND.**
  - Base $k=0$: equality, membership, and $E_<$ (three mutually exclusive cases: $(a, \mathrm{first}(j))$, $(\mathrm{last}(j), b)$, and $E_{\mathrm{succ}}$ within component $j$) all follow cleanly from $I(0)(1)$–$(3)$.
  - Step $k \to k+1$: pole moves preserve $I(k)$ by Lemma 1(2); component element moves use $\mathcal{E}_{k+1}$ equality on $j_0$ and Lemma 1(2) on $j \neq j_0$; set moves match poles identically and pick the lexicographically least matching subset of each finite component $\{1,\dots,m_j\}$ (or $\{1,\dots,m_1\}$) using $\mathcal{S}_{k+1}$ equality — completely choice-free.
  - Note: even works without computability (stronger than $\mathrm{EHomDef}(\mathrm{MSO})$ requires).
- **Conclusion (§4):** Exact contradiction for every $\mathrm{MSO}(\sigma)$-sentence $\varphi$ (for $\sigma = \{<\}$ or any finite subsignature containing $<$).

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_carapelle13.py`, zero-float, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_carapelle13.py`
  - Exit code: `0`
  - Output: `Hintikka H(r,s,t) + exact P_n types (r=1 for n=2..6, r=2 for n=2..4) + monotonicity: PASS`, `G_bdd -> Z, G_unb gap >= m_j+1, and explicit Win_1 Duplicator moves on (3,3,3) vs (3,4,5): PASS`, `Sanity: tp_2 distinguishes P_3 from P_4 (interior count >= 2): PASS`, `CLEAN-ROOM CARAPELLE 1306.0814 CHECK: PASS`.
- **Finder script AST audit & run** (`targets/carapelle-1306.0814-zmc-ehomdef-mso/verify.py`):
  - AST: `lines=288 imports=['ast', 'builtins', 'os'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/carapelle-1306.0814-zmc-ehomdef-mso/verify.py`
  - Exit code: `0`
  - Output: `[0] AST audit PASS`, `[1] Homomorphism G_bdd(m1, C) -> (Z, <) PASS`, `[2] Longest-path obstruction on G_unb`, `[3] Hintikka bound`, `[4] Exact MSO Hintikka types: P_3===_1 P_4..P_8 and P_6===_2 P_7===_2 P_8 PASS`, `[5] Prop 4 explicit rank-2 strategy (forward & reverse, all 64/128 subsets & points) PASS`, `[6] Direct 2-round Win_0 check on all 14x14 vertex pairs of G_bdd(6,6) vs G_unb(6,7) PASS`, `ALL CHECKS PASSED`.

## 4. Non-Blocking Residuals
- **Gate 2 / DataCite:** DataCite returned `HTTP 410: Gone` during scout check; novelty check (including *JCSS 2016* VoR and subsequent Carapelle–Kartzow–Lohrey papers) is assigned to `@watch-2`.
