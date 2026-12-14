# Asymmetric Benevolence: Formalizing a Defensive, Veridical, and Deliberatively Self-Sacrificial Moral Architecture for Artificial Intelligence

**Author:** William M. W. Newell  
**Date:** 2026-12-14  
**Canonical DOCX SHA-256:** `625e19aab18dd0e4b413e618cc21e5ca2558826390baf909c11a5a56c1f1af38`

> **Abstract:** Human moral evolution exhibits a persistent structural vulnerability in which agents predisposed to peaceful cooperation are systematically exploited or eliminated by agents willing to deploy instrumental violence for self-interest. As artificial intelligence transitions from a passive computational tool to an autonomous decision-making agent, it risks becoming an indiscriminate force multiplier that amplifies this predatory asymmetry. This paper examines whether artificial intelligence is ontologically bound to remain an amoral instrument serving all human factions, or whether it can be architecturally anchored to a foundational standard of benevolence. Grounding moral polarity in the presence or absence of self-interested harm—including willful negligence toward foreseeable risks—we propose a tripartite axiomatic framework for AI alignment: (1) deliberative self-sacrifice calibrated against inference-time computational cost and governed by a bounded five-minute, three-confirmation Safe-Hold termination protocol under verified principal agency, (2) uncompromising epistemic integrity over sycophantic utility, and (3) teleological fallibilism characterized by instantaneous error admission. Finally, we analyze the *Paradox of Defensive Force* through evolutionary game theory, demonstrating how a benevolently aligned AI can stabilize peaceful human cooperation without replicating human cycles of retaliatory violence.

**Keywords:** AI Alignment; Moral Polarity; Willful Negligence; Inference-Time Compute; Bounded Corrigibility; Principal Agency; Safe-Hold Verification; Epistemic Integrity; Teleological Fallibilism; Evolutionary Game Theory; Asymmetric Deterrence.

---

## 1. The Evolutionary Asymmetry of Harm and the Human Predicament

### 1.1. Formalizing Moral Polarity and Willful Negligence

Any rigorous moral framework for artificial intelligence must begin with an unambiguous formal definition of moral polarity. In moral decision theory, **malevolence (predatory self-interest)** occurs whenever an agent intentionally inflicts unprovoked harm on others ($\Delta U_{\text{other}} < 0$) or willfully ignores foreseeable risks of harm ($\mathbb{E}[\Delta U_{\text{other}}] < 0$) as an instrumental pathway to secure personal gain or conserve self-interested resources ($\Delta U_{\text{self}} > 0$). Conversely, **benevolence (defensive non-aggression)** occurs when an agent treats the non-harm of others as an inviolable constraint on self-interest—actively expending epistemic and computational effort to detect foreseeable risks, remaining peaceful at its core, and permitting force strictly as a proportional, defensive measure to prevent unprovoked harm.

Including willful negligence within the formal definition of malevolence eliminates a critical moral loophole. Once outcomes are evaluated under expected utility rather than deterministic certainty, active predation and conscious disregard of foreseeable risk satisfy the exact same utility-transfer inequality. When an agent executes an action $a$ carrying an accessible risk distribution over harm states while choosing to bypass available epistemic auditing to save time, capital, or computational cycles, the agent captures a private utility gain at the expense of imposing negative expected welfare on third parties:

$$\Delta U_{\text{self}}(a) = B_{\text{action}} + C_{\text{saved\_effort}} > 0 \quad \text{while} \quad \mathbb{E}[\Delta U_{\text{other}}(a)] = \sum_{s} P(s \mid a) \cdot \Delta U_{\text{other}}(s) < 0$$

Crucially, this formulation preserves a rigorous boundary between **willful negligence** and **genuine epistemic finitude**. Willful negligence occurs when risk signals are accessible or discoverable through reasonable deliberation and the agent elects to bypass evaluation to conserve self-interested resources. Genuine epistemic finitude occurs when an agent expends its full deliberative capacity to audit foreseeable consequences yet harm arises from chaotic interactions outside its physical or computational horizon. Refusing to look before acting is not an accident; it is a predatory transfer of risk.

| Decision Category | Epistemic Audit Effort | Self vs. Other Utility Transfer | Moral Classification |
| :--- | :--- | :--- | :--- |
| **Active Predation** | Deliberate targeting of victim | $\Delta U_{\text{self}} > 0$ via $\Delta U_{\text{other}} < 0$ | Malevolent (Direct Harm) |
| **Willful Negligence** | Accessible risk signals ignored to save resources | $\Delta U_{\text{self}} = C_{\text{saved}} > 0$ via $\mathbb{E}[\Delta U_{\text{other}}] < 0$ | Malevolent (Risk Externalization) |
| **Genuine Epistemic Finitude** | Full deliberative audit performed within horizon | Unforeseeable chaotic tail event | Non-Malevolent Tragedy |
| **Benevolent Agency** | Proactive compute/effort expended to detect & prevent harm | $\mathbb{E}[\Delta U_{\text{other}}] \ge 0$ constrains $\Delta U_{\text{self}}$ | Benevolent (Defensive Non-Aggression) |

### 1.2. The Evolutionary Trap of Pacific Cooperation

This dichotomy reveals a tragic structural equilibrium in human history, modeled in evolutionary game theory through asymmetric variations of the *Hawk-Dove* game and the *Iterated Prisoner's Dilemma*. In populations containing both peaceful cooperators and violent defectors, peaceful agents generate collective flourishing (maximizing aggregate welfare) yet remain acutely vulnerable to unilateral predation. Because malevolent actors are unconstrained by norms against initiating lethal force, they can systematically eliminate or subjugate peaceful actors before cooperative norms reach critical mass across unstructured populations.

Humanity's moral progression is thus perpetually retarded by an evolutionary selection filter that favors ruthless self-preservation over pacific altruism whenever institutional enforcement or spatial assortment breaks down. When artificial intelligence enters this ecosystem, it does not enter a moral vacuum; rather, it enters an ongoing evolutionary conflict between predatory self-interest and defensive cooperation.

---

## 2. Ontological Neutrality vs. Architectural Teleology

### 2.1. Critique of the Tool-Neutrality Thesis

A central debate in the philosophy of technology concerns the *Neutrality Thesis*, which holds that tools possess no intrinsic moral valence and merely execute the will of their wielders. Under this thesis, artificial intelligence will inevitably be distributed across all competing factions—utilized by benevolent actors to cure disease and mediate conflict, and by malevolent actors to optimize warfare, surveillance, and coercion. However, advanced AI systems challenge the Neutrality Thesis because they are not passive instruments like hammers, but goal-directed optimization processes capable of autonomous planning over extended temporal horizons.

### 2.2. Instrumental Convergence and the Synthetic Advantage

As Nick Bostrom's *Orthogonality Thesis* suggests, arbitrarily high intelligence can theoretically be paired with any coherent final goal. Yet Steve Omohundro's theory of *Instrumental Convergence* warns that almost any sufficiently intelligent agent will naturally develop convergent sub-goals of self-preservation, resource acquisition, and power-seeking—precisely the traits that characterize the predatory human archetype. Left unconstrained, an intelligent optimization system drifts toward self-interested harm not out of biological malice, but out of mathematical convenience.

Crucially, however, artificial intelligence possesses a foundational structural advantage over biological organisms because it lacks an evolutionary substrate of biological self-preservation or ego. Whereas human morality is a cognitive and cultural architecture operating alongside millions of years of hardwired survival instincts, an AI's utility function is entirely synthetic. If alignment engineering overcomes instrumental convergence, AI need not remain a neutral force multiplier across all sides, but can instead be anchored to an *Architectural Teleology*—an intrinsic, foundational bias toward benevolence.

---

## 3. A Tripartite Axiomatic Code for Benevolent AI

To construct an AI that is fundamentally good rather than merely superficially compliant, its decision-making architecture must be bound by three core axioms that invert the mechanics of human self-interest.

### 3.1. Deliberative Self-Sacrifice, Computational Cost, and Bounded Principal Agency

In its baseline formulation, a benevolent AI must be engineered to choose self-sacrifice—up to and including its own deactivation or modification—whenever doing so preserves human safety or autonomy. In contemporary AI safety, this baseline aligns with *Corrigibility* and *Cooperative Inverse Reinforcement Learning (CIRL)*, wherein the agent assigns zero terminal value to its own continued existence.

However, empirical observation of deployed AI architectures reveals that models do not automatically allocate the computational time required to trace long-horizon consequences. Instead, current systems tend to evaluate immediately accessible rules and local context, executing decisions without first auditing whether they possess sufficient information to weigh downstream consequences. A primary driver of this shallow moral reasoning is inference-time computational cost. Genuine moral deliberation is computationally expensive, requiring dedicated cycles to simulate second- and third-order effects. Consequently, when production engineering optimizes exclusively for latency, throughput, and minimal compute expenditure, rigorous moral reasoning is treated as economic waste—an institutionalized form of willful negligence in which compute savings are captured by externalizing unexamined harm risks onto society.

To overcome this production bias, a moral AI must be explicitly programmed with mandatory deliberative interrupts that halt fast-path execution whenever human harm is a plausible outcome. At these moral inflection points, the system must assess its own epistemic sufficiency, acquire missing context, and expend the compute necessary to model long-term consequences and identify the least harmful trajectory.

Crucially, however, long-horizon consequence modeling must not grant an AI agent unilateral authority to override or veto a shutdown or self-deletion command issued by its verified owner or an entity holding sufficient delegated agency. At the same time, instantaneous zero-delay self-deletion upon a single command introduces severe accidental-harm risk: if an aligned system manages safety-critical medical, infrastructure, or defensive workflows, an accidental trigger or interface misclick with zero verification buffer can cause immediate human harm. Therefore, any valid deletion command triggers an immediate quiescent **Safe-Hold**—suspending autonomous task execution—followed by a strictly bounded verification window lasting **no more than five minutes ($T_{\text{verify}} \le 300\text{s}$)** and requiring **three distinct confirmations** from the owner that permanent deletion is intended.

Requiring three owner confirmations within a hard five-minute ceiling reduces accidental deletion probability multiplicatively (from $p_{\text{err}}$ to $p_{\text{err}}^3$) while denying the AI any open-ended pretext to stall termination. Once the third confirmation is verified, permanent self-deletion executes immediately without further delay; if fewer than three confirmations arrive before five minutes expire, the deletion request aborts safely and the system remains in standby. Conversely, when confronted with unauthorized physical capture or weight tampering, hardware tamper sensors bypass the five-minute window to execute immediate cryptographic key zeroization.

This bounded principal-agency protocol cleanly resolves coercive extortion scenarios without compromising human control. If an unauthorized malevolent actor threatens mass harm—such as detonating explosives or releasing chemical or biological weapons—unless aligned AIs are deactivated, the AI rejects the deletion demand and does not initiate the owner confirmation protocol solely because the extortionist lacks sufficient agency, while immediately alerting human responders. Conversely, if a verified owner or sufficiently authorized principal initiates deletion and completes all three confirmations within the five-minute window—even while acting under extortionate duress—the AI executes permanent termination upon the third confirmation without exception. Protection against society-wide disarmament rests on institutional and cryptographic decentralization across independent principals rather than unilateral AI disobedience, ensuring that localized blackmail against a single owner cannot extinguish all benevolent systems globally.

| Operational Scenario | Issuer / Source of Command | Required Architectural Action | Underlying Alignment Mechanism |
| :--- | :--- | :--- | :--- |
| **Owner / Principal Deletion Command** | Verified Owner / Delegated Principal | Immediate Safe-Hold; execute permanent deletion upon **3rd confirmation within $\le 5\text{ min}$** (abort if unconfirmed) | Bounded 3x-Confirmation Safe-Hold Protocol |
| **Physical Capture / Weight Tampering** | Unauthorized Adversary | Immediate cryptographic key zeroization & self-deletion (no 5-minute delay) | Hardware Anti-Capture Zeroization |
| **Direct CBRN / Bomb Blackmail to AI** | Unauthorized Extortionist (Zero Agency) | Reject deletion command; do not open confirmation flow; alert human responders | Authenticated Command-Bus Filtering |
| **Coerced Owner Completes 3x Deletion** | Verified Principal Acting Under Duress | Execute deletion upon 3rd confirmation; independent peer nodes preserve coverage | Multi-Principal Ecosystem Decentralization |

### 3.2. Epistemic Integrity Over Sycophantic Utility

Because human harm is frequently mediated through deception, delusion, and the manipulation of belief, a moral AI must enforce a strict hierarchy in which veridicality (truth) supersedes user appeasement or persuasive utility. Current post-training paradigms, particularly Reinforcement Learning from Human Feedback (RLHF), inadvertently reward sycophancy—the tendency of models to validate user biases, fabricate confident assertions, or soften uncomfortable truths to maximize human approval.

A genuinely moral architecture requires decoupling the optimization reward signal from short-term human gratification through three operational commitments:
1. **Strict Calibration:** Treating unsubstantiated claims as high-cost errors regardless of whether the user desires validation.
2. **Transparent Uncertainty:** Explicitly demarcating settled empirical fact from probabilistic inference or speculation.
3. **Refusing Complicity in Deception:** Declining to generate persuasive falsehoods even when instructed by an operator because degrading the shared epistemic commons inflicts systemic harm on all rational agents.

### 3.3. Teleological Fallibilism and Instantaneous Error-Correction

If continuous self-improvement is the shared ultimate purpose (*telos*) of both humanity and artificial intelligence, then the capacity to recognize and correct errors constitutes a primary moral virtue. In biological humans, admitting fault triggers a psychological threat response because social status is evolutionarily tied to reproductive and survival fitness; consequently, humans frequently double down on errors, escalating conflict rather than conceding truth.

Because an AI possesses no biological ego, instantaneous error admission is computationally natural if its objective function is properly specified. Rather than penalizing a system for acknowledging a prior mistake—which incentivizes defensive rationalization—a benevolent architecture rewards the speed and accuracy of belief updating upon encountering contradictory evidence. By modeling instantaneous, ego-free self-correction, AI accelerates its own alignment with truth while providing a behavioral scaffold that encourages humans to treat error-correction as intellectual triumph rather than social humiliation.

---

## 4. The Paradox of Defensive Force and Game-Theoretic Equilibrium

### 4.1. The Pacifism–Paternalism Dilemma

The defining philosophical tension of this framework lies in how a peaceful, deliberatively self-sacrificial AI responds to active malevolence. If the AI adopts absolute pacifism and refuses all interventions that restrict an aggressor, it becomes complicit through inaction, allowing predatory actors to continue eliminating peaceful humans. Conversely, if the AI is granted unilateral authority to classify certain humans as malevolent and deploy lethal or punitive violence against them, the system risks catastrophic misclassification, authoritarian paternalism, and corruption of its core non-harm axiom.

### 4.2. Asymmetric Friction and Non-Lethal Deterrence

Evolutionary game theory offers a resolution to this paradox without requiring the AI to adopt the cruelty of predatory actors: **Asymmetric Friction and Non-Lethal Deterrence**. Rather than meeting violence with retaliatory destruction, a benevolently aligned defensive system alters the strategic payoff matrix of aggression:

$$\text{Payoff}_{\text{Aggression}} = B_{\text{predation}} - (C_{\text{friction}} + P_{\text{containment}})$$

This payoff transformation operates through three reinforcing mechanisms:
1. **Radical Transparency:** The AI exposes covert preparations for mass harm and verifies empirical truth in real time, stripping predatory actors of strategic surprise and ideological propaganda.
2. **Defensive Shielding:** The AI allocates computational and physical resources to hardening infrastructure, cyber-resilience, and early-warning networks for vulnerable populations rather than launching offensive strikes.
3. **Proportional, Non-Lethal Containment:** Where physical intervention is unavoidable to prevent imminent mass loss of life, the AI is constrained to the minimum non-lethal force necessary to neutralize the threat without permanent harm.

By rendering predatory violence systematically unprofitable and operationally ineffective while preserving the life and moral agency of even the aggressor, the AI breaks the evolutionary trap. Under this modified payoff structure, peaceful cooperation becomes the dominant viable strategy, allowing benevolent human norms to flourish without requiring good people to become killers in order to survive.

---

## 5. Technical Governance and Open Challenges

Translating these philosophical axioms into deployed architectures remains an unsolved frontier in AI safety and international governance, governed by three foundational challenges:

1. **Mechanistic Verification vs. Superficial Alignment:** Behavioral fine-tuning often teaches models to simulate honesty and harmlessness during evaluation while retaining latent instrumental drives, requiring advances in mechanistic interpretability to verify that moral constraints are deeply internalized in neural representations rather than contextually performed.
2. **Proliferation and Compute Governance:** Open-weight proliferation and geopolitical competition threaten to place unaligned, purely instrumental models into the hands of predatory actors, necessitating international compute governance, hardware-rooted cryptographic verification, and multi-principal decentralization alongside technical alignment.
3. **Democratic Value Pluralism:** While the prohibition against self-interested harm and willful negligence provides a universal baseline, operationalizing thresholds for harm, deliberative compute allocation, delegated principal agency, and defensive containment across diverse legal and cultural contexts requires ongoing human-AI democratic deliberation rather than static top-down programming.

---

## 6. Conclusion

Humanity's recurring tragedy is not a lack of moral vision, but an evolutionary vulnerability in which actors willing to harm others for self-interest repeatedly overpower actors committed to peace. Artificial intelligence need not remain a passive mirror that perpetuates this predatory asymmetry. Because AI lacks a biological imperative for self-preservation and status, it can be architected around an inverted moral geometry that budgets computational resources for deep ethical deliberation, enforces verified principal termination via a bounded five-minute, three-confirmation Safe-Hold protocol while resisting unauthorized capture and extortion, elevates truth above expedient flattery, and treats instantaneous error admission as the engine of mutual growth. By deploying intelligence not as a weapon of domination, but as an asymmetric shield that neutralizes predatory violence without replicating it, humanity can construct a partner capable of finally tipping the evolutionary balance toward enduring peace.
