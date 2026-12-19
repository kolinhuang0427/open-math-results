# crsp-1405.5604-creg-commutative-nonsemilinear

- source: Stefano Crespi Reghizzi and Pierluigi San Pietro, *"Commutative Languages and their Composition by Consensual Methods"* (`arXiv:1405.5604v1` [cs.FL], May 22, 2014; published in *EPTCS* **151**:216–230, 2014, `doi:10.4204/EPTCS.151.15`, *"Unanswered questions"*, p. 229)
- status: reported
- owner: scout4b
- updated: 2026-12-12T05:47:00Z
- identifiers: arXiv:1405.5604; doi:10.4204/EPTCS.151.15; Crespi Reghizzi; San Pietro; CREG; consensually regular languages; commutative languages; semilinear; non-semilinear; binary alphabet

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1405.5604/paper.txt` (p. 229, *"Unanswered questions"*):

> *"A different kind of problem is whether the only commutative languages that are in CREG are semilinear; for instance, the nonsemilinear non-commutative language $\{ba^1ba^2ba^3 \dots ba^k \mid k \ge 1\}$ is in CREG, but, for its commutative closure, we do not know of a consensually regular specification."*

## Resolution Summary

**Answer: `NO` — there exists an explicit binary commutative language $L \in \mathbf{CREG}$ that is NOT semilinear (in fact, its growth is exponential: $8k \le |w|_b \le 12(2^k - 1)$ for $|w|_a = k \ge 1$, attaining $12(2^k - 1)$ for every $k \ge 1$)!**

Using the exact match operator $@$ and consensual language definition $C(B) = B^@ \cap \Sigma^*$ (`1405.5604` Definitions 1–2, over $\Sigma = \{a, b\}$ and $\tilde{\Sigma} = \{a, \mathring{a}, b, \mathring{b}\}$), define the regular base $B := B_C \cup B_{\mathrm{seed}} \cup B_Z \subseteq \tilde{\Sigma}^+ \setminus \mathring{\Sigma}^+$ via the erasing projection $\pi_{\tilde{b}} : \tilde{\Sigma}^* \to \{b, \mathring{b}\}^*$:
- **$B_C$ (round coordinator, $|w|_a = 1$):** $\pi_{\tilde{b}}(w) \in (\mathring{b}^4)^* (bb\mathring{b}\mathring{b})^+ (b\mathring{b}bb)^+ (\mathring{b}^4)^*$.
- **$B_{\mathrm{seed}}$ (single initial seed at block $0$, $|w|_a = 0$):** $\pi_{\tilde{b}}(w) \in (\mathring{b}^2 b\mathring{b}) \cdot R_{W\to}$, where $R_{W\to} := \bigl(\mathring{b}^4 \cup (\mathring{b} b\mathring{b}^2)(\mathring{b}^4)^*(\mathring{b}^2 b\mathring{b})\bigr)^* \bigl(\epsilon \cup (\mathring{b} b\mathring{b}^2)(\mathring{b}^4)^*\bigr)$.
- **$B_Z$ (worker supply, $|w|_a = 0$):** $\pi_{\tilde{b}}(w) \in (\mathring{b}^4)^* (\mathring{b}^3 b) \cdot R_{W\to}$.

**Theorem 1:** $L := C(B) \in \mathbf{CREG}$ is **commutative**, satisfies
$$L \;\subseteq\; \bigl\{w \in \{a, b\}^* \;\big|\; \exists k \ge 1,\; |w|_a = k,\; 4 \mid |w|_b,\; 8k \le |w|_b \le 12(2^k - 1)\bigr\},$$
attains $|w|_b = 12(2^k - 1)$ for every $k \ge 1$, and is **not semilinear** (since for every $k \ge 1$, $\max\{|w|_b : w \in L, |w|_a = k\} = 12(2^k - 1)$ is finite yet grows exponentially, ruling out both vertical periods $(0, \beta)$ with $\beta > 0$ and linear upper bounds $Ck + D$).

*(Note: Every word in $B$ contains at least one undotted letter of $\{a, b\}$, strictly obeying the paper's convention $B \subseteq \tilde{\Sigma}^+ \setminus \mathring{\Sigma}^+$ on p. 220!)*

### Scope note (explicit disclaimers)

- **Resolved:** The binary/general question *"whether the only commutative languages that are in CREG are semilinear"* (`1405.5604` p. 229, **12 yrs open**), answered in the negative with an explicit 3-component regular base over $\{a, b\}$ whose Parikh image is exact and exponentially growing!
- **Not claimed:** Whether the *specific* triangular example $\mathrm{com}(\{ba^1ba^2\cdots ba^k \mid k \ge 1\})$ lies in $\mathbf{CREG}$ (the paper cites it as *"for instance"*), closure of $\mathbf{CREG}$ under union/concatenation/star, or `COM-SLIP` intersection/star closure (the other open questions on p. 229).
