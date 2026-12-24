> [!info] Lean Exam Briefing
> **The Big Picture:** Unlike Weeks 1–10 where models passively memorize static datasets, Reinforcement Learning (RL) puts an agent inside a live environment where its own actions shape what happens next—forcing it to learn long-horizon strategies from delayed scalar rewards, all the way from classic Q-tables and CartPole DQNs to modern PPO and LLM alignment via RLHF.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 11 - Reinforcement Learning.md>)

# The Big Picture: What This Week Is Really About

Think about the first ten weeks of this course: supervised networks, Transformers, VAEs, GANs, and Diffusion Models all share one cozy assumption. The dataset just sits there, frozen in place, waiting to be sampled. What your model predicts never changes the next data point it sees. **Reinforcement Learning (RL)** rips that assumption away. Now your model is an **agent** dropped into a dynamic environment with no answer key telling it the "right" action—only delayed numerical hints (**rewards**) arriving later, sometimes much later.

That shift creates a clean, escalating story across the whole week. First, we build a mathematical stage for sequential decisions using **Markov Decision Processes (MDPs)** (`11.1`). Next, we ask how an agent scores actions without peeking into the future, giving us **Value Functions, Bellman Equations, Tabular Q-Learning, and Deep Q-Networks (DQN)** (`11.2`). When discrete action menus break down in robotics or adversarial games, we drop the lookup approach and optimize policies directly with **REINFORCE, Actor–Critic, A2C, and PPO** (`11.3`). Then we step back to see why RL behaves so differently across **games, robotics, and reasoning LLMs** (`11.4`), zoom into the three-stage **RLHF** pipeline that aligns modern chatbots with human values (`11.5`), and ground everything in a working PyTorch **DQN on `CartPole-v1`** (`11.6`).

---

# 11.1 Framing the Problem: RL and Markov Decision Processes

## The Loop, the Boundary, and Partial Views

Every RL algorithm—no matter how fancy—runs on five ingredients: an **agent**, an **environment**, a **state**, an **action**, and a **reward**. At each step, the agent observes the world, picks an action, and the environment hands back a scalar reward plus a new state. One full run from start to finish is called an **episode** (or **trajectory**). Because there is no supervisor handing out correct action labels, the agent constantly juggles **exploration** (trying unfamiliar actions to see what happens) against **exploitation** (picking whatever looks best so far).

Where do you draw the line between agent and environment? It is purely a boundary of **control**: anything the agent cannot directly dictate—physics, game rules, sensor noise, actuators, even other players—lives inside the environment. Only actions cross outward; states/observations and rewards come inward.

A quick terminology watch-out before moving on: **state** $s$ means the *complete, true external configuration* of the world (like a full chess board), not the internal hidden vector $h_t$ from RNNs and LSTMs (Week 4). If the agent only gets a partial, noisy, or filtered snapshot—called an **observation** $o$ (like a robot's limited camera view)—you are in a **Partially Observable MDP (POMDP)**, where the agent has to infer what it cannot see from history (such as stacking frames or keeping a recurrent hidden state).

## Actions, Policies, and the Patience Problem

Actions come in two flavors that directly dictate which algorithm you pick later. **Discrete** action spaces are finite menus (*left, right, jump, fire*), where scoring every option works cleanly. **Continuous** action spaces are real-valued vectors (like joint torques on a robotic arm), where you cannot just loop over an infinite menu.

Either way, the agent's brain is a **policy** $\pi$: either **deterministic** ($a = \pi(s)$, one fixed choice per state) or **stochastic** ($\pi(a \mid s)$, a probability distribution over actions—crucial for exploration and mixed strategies in games like poker or rock–paper–scissors).

Here is the real catch with RL: **reward** $r_t$ is immediate feedback, while **return** $G_t$ is the total future reward from that moment onward. Figure out which earlier move actually caused a reward ten steps later, and you have run into the **credit assignment problem**. Think of the classic chess example: sacrificing a valuable piece triggers an immediate negative reward ($r_t < 0$), so a greedy, myopic agent rejects it—even though that sacrifice forces a checkmate several moves later and produces a much larger cumulative return $G_t$.

## MDPs: Turning History into a Clean Tuple

To make sequential learning tractable, we formalize the world as a **Markov Decision Process (MDP)**: the tuple $(S, A, T, R)$ paired with a **discount factor** $\gamma \in [0, 1]$. Here $S$ is the set of states, $A$ is the set of actions, $T(s, a, s') = P(s' \mid s, a)$ is the **transition function** giving next-state probabilities (summing to $1$ for every state–action pair), and $R$ gives the scalar reward.

The superpower that keeps MDPs solvable is the **Markov property** (a direct generalization of the diffusion chains from Week 10, now with actions and rewards): the next state depends *only* on the current state and action, not the entire history leading up to it. That gives us computational simplicity, tractable local planning, and a huge design responsibility—your state must pack in everything relevant to the future.

> [!warning] Don't Starve Your State
> A single static frame of a moving ball violates the Markov property because identical pictures can move in opposite directions without velocity. You have to include velocity features or stack frames to restore Markovianity.

Because transitions $T(s, a, s')$ are **stochastic**, memorizing a fixed list of moves (open-loop) fails the moment physics or luck nudges you sideways. You need a reactive, closed-loop policy conditioned on whatever state actually shows up.

To handle both **episodic** tasks (which end) and **continuing** tasks (which never end) with one formula, we discount future rewards:

$$
G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}
$$

In plain English, $G_t$ adds up every future reward, shrinking each step further into the future by a factor of $\gamma$. In continuing tasks with bounded rewards, keeping $\gamma < 1$ stops the sum from blowing up to infinity. It also sets the agent's personality: for a $+10$ reward four steps away ($k = 3$), a myopic $\gamma = 0.25$ shrinks it down to about $0.156$, while a far-sighted $\gamma = 0.95$ keeps it at $8.57$—literally changing which policy counts as **optimal** ($\pi^*$, maximizing expected return from every state simultaneously). A **reflex agent** acts instantly without lookahead; an offline **planning agent** solves the MDP once to get $\pi^*$ and then runs at reflex speed.

---

# 11.2 Value-Based RL: From Bellman Equations to Deep Q-Networks

## Scoring States and Actions Without Endless Rollouts

Keep this three-step ladder straight: immediate **reward** ($r_t$), actual trajectory **return** ($G_t$), and expected **value** ($V^\pi(s)$ or $Q^\pi(s, a)$). (And watch out for another overloaded word: *value* meant an attention projection matrix in Week 5 and a minimax payoff in Week 9.)

- **State-value** $V^\pi(s)$ asks: *"How much total discounted reward do I expect starting from state $s$?"*
- **Action-value** $Q^\pi(s, a)$ asks: *"How much do I expect if I start in $s$, force action $a$, and then follow $\pi$?"*

That subtle difference matters hugely. Using $V^\pi$ to choose an action forces you to know the transition model $T$ so you can peek at possible next states. Using $Q^\pi$ lets you skip $T$ completely and just pick $\arg\max_a Q(s, a)$—unlocking **model-free control**.

How do you compute values without simulating infinite futures? By factoring $\gamma$ out of $G_t$, you get a tidy recursive trick—the **Bellman expectation equation**:

$$
V(s) = \mathbb{E}\left[ R + \gamma V(s') \right]
$$

In plain English, a state's value is just the reward you expect right now plus the discounted value of wherever you land next. If stepping out of $s$ gives $r = 1$ and lands in a state worth $V(s') = 10$ with $\gamma = 0.9$, then $V(s) = 1 + 0.9 \times 10 = 10$—no endless rollout required. Replace the policy average with a $\max$ over actions and you get the **Bellman optimality principle** defining $V^*$ and $Q^*$.

When you *do* know exact $T$ and $R$ (**model-based**), **Dynamic Programming (DP)** solves the MDP directly: **Value Iteration** repeatedly applies Bellman optimality updates until values settle, while **Policy Iteration** alternates evaluating the current policy and greedily improving it. The catch? Real-world environments rarely hand over exact $T$ and $R$, and sweeping every state becomes impossible when state spaces explode.

## Tabular Q-Learning: Learning by Trial and Error

**Tabular Q-learning** throws away the need for $T$. It keeps a giant $|S| \times |A|$ table of $Q(s, a)$ guesses and updates them on the fly using **$\epsilon$-greedy** exploration (pick a random action with probability $\epsilon$, otherwise exploit the highest Q-value) and the **Temporal-Difference (TD)** update:

$$
Q(s, a) \leftarrow Q(s, a) + \alpha \left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]
$$

In plain English, nudge your old guess a small step ($\alpha$) toward a better guess built from the reward you just got plus the discounted best future Q-value (**TD target**). The gap inside the brackets is the **TD error** $\delta$. Updating a guess using *another learned guess* rather than waiting for the episode to finish is called RL **bootstrapping** (totally different from statistical resampling with replacement!). Notice too that Q-learning is **off-policy**: the agent acts with an exploratory $\epsilon$-greedy **behavior policy**, yet updates toward a greedy $\max$ **target policy**. That means it can learn from exploratory or even historical transitions.

## Scaling Up: Deep Q-Networks (DQN)

Tables hit a brick wall on continuous coordinates or raw pixels—states never repeat and tables blow past memory. **Deep Q-Networks (DQN)** swap the lookup table for a neural network $Q(s, a; \theta)$ that takes state $s$ and spits out one Q-value per discrete action in a single forward pass, allowing instant $\arg\max$ selection while letting similar states generalize via shared hidden features.

Naive neural Q-learning, however, tends to explode for two reasons: consecutive transitions are heavily correlated (breaking SGD's i.i.d. assumption and causing **catastrophic forgetting**), and the Bellman target shifts every single time you tweak $\theta$—like chasing a moving goalpost. DQN fixes both with two signature tricks:

1. **Experience Replay Buffer:** A fixed-capacity circular queue storing transitions $(s, a, r, s')$. Training samples **random mini-batches**, breaking temporal correlation and reusing past data efficiently. (Only legal because Q-learning is off-policy!)
2. **Frozen Target Network:** A periodically copied twin $Q(s, a; \theta^-)$ used strictly to compute stationary Bellman targets $y = r + \gamma \max_{a'} Q(s', a'; \theta^-)$, synced from the online network only every $C$ updates (e.g., $C = 1{,}000$ steps in theory).

---

# 11.3 Policy-Based and Actor–Critic Methods

## Going Straight for the Policy: REINFORCE

Value-based DQN still has two blind spots: picking $\arg\max_a Q$ breaks down on **continuous action spaces**, and it produces deterministic policies that cannot naturally play randomized optimal strategies (like poker). **Policy gradient methods** flip the script: parameterize a differentiable policy $\pi_\theta(a \mid s)$ directly (softmax for discrete choices, Gaussian mean/std for continuous actions) and run **gradient ascent** on expected return $J(\theta)$ to boost good actions and dampen bad ones.

**REINFORCE** is the classic **Monte Carlo** way to do it: run a full episode to completion, use the real observed return (zero bootstrapping, unbiased gradients), and apply the **log-derivative trick**—which neatly sidesteps differentiating through unknown transition dynamics $T$. Wait until the episode ends, then nudge weights via the **score function** $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ weighted by return $G_t$. Because $J(\theta)$ is non-convex, expect a **local optimum**, not a guaranteed global best.

The headache with vanilla REINFORCE? Brutal **variance** and poor **on-policy data efficiency** (every weight update makes old rollouts stale, so no replay buffer). Two zero-bias tricks tame the variance:
- **Causality (reward-to-go):** An action at step $t$ cannot cause rewards earned *before* step $t$, so only sum rewards from $t$ onward.
- **Baselines and the Advantage Function:** If every move in a great state pays $+90$ or $+100$, raw returns still praise the worse move. Subtracting a state-dependent baseline $V(s)$ introduces zero bias in expectation and centers updates on *relative* quality:

$$
A(s, a) = Q(s, a) - V(s)
$$

In plain English, advantage measures how much better or worse action $a$ turned out compared to what you normally expect in state $s$. Positive advantage gets reinforced; negative gets pushed down.

## Actor–Critic, A2C, and PPO

Once you introduce a learned value function $V_w(s)$ alongside the policy, you get an **Actor–Critic** team: the **Actor** ($\pi_\theta$) chooses actions and updates from advantage signals, while the **Critic** ($V_w$) evaluates states via low-variance TD bootstrapping.

**Advantage Actor–Critic (A2C)** wires this up with three pieces: advantage-centered updates, a 1-step TD bootstrapped advantage estimate ($r_t + \gamma V_w(s_{t+1}) - V_w(s_t)$), and **synchronous parallel workers** that all collect experience and pause at a synchronization barrier before one unified update (stopping stale gradients from drifting).

Still, taking too big a policy step can trigger **policy collapse**—one terrible update generates terrible trajectories that poison training—and A2C throws each batch away after one step. **Proximal Policy Optimization (PPO)** fixes both with a clipped trust region around the old policy $\pi_{\theta_{\text{old}}}$. Using the **probability ratio** $r_t(\theta) = \pi_\theta(a_t \mid s_t) / \pi_{\theta_{\text{old}}}(a_t \mid s_t)$ (note: *not* scalar step reward $r_t$!), PPO maximizes:

$$
L^{\text{CLIP}}(\theta) = \mathbb{E}_t \left[ \min\Big( r_t(\theta)\,\hat{A}_t, \; \operatorname{clip}\!\big(r_t(\theta),\, 1 - \epsilon,\, 1 + \epsilon\big)\,\hat{A}_t \Big) \right]
$$

In plain English, PPO lets the new policy move closer to good actions and away from bad ones, but chops off the incentive to move beyond $[1 - \epsilon, 1 + \epsilon]$ (typically $\epsilon \approx 0.1\text{--}0.2$, so $[0.8, 1.2]$). For positive advantage, crossing $1.2$ flattens the gradient to stop over-reinforcement; for negative advantage, dropping below $0.8$ flattens it to stop over-suppression. Keeping $\pi_\theta$ tethered near $\pi_{\theta_{\text{old}}}$ lets PPO safely **reuse each rollout batch for multiple gradient epochs**.

| Algorithm | Return / Signal Estimate | Bootstrapping | Data Reuse / Sample Efficiency | Key Stabilization Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **REINFORCE** | Full Monte Carlo return $G_t$ (or reward-to-go) | No | Single update per rollout (low) | Causality constraint & state baseline |
| **A2C** | Advantage $A(s, a)$ via critic $V_w(s)$ | Yes | Single synchronized update (moderate) | Bootstrapped advantage + parallel workers |
| **PPO** | Advantage $\hat{A}_t$ with ratio $r_t(\theta)$ | Yes | Multiple epochs per batch (high) | Clipped policy ratio in $[1 - \epsilon, 1 + \epsilon]$ |

---

# 11.4 RL in the Wild: Games, Robotics, and LLMs

Every real-world RL system uses the exact same cycle—**Agent, Environment, Reward, Policy**—so what actually changes from domain to domain? Mostly how rewards are built and how expensive it is to fail.

| Dimension | Game Playing (Atari, AlphaGo) | Robotics (Physical Control) | Large Language Models (Reasoning & Alignment) |
| :--- | :--- | :--- | :--- |
| **Environment** | Cheap simulated game / emulator | Physical world or physics simulator | Prompt / multi-turn conversation |
| **Reward Signal** | Explicit discrete score (e.g., $+1$) | Dense, continuous, hand-engineered multi-term objective | Verifiable outcome checkers or learned Reward Model |
| **Failure / Rollout Cost** | Negligible (billions of cheap steps) | High (hardware wear, safety limits) | Expensive inference & costly human labels |
| **Main Bottleneck** | Exploration & long-horizon credit assignment | Careful reward engineering to avoid loopholes | Defining quality rewards & scaling verifiable feedback |

In **games**, rewards can be **sparse** (you only hear who won at the end), yet free simulation lets agents run billions of tries. In **robotics**, random flailing rarely stumbles into a goal, so engineers craft **dense, continuous rewards** balancing progress against energy use and instability.

In **LLM post-training** (bridging Week 6), there is a sharp divide worth remembering for exams: **Supervised Fine-Tuning (SFT) teaches imitation** (copying curated reference answers via cross-entropy), while **RL teaches capability**—rewarding **verifiable outcomes** (like exact math correctness or passing unit tests) lets models discover reasoning paths never seen in SFT data. That is how frontier reasoning systems like **DeepSeek-R1** elicit **chain-of-thought reasoning**. For subjective qualities like tact and safety where no checker exists, **RLHF** turns human pairwise rankings into a learned reward signal—while newer reasoning pipelines also tap **automated verifiers** paired with methods like **GRPO** and **GSPO** to cut labeling costs.

---

# 11.5 Aligning LLMs: The Three-Stage RLHF Pipeline

Base LLMs from Week 6 just predict the next likely web token—they have no built-in compass for truthfulness, helpfulness, or safety, and you cannot write "tact" or "ethics" as a closed-form equation. **RLHF** solves this with a simple philosophy: *model human values through comparative interaction.*

```mermaid
flowchart LR
    A["Base LLM"] --> B["Stage 1: SFT (Policy pi_SFT)"]
    B --> C["Stage 2: Human Pairwise Rankings -> Reward Model r_phi"]
    B --> D["Stage 3: PPO + KL Penalty vs pi_SFT"]
    C --> D
    D --> E["Aligned LLM (Policy pi_theta)"]
```

- **Stage 1 — Supervised Fine-Tuning (SFT):** Train the base LLM with cross-entropy on curated instruction–response examples to produce $\pi_{\text{SFT}}$. Remember the key insight: **SFT sets a behavioral floor, not a ceiling**, because cross-entropy treats every example equally instead of ranking "okay" vs. "great."
- **Stage 2 — Reward Modeling (Bradley–Terry):** Human raters compare candidate outputs **side by side** ($y_w \succ y_l \mid x$). Pairwise choices are easier and more consistent than assigning arbitrary 1–10 scores. A **Reward Model** $r_\phi(x, y)$ learns scalar scores via the **Bradley–Terry model**:

$$
P(y_w \succ y_l \mid x) = \sigma\!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
$$

In plain English, the bigger the score gap between the winning and losing answer, the closer the sigmoid probability $\sigma$ pushes toward $1$ (for example, $r_\phi = 2.0$ vs. $0.0$ gives $\sigma(2.0) \approx 0.88$). Once trained, $r_\phi$ grades huge batches of completions automatically.

- **Stage 3 — Policy Optimization (PPO + KL Penalty):** Now the LLM *is* the RL agent ($\pi_\theta(y \mid x)$), token choices are actions, and the frozen $r_\phi(x, y)$ hands out the reward. The dangerous trap here is **reward hacking (catastrophic drift)**: optimizing blindly against a proxy reward model causes the LLM to exploit quirks and babble incoherent high-scoring nonsense. The leash is a **KL-divergence penalty** (Week 1 / Week 8) anchoring $\pi_\theta$ near $\pi_{\text{SFT}}$:

$$
R_{\text{total}}(x, y) = r_\phi(x, y) - \beta \, D_{\text{KL}}\!\left(\pi_\theta(y \mid x) \,\|\, \pi_{\text{SFT}}(y \mid x)\right)
$$

In plain English, chase high reward scores, *unless* you stray too far from your sensible SFT starting point—$\beta$ controls how tight that leash is. **PPO** then updates $\pi_\theta$ with clipped steps against $R_{\text{total}}$.

---

# 11.6 Lab Walkthrough: PyTorch DQN on `CartPole-v1`

Synthesizing `Module_11_EL_.ipynb`, the lab builds a classic DQN (Mnih et al., 2015) on Gymnasium's `CartPole-v1`: a $4$-dimensional continuous Markovian state (cart position, cart velocity, pole angle, pole angular velocity), $2$ discrete actions, $+1$ reward per upright step, and a $500$-step max benchmark. Built with Gymnasium `1.3.0`, PyTorch `2.8.0`, and NumPy `1.26.4` on CPU (seeds pinned to `42`).

Here is how the pieces map cleanly back to Section 11.2:
- **`ReplayBuffer`:** A `deque(maxlen=10000)` circular queue storing `(state, action, reward, next_state, done)` tuples. Sampling $64$ random transitions casts continuous fields (including `done`) to `float32`, while actions become `long` indices so PyTorch's `.gather(...)` can pluck out Q-values for the actions actually taken.
- **`QNetwork`:** A 3-layer MLP (`4 -> 128 -> 128 -> 2`) with ReLU hidden layers and **no final activation**, so predicted Q-values stay unbounded real numbers.
- **`DQNAgent` & Loss:** Maintains `q_net` ($\theta$, updated by Adam at `lr=1e-3`) and `target_net` ($\theta^-$, synced every $10$ episodes). Targets are computed under `torch.no_grad()` with **terminal masking**:

$$
y_i = r_i + (1 - d_i)\,\gamma \max_{a'} Q_{\text{target}}(s'_i, a'; \theta^-)
$$

In plain English, when an episode ends ($d_i = 1$), $(1 - d_i)$ becomes $0$, shutting off fake future value beyond termination. Rather than MSE, the lab uses **Smooth L1 (Huber) loss** so huge early TD errors scale linearly instead of blowing up gradients.

- **Stopping Flags & Exploration:** Gymnasium splits termination into `terminated` (pole fell / physical failure) and `truncated` (hit the $500$-step cap), merged via `done = terminated or truncated`. Over $250$ episodes ($\gamma = 0.99$), $\epsilon$ decays multiplicatively from $1.0 \to 0.01$ (`0.985` per episode).
- **What Actually Happened:** The 25-episode rolling average started slow while exploring and filling the buffer ($30.5$ at Ep 25, $34.9$ at Ep 50), jumped sharply ($81.0$ at Ep 75, $100.1$ at Ep 100, $123.4$ at Ep 125), hit a classic non-stationary dip as shifting policies changed the buffer distribution ($100.7 \to 91.1 \to 93.2$), and climbed back to $141.6$ by Ep 250—showing both real learning and why target syncs, Huber loss, and annealed $\epsilon$ matter.

> [!summary] Looking Ahead to Week 12
> Full three-stage RLHF aligns frontier models with big compute and preference datasets; next week pivots to practical, lightweight adaptation and deployment with **LoRA/QLoRA, RAG, and AI Agents**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **MDP $(S, A, T, R, \gamma)$** | Mathematical blueprint for sequential decisions obeying the Markov property |
| **State ($s$) vs. Observation ($o$)** | Full true world snapshot vs. partial/noisy view (POMDP) |
| **Reward ($r_t$) vs. Return ($G_t$)** | Immediate step feedback vs. cumulative discounted future reward |
| **Credit Assignment Problem** | Figuring out which earlier actions caused a delayed reward |
| **Bootstrapping (RL)** | Updating a value guess using *another learned value guess* (not resampling data) |
| **Off-Policy vs. On-Policy** | Learning from a different policy's data (Q-learning/DQN) vs. requiring fresh rollouts from the current policy (REINFORCE) |
| **Experience Replay & Target Net** | DQN's two stabilizers: decorrelate batches and freeze moving Bellman goalposts |
| **Advantage $A(s, a)$** | How much better/worse an action is than the state's baseline average ($Q - V$) |
| **PPO Clipping** | Caps the policy probability ratio inside $[1-\epsilon, 1+\epsilon]$ to prevent policy collapse and enable multi-epoch reuse |
| **Reward Hacking** | Policy exploiting flaws in a proxy reward model (prevented in RLHF by KL penalty to $\pi_{\text{SFT}}$) |
| **Bradley–Terry Model** | Pairwise preference model converting human rankings ($y_w \succ y_l$) into scalar Reward Model scores |

## If Asked in the Exam

1. **Why do we need DQN instead of tabular Q-learning, and what breaks when you just plug in a neural net?** Mention state-space explosion/no generalization in tables; then hit the two instabilities (correlated sequential data → catastrophic forgetting; non-stationary moving targets) and the two fixes (**experience replay** + **frozen target network**), explicitly noting off-policy learning makes replay valid.
2. **Contrast value-based (DQN) vs. policy-based/Actor–Critic (REINFORCE, A2C, PPO).** Lead with DQN's two limits (continuous actions, stochastic policies). Trace the arc: REINFORCE (MC, unbiased, high variance, low reuse) → reward-to-go & zero-bias baseline/advantage → A2C (TD-bootstrapped critic + sync parallel workers) → PPO (clipped ratio $r_t(\theta)$, no policy collapse, multi-epoch reuse).
3. **Compare RL across games, robotics, and LLMs.** Anchor on the universal loop and contrast sparse vs. dense rewards, rollout/failure cost, and main bottlenecks (credit assignment vs. reward engineering vs. alignment/verifiers). Cite SFT = imitation vs. RL = capability (**DeepSeek-R1**, **GRPO/GSPO**).
4. **Walk through the three-stage RLHF pipeline and why each stage exists.** Base LLM lacks human values → Stage 1 **SFT** (behavioral floor $\pi_{\text{SFT}}$) → Stage 2 **Reward Modeling** (pairwise rankings + Bradley–Terry) → Stage 3 **PPO + KL penalty** (prevents reward hacking/catastrophic drift).
5. **Explain key CartPole-v1 DQN implementation choices.** Mention `ReplayBuffer` (`deque`, `long` actions for `.gather`), MLP `4->128->128->2` (unbounded output), terminal masking $(1 - d_i)$, `terminated` vs. `truncated`, Smooth L1 loss, annealed $\epsilon$-greedy, and periodic target sync every 10 episodes.

## Common Traps to Avoid

- **Overloaded notation:** In RL, *state* is external world config (not RNN $h_t$); *value* is expected discounted return (not attention matrix $V$ or GAN payoff); and in PPO, $r_t(\theta)$ is the **probability ratio**, *not* the immediate scalar reward $r_t$.
- **Forgetting why $\gamma$ changes behavior:** $\gamma$ is not just a math convergence trick for continuing tasks—changing it changes the effective planning horizon and alters which policy is optimal.
- **Confusing SFT with alignment:** SFT sets a **behavioral floor, not a ceiling**; cross-entropy treats all demonstrations equally without ranking better vs. worse outputs.
- **Calling RL bootstrapping "resampling":** TD bootstrapping updates an estimate from another learned estimate, and skipping the terminal mask $(1 - d_i)$ mistakenly bootstraps future value past the end of an episode.
