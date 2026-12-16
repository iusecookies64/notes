Models in Weeks 1–10—supervised networks, Transformers, VAEs, GANs, and Diffusion Models—learn from static, pre-collected datasets whose distributions do not depend on model predictions. **Reinforcement Learning (RL)** removes the static-dataset assumption: an agent interacts sequentially with a dynamic environment, alters future states through its actions, and optimizes long-horizon behavior from delayed scalar rewards.

We formalize sequential decision-making as a **Markov Decision Process (MDP)** (`11.1`), derive **Value Functions, Bellman Equations, Tabular Q-Learning, and Deep Q-Networks (DQN)** (`11.2`), extend to continuous and stochastic control via **Policy Gradients (REINFORCE), Actor–Critic, A2C, and PPO** (`11.3`), contrast RL reward structures across games, robotics, and reasoning LLMs (`11.4`), detail the three-stage **RLHF** alignment pipeline (`11.5`), and implement a complete PyTorch **DQN** agent on `CartPole-v1` (`11.6`).

# 11.1 Introduction to Reinforcement Learning and Markov Decision Processes

## Introduction to Reinforcement Learning

Whereas supervised and generative learning model static data distributions, **Reinforcement Learning (RL)** optimizes **sequential decision making** via trial and error without supervisory action labels. The agent balances **exploration** (sampling unfamiliar actions to learn environment dynamics) against **exploitation** (selecting actions with highest estimated return). All RL algorithms build on five core elements: **agent**, **environment**, **state**, **action**, and **reward**.

### The Agent–Environment Interaction Loop

> [!abstract] Definition: Agent–Environment Interaction Loop
> At each discrete time step $t = 0, 1, 2, \dots$:
> 1. The **agent** observes the current **state** $s_t$ (or partial **observation** $o_t$) and selects an **action** $a_t$.
> 2. The **environment** (all dynamics outside the agent's direct control) receives $a_t$ and returns a scalar **reward** $r_t$ and the **next state** $s_{t+1}$.
> 3. The agent updates its decision-making parameters from the transition $(s_t, a_t, r_t, s_{t+1})$.

> [!figure] Figure Placeholder: Figure 11.1 - Clockwise agent–environment interaction loop showing action $a_t$ leaving the agent into the environment and reward $r_t$ together with next state $s_{t+1}$ returning across the agent–environment boundary.

A complete interaction sequence from initial state to termination is an **episode** (or **trajectory**). The **agent–environment boundary** is a modeling boundary defined by control: everything not directly controlled by the agent (physics, rules, sensor noise, actuators, and other agents/opponents) belongs to the environment. Only actions cross outward, and states/observations plus rewards return inward.

### State vs. Observation

> [!note] Overloaded Term: State
> In RNNs and LSTMs (Week 4), *state* denotes an internal network hidden vector $h_t$. In RL, **state** $s_t$ denotes the external configuration of the environment at time $t$.

> [!abstract] Definition: State ($s$) vs. Observation ($o$)
> - A **state** $s$ is the complete, true environment configuration (**fully observable**, where $o_t = s_t$, e.g., complete chess board positions).
> - An **observation** $o$ is a partial, filtered, or noisy view of the underlying state (**partially observable**, e.g., a camera-limited robot field of view).

> [!figure] Figure Placeholder: Figure 11.2 - Comparison of a fully observable board (complete state $s$ visible) versus a partially observable board (only squares within a camera cone reach the agent as observation $o$, with remaining squares hidden).

Partially observable settings form a **Partially Observable MDP (POMDP)**, where optimal decision-making requires inferring hidden state from history (e.g., frame stacking or recurrent hidden states $h_t$).

### Action Spaces and Policies

| Action Space Type | Mathematical Form | Concrete Examples | Algorithmic Implication |
| :--- | :--- | :--- | :--- |
| **Discrete** | Finite set of named choices | *Left, right, jump, fire* in video games or grid navigation | Agent selects one option from a finite menu |
| **Continuous** | Real-valued vectors within bounded ranges | Joint torques sent to a robotic arm | Infinite possibilities; agent outputs continuous quantities rather than menu choices |

Value-maximization methods ($\arg\max_a Q(s, a)$) apply directly to discrete menus, whereas continuous action spaces motivate direct policy optimization (Section 11.3).

> [!abstract] Definition: Policy ($\pi$)
> A **policy** $\pi$ specifies the agent's action-selection rule:
> - **Stochastic:** $\pi(a \mid s)$ maps state $s$ to a conditional probability distribution over actions $a$.
> - **Deterministic:** $\pi(s)$ maps state $s$ directly to a single action.

All value functions, Bellman updates, and replay mechanisms exist to learn an optimal policy $\pi$.

### Reward vs. Return

Optimizing delayed consequences induces the **credit assignment problem**: determining which earlier actions caused a reward observed many steps later.

> [!abstract] Definition: Reward ($r_t$) vs. Return ($G_t$)
> - **Reward ($r_t$):** Immediate scalar feedback returned by the environment at step $t$.
> - **Return ($G_t$):** Cumulative discounted sum of future rewards from step $t$ onward. **The agent optimizes expected return, not immediate reward.**

> [!example] Example: Immediate Reward vs. Long-Run Return in Chess
> Suppose a chess-playing agent faces a tactical position where sacrificing a valuable piece immediately incurs a negative step reward $r_t < 0$, yet forces a checkmate sequence several moves later that yields a large positive terminal reward. Compare how an agent optimizing immediate reward $r_t$ behaves versus an agent optimizing cumulative return $G_t$.

**Solution:**
An agent maximizing immediate reward $r_t$ acts myopically, rejects any move with $r_t < 0$, retains the piece, and misses the forced checkmate. An agent optimizing cumulative return $G_t$ evaluates the full post-action trajectory: absorbing $r_t < 0$ for the sacrifice yields a larger discounted sum $G_t$ once the terminal checkmate reward is included. $\blacksquare$

## Markov Decision Processes (MDPs)

### Formal MDP Formulation

> [!abstract] Definition: Markov Decision Process (MDP)
> A **Markov Decision Process** is defined by the tuple $(S, A, T, R)$ with discount factor $\gamma \in [0, 1]$:
> - $S$: **State space** (set of environment states $s$).
> - $A$: **Action space** (set of available actions $a$).
> - $T$: **Transition function** $T(s, a, s') = P(s' \mid s, a)$, defining next-state probabilities.
> - $R$: **Reward function** mapping transitions (e.g., $R(s, a)$ or $R(s, a, s')$) to scalar rewards $r$.

### The Markov Property

Generalizing the **Markov property** from diffusion chains (Week 10) to include actions $A_t$ and rewards $R_t$:

> [!abstract] Definition: The Markov Property
> A process satisfies the **Markov property** if the next-state distribution depends solely on the current state and action, conditionally independent of prior history:
> $$
> P(S_{t+1} = s' \mid S_t = s, A_t = a) = P(S_{t+1} = s' \mid S_0, A_0, \dots, S_t = s, A_t = a)
> $$

Three consequences follow: (1) **computational simplicity** (no growing history required at inference), (2) **tractable local planning** over states rather than exponential histories, and (3) **state design responsibility** ($s_t$ must capture all decision-relevant variables).

> [!warning] Practical Pitfall: Violating the Markov Property
> Omitting dynamical variables (e.g., velocity or opponent history) from $s_t$ violates the Markov property—identical observations evolve differently. For instance, a single static frame of a moving ball lacks velocity, requiring velocity features or frame stacking to restore Markovianity.

### Stochastic Transitions

MDPs model nondeterminism via **stochastic transitions** $T(s, a, s')$ satisfying $\sum_{s' \in S} T(s, a, s') = 1$ for every $(s, a)$.

> [!figure] Figure Placeholder: Figure 11.3 - Stochastic transition fan showing a single state–action pair $(s, a)$ branching into multiple possible successor states $s'$, each weighted by its transition probability $T(s, a, s')$.

Because identical actions can yield different outcomes, open-loop action scripts fail; agents must learn reactive closed-loop **policies** conditioned on observed realized states $s'$.

### Discounted Return and the Discount Factor ($\gamma$)

Tasks are either **episodic** (terminating at finite horizon $T$) or **continuing** (unbounded horizon). Both are unified via the **discount factor** $\gamma \in [0, 1]$:

> [!abstract] Definition: Discounted Return ($G_t$)
> $$
> G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}
> $$
> In episodic tasks, post-terminal rewards are $0$; in continuing tasks with bounded single-step rewards, $\gamma < 1$ guarantees finite convergence of the infinite series.

Discounting reshapes the effective planning horizon: for a $+10$ reward arriving $4$ steps ahead ($k = 3$, weight $\gamma^3$), a myopic $\gamma = 0.25$ discounts it to $10 \times 0.25^3 \approx 0.156$, whereas a far-sighted $\gamma = 0.95$ retains $10 \times 0.95^3 \approx 8.57$. Thus $\gamma$ alters which policy is optimal.

> [!figure] Figure Placeholder: Figure 11.4 - Illustrative comparison of exponential discount weights $\gamma^k$ over future steps for a myopic agent ($\gamma = 0.25$, rapid collapse) versus a far-sighted agent ($\gamma = 0.95$, slow decay).

### Policies, Optimal Policies, and Planning vs. Reflex Agents

1. **Deterministic Policy ($a = \pi(s)$):** Fixed action per state.
2. **Stochastic Policy ($\pi(a \mid s)$):** Distribution over actions; essential for exploration and mixed equilibria in adversarial games (e.g., poker, rock–paper–scissors).
3. **Optimal Policy ($\pi^*$):** Maximizes expected discounted return from **every state $s \in S$ simultaneously**.

> [!note] Reflex Agents vs. Planning Agents
> A **reflex agent** acts instantaneously from current state without lookahead. A **planning agent** solves the MDP offline to obtain $\pi^*$ and executes it at runtime as a fast state-to-action lookup combining reflex speed with long-horizon optimality.

> [!summary] Key Takeaways from Section 11.1
> - RL optimizes long-run discounted return $G_t$ via trial-and-error interaction across the agent–environment boundary.
> - States $s$ are complete environment descriptions; observations $o$ are partial views (POMDPs).
> - MDPs $(S, A, T, R)$ with $\gamma \in [0, 1]$ rely on the Markov property and stochastic transitions $T(s, a, s')$ to define optimal policies $\pi^*$.

To compute $\pi^*$ without simulating complete infinite trajectories, Section 11.2 introduces value functions and the recursive Bellman decomposition.

---

# 11.2 Value-Based Reinforcement Learning Methods

## Value Functions and the Bellman Equation

### State-Value and Action-Value Functions

> [!note] Overloaded Term: Value
> Across the course, *value* denotes the attention projection matrix $V$ (Week 5), the minimax game payoff $V(D, G)$ (Week 9), and here in RL the **expected cumulative discounted future return**.

Keep the three-level hierarchy distinct: immediate **reward** $r_t$, trajectory **return** $G_t$, and expected **value** $V^\pi(s)$ or $Q^\pi(s, a)$.

> [!abstract] Definition: State-Value Function $V^\pi(s)$ and Action-Value Function $Q^\pi(s, a)$
> - **State-Value Function:**
>   $$
>   V^\pi(s) = \mathbb{E}_\pi \left[ G_t \mid S_t = s \right]
>   $$
> - **Action-Value Function (Q-value):**
>   $$
>   Q^\pi(s, a) = \mathbb{E}_\pi \left[ G_t \mid S_t = s, A_t = a \right]
>   $$
> where $\mathbb{E}_\pi[\cdot]$ averages over policy stochasticity and environment transitions $T$.

Whereas $V^\pi(s)$ requires knowing $T(s, a, s')$ to evaluate candidate next states during action selection, $Q^\pi(s, a)$ scores each $(s, a)$ directly, enabling model-free control via $\arg\max_a Q(s, a)$.

### The Bellman Equation and Backup Diagrams

Factoring $\gamma$ out of $G_t$ yields the recursive identity:
$$
G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = r_{t+1} + \gamma \left( r_{t+2} + \gamma r_{t+3} + \dots \right) = r_{t+1} + \gamma G_{t+1}
$$
Taking expectations gives the **Bellman expectation equation**:

> [!theorem] Bellman Expectation Equation
> For policy $\pi$, state values satisfy the self-consistency recursion
> $$
> V(s) = \mathbb{E}\left[ R + \gamma V(s') \right]
> $$
> where $R$ is the immediate reward and $s'$ is the successor state under $\pi$ and $T$.

For example, if $r = 1$ and $s'$ has $V(s') = 10$ with $\gamma = 0.9$, then $V(s) = 1 + 0.9 \times 10 = 10$ locally without further rollouts. This self-consistency is visualized via a **Bellman backup diagram**:

> [!figure] Figure Placeholder: Figure 11.5 - Bellman backup diagram: read top-down from current state $s$ through available actions $a$ to stochastic successor states $s'$; read bottom-up along the backup arrow as value estimates from $s'$ propagate backward to update $V(s)$.

### Optimal Policies and Optimal Value Functions

The **optimal state-value function** $V^*(s) = \max_\pi V^\pi(s)$ and **optimal action-value function** $Q^*(s, a) = \max_\pi Q^\pi(s, a)$ satisfy the **Bellman optimality principle**, replacing policy expectation with $\max_{a \in A}$ over immediate reward plus discounted optimal successor value. Once $Q^*(s, a)$ (or $V^*(s)$ with $T$) is known, optimal control reduces to a **one-step greedy lookahead** $\arg\max_a Q^*(s, a)$; computational effort lies entirely in solving for $V^*$ or $Q^*$.

### Dynamic Programming: Value Iteration and Policy Iteration

When exact $T$ and $R$ are known (**model-based** planning), **Dynamic Programming (DP)** sweeps exhaustively over $S$:
1. **Value Iteration:** Iteratively applies the Bellman optimality update across all states until $V(s) \to V^*(s)$.
2. **Policy Iteration:** Alternates **Policy Evaluation** (solving $V^\pi$ via Bellman expectation sweeps) and **Policy Improvement** (updating $\pi$ greedily with respect to $V^\pi$) until convergence.

> [!warning] The Model-Based Bottleneck
> Both Value Iteration and Policy Iteration require exact transition dynamics $T(s, a, s')$, known rewards $R$, and exhaustive sweeps over all states—prohibitive in unknown or high-dimensional/continuous domains.

## Q-Learning and Deep Q-Networks (DQN)

### Tabular Q-Learning

**Tabular Q-learning** removes the need for $T(s, a, s')$ (**model-free**), maintaining a $|S| \times |A|$ lookup table of $Q(s, a)$ estimates updated directly from sampled transitions $(s, a, r, s')$:

1. **$\epsilon$-Greedy Action Selection:** With probability $1 - \epsilon$, exploit $\arg\max_a Q(s, a)$; with probability $\epsilon$, select an action uniformly at random from $A$.
2. **Temporal-Difference (TD) Update:**

> [!theorem] Tabular Q-Learning Update Rule
> $$
> Q(s, a) \leftarrow Q(s, a) + \alpha \underbrace{\left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]}_{\text{Temporal-Difference (TD) Error}}
> $$
> where $r + \gamma \max_{a'} Q(s', a')$ is the **TD target**, $\delta = r + \gamma \max_{a'} Q(s', a') - Q(s, a)$ is the **TD error**, $\alpha \in (0, 1]$ is the learning rate, and $\gamma \in [0, 1]$ is the discount factor.

For instance, if $Q(s, a) = 4.0$, $\gamma = 0.9$, $\alpha = 0.1$, $r = 1.0$, and $\max_{a'} Q(s', a') = 6.0$, the TD target is $1.0 + 0.9(6.0) = 6.4$, giving $\delta = +2.4$ and $Q(s, a) \leftarrow 4.0 + 0.1(2.4) = 4.24$.

- **Bootstrapping (RL vs. Statistics):** In statistics, bootstrapping resamples data with replacement; in TD learning, **bootstrapping** means updating a value estimate using another learned value estimate ($\max_{a'} Q(s', a')$) rather than waiting for full episode return $G_t$.
- **Off-Policy Learning:** The **behavior policy** ($\epsilon$-greedy) differs from the **target policy** ($\max_{a'} Q(s', a')$, greedy). Thus Q-learning learns $Q^*$ from exploratory or historical transitions.

Tabular Q-learning fails when $|S|$ is continuous or high-dimensional (e.g., raw pixels), where tables cannot fit in memory and states rarely repeat, preventing generalization.

### Deep Q-Networks (DQN) Architecture

**Deep Q-Networks (DQN)** approximate $Q(s, a; \theta)$ via a neural network mapping state $s$ directly to a vector of $|A|$ action Q-values in a single forward pass for $O(1)$ $\arg\max$ selection.

| DQN Layer Stage | Role in Architecture | Functional Benefit |
| :--- | :--- | :--- |
| **Input Layer** | Receives raw pixel frames or a continuous state vector $s$ | Handles high-dimensional or continuous sensory inputs directly |
| **Hidden Layers** | Convolutional layers (for visual inputs) followed by fully connected layers | Extracts hierarchical features so similar states share representations and **generalize** |
| **Output Layer** | Outputs one scalar Q-value estimate per discrete action | Scores every action in a single forward pass for fast $\arg\max$ selection |

> [!figure] Figure Placeholder: Figure 11.6 - Deep Q-Network architecture showing a state input (raw pixels or state vector) passing through convolutional and fully connected hidden layers to emit one Q-value per discrete action simultaneously.

Weights $\theta$ are trained via gradient descent on MSE or Smooth L1 (Huber) loss between $Q(s, a; \theta)$ and Bellman targets $y$.

### Stabilizing DQN Training: Experience Replay and Target Networks

Naive neural Q-learning diverges due to (1) temporally correlated sequential data violating SGD's i.i.d. assumption (causing **catastrophic forgetting**) and (2) non-stationary targets $y$ shifting on every gradient step to $\theta$.

#### 1. Experience Replay Buffer

> [!abstract] Definition: Experience Replay Buffer
> An **experience replay buffer** is a fixed-capacity circular queue (size $N$) storing transition tuples $(s, a, r, s')$ (and terminal flags). Training samples **random mini-batches** uniformly from the buffer.

> [!figure] Figure Placeholder: Figure 11.7 - Fixed-capacity circular replay buffer storing historical transitions $(s, a, r, s')$, from which randomly shuffled mini-batches spanning diverse time steps are sampled for gradient descent.

Random replay **decorrelates** batches across episodes and improves **data efficiency** by reusing transitions. This remains mathematically valid because Q-learning is **off-policy**.

#### 2. Target Networks

> [!abstract] Definition: Target Network
> A **target network** $Q(s, a; \theta^-)$ is a periodically frozen copy of the online network $Q(s, a; \theta)$ used solely to compute stationary Bellman targets:
> $$
> y = r + \gamma \max_{a'} Q(s', a'; \theta^-)
> $$
> Target weights $\theta^-$ are synchronized from $\theta$ ($\theta^- \leftarrow \theta$) every $C$ updates (e.g., $C = 1{,}000$ steps).

> [!figure] Figure Placeholder: Figure 11.8 - Dual-network DQN training flow: the online Q-network produces predictions $Q(s, a; \theta)$, the periodically frozen target network produces stationary targets $r + \gamma \max_{a'} Q(s', a'; \theta^-)$, and the loss between them updates only $\theta$.

> [!summary] Key Takeaways from Section 11.2
> - $V^\pi(s)$ and $Q^\pi(s, a)$ obey the Bellman recursion $V(s) = \mathbb{E}[R + \gamma V(s')]$; DP solves known MDPs via Value/Policy Iteration.
> - Tabular Q-learning learns $Q^*(s, a)$ model-free and off-policy via $\epsilon$-greedy exploration and TD bootstrapping, but fails on large/continuous state spaces.
> - DQN scales Q-learning to high-dimensional states using neural approximation stabilized by **experience replay** and **frozen target networks**.

Value-based methods still require discrete action enumeration ($\arg\max_a Q$) and yield deterministic policies. Section 11.3 bypasses action-value maximization to optimize policies directly.

---

# 11.3 Policy-Based and Actor-Critic Methods

## Policy Gradient Methods

Value-based $\arg\max_a Q(s, a; \theta)$ methods struggle with **continuous action spaces** (requiring continuous optimization per step) and cannot naturally represent **stochastic optimal policies** (required in partially observable or adversarial games). **Policy gradient methods** optimize the policy directly.

### Direct Policy Optimization

We parameterize a differentiable policy $\pi_\theta(a \mid s)$ (e.g., softmax logits for discrete actions, or Gaussian mean/std for continuous vectors), define expected return $J(\theta)$, and perform **gradient ascent** $\theta \leftarrow \theta + \alpha \nabla_\theta J(\theta)$ to increase the probability of high-return actions and suppress low-return actions.

> [!figure] Figure Placeholder: Figure 11.9 - Illustrative expected return surface $J(\theta)$ showing policy parameter $\theta$ climbing uphill via gradient ascent updates toward higher-return policies.

### The REINFORCE Algorithm (Monte Carlo Policy Gradient)

**REINFORCE** is a **Monte Carlo** policy gradient method using complete episode returns:
1. **Unbiased Gradients:** Empirical returns require no function-approximation bootstrapping.
2. **Full-Episode Requirement:** Updates wait until episode termination (unusable in continuing tasks).
3. **Zero Bootstrapping:** Uses observed returns directly rather than learned value estimates.

To compute $\nabla_\theta J(\theta)$ without differentiating through unknown transition dynamics $T(s, a, s')$, REINFORCE applies the **log-derivative trick**:
$$
\nabla_\theta \pi_\theta(a \mid s) = \pi_\theta(a \mid s)\, \nabla_\theta \log \pi_\theta(a \mid s)
$$
which converts the gradient of an expectation over trajectories into an expectation of $\nabla_\theta \log \pi_\theta(a \mid s)\, G_t$:

> [!theorem] REINFORCE Policy Gradient Update Rule
> $$
> \Delta \theta = \alpha \, \nabla_\theta \log \pi_\theta(a_t \mid s_t) \, G_t
> $$
> where $\alpha > 0$ is the learning rate, $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ is the **score function**, and $G_t$ is the observed return scaling and signing the step.

Each iteration: (1) samples a full episode under $\pi_\theta$, (2) computes returns, (3) evaluates score-weighted gradients, and (4) updates $\theta$ via gradient ascent.

> [!warning] Local vs. Global Optimality
> Because $J(\theta)$ is generally non-convex, policy gradient ascent converges to a **locally optimal** policy rather than a guaranteed global optimum.

### Variance Reduction: Causality Constraints, Baselines, and the Advantage Function

Full-episode Monte Carlo returns suffer from **high variance** across stochastic trajectories. Two techniques reduce variance without introducing bias:

#### 1. Causality Constraint (Reward-to-Go)

Action $a_t$ cannot affect rewards earned prior to step $t$; weighting $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ by $G_0$ adds pure noise. Enforcing causality uses **reward-to-go**:
$$
G_t = \sum_{t' = t}^{T-1} \gamma^{t' - t} r_{t'+1}
$$

#### 2. Baselines and the Advantage Function

Even with reward-to-go, if all actions in a favorable state yield positive returns (e.g., $+90$ vs. $+100$), raw $G_t$ reinforces suboptimal moves. Subtracting a state-dependent **baseline** $V(s)$ centers updates on relative performance:

> [!abstract] Definition: Advantage Function $A(s, a)$
> $$
> A(s, a) = Q(s, a) - V(s)
> $$
> Actions with $A(s, a) > 0$ are reinforced; actions with $A(s, a) < 0$ are suppressed.

Any action-independent baseline $b(s)$ (such as $V(s)$) introduces **zero bias** in expectation because
$$
\mathbb{E}_{a \sim \pi_\theta}\!\left[\nabla_\theta \log \pi_\theta(a \mid s)\, b(s)\right] = b(s)\nabla_\theta \sum_a \pi_\theta(a \mid s) = b(s)\nabla_\theta (1) = 0
$$

## Actor-Critic Methods, A2C, and PPO

### Limitations of Vanilla Policy Gradients

Vanilla REINFORCE suffers from (1) **high Monte Carlo variance** and (2) **severe on-policy data inefficiency** (every gradient update invalidates prior trajectories, prohibiting replay). Replacing full-episode returns with a learned value function yields **Actor–Critic** methods.

### The Actor–Critic Architecture

- **Actor ($\pi_\theta(a \mid s)$):** Updates policy parameters $\theta$ using centered advantage signals.
- **Critic ($V_w(s)$):** Estimates state values via TD bootstrapping from transitions $(s, r, s')$ to supply low-variance advantage estimates.

> [!figure] Figure Placeholder: Figure 11.10 - Actor–Critic feedback loop: the Actor $\pi_\theta(a \mid s)$ selects action $a$, the environment returns next state $s'$ and reward $r$, the Critic $V_w(s)$ updates its value estimate and computes advantage $A(s, a)$, which flows back to guide the Actor's update.

### Advantage Actor-Critic (A2C)

**A2C** combines three elements:
1. **Advantage-Centered Updates:** Scales policy gradients by $A(s, a)$ rather than raw returns.
2. **TD Bootstrapped Advantage:** Replaces full-episode returns with the critic's 1-step TD error:
   $$
   A_t \approx r_t + \gamma V_w(s_{t+1}) - V_w(s_t)
   $$
3. **Synchronous Parallel Workers:** Multiple parallel environment workers gather experience and wait at a **synchronization barrier** before a unified gradient update, preventing stale-policy gradient drift.

### Proximal Policy Optimization (PPO)

Large policy updates cause **policy collapse** (bad trajectories corrupt subsequent training), while A2C discards batches after one step. **PPO** solves both using a clipped trust region around the behavior policy $\pi_{\theta_{\text{old}}}$.

> [!note] Overloaded Notation: $r_t$ vs. $r_t(\theta)$
> Unadorned $r_t$ denotes scalar step reward; $r_t(\theta)$ denotes the **policy probability ratio**:
> $$
> r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}
> $$

At initialization $\theta = \theta_{\text{old}}$, $r_t(\theta) = 1$. PPO confines updates within $[1 - \epsilon, 1 + \epsilon]$ (typically $\epsilon \approx 0.1\text{--}0.2$):

> [!theorem] PPO Clipped Surrogate Objective
> $$
> L^{\text{CLIP}}(\theta) = \mathbb{E}_t \left[ \min\Big( r_t(\theta)\,\hat{A}_t, \; \operatorname{clip}\!\big(r_t(\theta),\, 1 - \epsilon,\, 1 + \epsilon\big)\,\hat{A}_t \Big) \right]
> $$
> where $\hat{A}_t$ is the critic-supplied advantage estimate and $\epsilon > 0$ sets the trust band width.

> [!figure] Figure Placeholder: Figure 11.11 - PPO clipping mechanism illustrating the policy ratio $r(\theta)$ constrained within the trust band $[1 - \epsilon, 1 + \epsilon]$, flattening the objective whenever an update tries to push the policy outside the safe zone.

For $\epsilon = 0.2$ (trust band $[0.8, 1.2]$):
- **$\hat{A}_t > 0$:** Once $r_t(\theta) > 1.2$, $\min(r_t(\theta)\hat{A}_t, 1.2\hat{A}_t) = 1.2\hat{A}_t$ flattens the objective to zero gradient, blocking over-reinforcement.
- **$\hat{A}_t < 0$:** Once $r_t(\theta) < 0.8$, multiplying $0.8$ by $\hat{A}_t < 0$ gives $0.8\hat{A}_t < r_t(\theta)\hat{A}_t$, so $\min$ selects the flat plateau $0.8\hat{A}_t$, blocking excessive suppression while still penalizing moves in the wrong direction.

Because $\pi_\theta$ remains close to $\pi_{\theta_{\text{old}}}$, PPO safely **reuses each rollout batch for multiple gradient epochs**, substantially increasing sample efficiency over A2C.

| Algorithm | Return / Signal Estimate | Bootstrapping | Data Reuse / Sample Efficiency | Key Stabilization Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **REINFORCE** | Full Monte Carlo return $G_t$ (optionally reward-to-go) | No | Single update per rollout (low) | Causality constraint & state baseline |
| **A2C** | Advantage $A(s, a)$ via learned critic $V_w(s)$ | Yes | Single synchronized update per batch (moderate) | Bootstrapped advantage + synchronous parallel workers |
| **PPO** | Advantage $\hat{A}_t$ with probability ratio $r_t(\theta)$ | Yes | Multiple epochs per batch (high) | Clipped policy ratio within $[1 - \epsilon, 1 + \epsilon]$ |

> [!summary] Key Takeaways from Section 11.3
> - Policy gradient methods optimize $\pi_\theta(a \mid s)$ directly via gradient ascent using the log-derivative trick.
> - Causality (reward-to-go) and state baselines ($A(s, a) = Q(s, a) - V(s)$) reduce REINFORCE variance without bias.
> - Actor–Critic (A2C) combines bootstrapped TD advantages with synchronous workers; PPO adds clipped ratio updates in $[1 - \epsilon, 1 + \epsilon]$ enabling safe multi-epoch batch reuse.

Section 11.4 examines how this unified RL formulation operates across games, physical robotics, and LLM reasoning and alignment.

---

# 11.4 Applications of Reinforcement Learning

## The Universal RL Cycle Across Domains

Every RL deployment instantiates the same four components—**Agent**, **Environment**, **Reward**, and **Policy**—differing chiefly in how rewards are specified and collected.

## Gaming vs. Robotics: Contrasting Reward Structures

- **Game Playing (e.g., AlphaGo, Atari DQN):** Environments are cheap simulators providing unambiguous, explicit discrete scalar scores (e.g., $+1$ for winning/scoring). Rewards may be **sparse** (arriving only at episode end, complicating credit assignment), yet failure cost is zero and billions of transitions can be simulated.
- **Robotics:** Physical environments lack built-in scoreboards, and sparse terminal rewards rarely succeed under random exploration. Engineers must manually design **dense, continuous, environment-centric rewards** balancing target progress against energy, instability, and positional penalties—making **reward engineering** the primary bottleneck to avoid unintended loopholes.

| Dimension | Game Playing (Atari, AlphaGo) | Robotics (Physical Control) | Large Language Models (Reasoning & Alignment) |
| :--- | :--- | :--- | :--- |
| **Agent** | Game-playing bot | Robotic arm / physical controller | Large Language Model (LLM) |
| **Environment** | Fully simulated game / emulator | Physical space or physics simulator | Prompt / multi-turn conversation |
| **Reward Signal** | Explicit, discrete scalar score (e.g., $+1$) | Dense, continuous, manually engineered multi-term objective (penalizing energy, instability, positional error) | Verifiable outcome checkers (reasoning) or learned Reward Model from human rankings (RLHF) |
| **Rollout / Failure Cost** | Negligible; billions of cheap simulated steps | High in physical hardware; safety & wear constraints | Expensive inference & costly human annotation (mitigated by learned RMs / automated verifiers) |
| **Primary Engineering Bottleneck** | Exploration and long-horizon credit assignment | Careful reward engineering reflecting physical constraints | Defining alignment/quality rewards & scaling verifiable feedback |

## Post-Training and Reasoning in Large Language Models

Connecting directly to **Week 6 (LLMs)**, RL transforms next-token predictors during **post-training**:
- **Supervised Fine-Tuning (SFT) teaches imitation:** Cross-entropy on curated prompt–response pairs copies reference surface patterns.
- **Reinforcement Learning teaches capability:** Optimizing **verifiable outcomes** (e.g., exact math correctness or unit-test pass rates) lets models explore and discover novel reasoning strategies absent from SFT data.

Frontier reasoning systems such as **DeepSeek-R1** use RL to elicit **chain-of-thought reasoning** prior to final answers.

## Bridging Capability and Alignment: Human Feedback vs. Automated Verifiers

For subjective qualities (helpfulness, safety, tact) lacking closed-form verifiers, **RLHF** proceeds in three steps: (1) human raters rank candidate responses, (2) a **Reward Model** converts rankings into a continuous scalar score, and (3) policy optimization tunes the LLM against that score. To reduce annotation cost, recent reasoning pipelines increasingly adopt **automated verifiers** paired with policy optimization methods such as **GRPO** and **GSPO**.

> [!summary] Key Takeaways from Section 11.4
> - Games, robotics, and LLMs share the same RL loop, distinguished primarily by reward structure and rollout cost.
> - In LLM post-training, SFT teaches imitation whereas RL drives reasoning capability (e.g., DeepSeek-R1), with modern systems complementing RLHF with automated verifiers (GRPO, GSPO).

Section 11.5 details the full three-stage mathematical pipeline of **RLHF**.

---

# 11.5 Reinforcement Learning through Human Feedback (RLHF)

## Why RLHF Is Needed: The Alignment Problem

Pre-trained base LLMs (Week 6) optimize next-token likelihood over web corpora and therefore do not inherently distinguish helpfulness, truthfulness, or safety from toxic or fabricated completions. Qualities such as ethics, humor, and tact cannot be written as closed-form mathematical losses.

> [!note] Guiding Philosophy of RLHF
> **Model human values through comparative interaction** rather than attempting to hard-code subjective qualities into explicit loss equations.

This produces the **three-stage RLHF pipeline**: (1) **Supervised Fine-Tuning (SFT)**, (2) **Reward Modeling (RM)**, and (3) **Policy Optimization (PPO + KL penalty)**.

> [!figure] Figure Placeholder: Figure 11.12 - End-to-end three-stage RLHF alignment pipeline: Stage 1 (Base LLM $\to$ SFT on human demonstrations), Stage 2 (Prompt $\to$ Multiple candidate outputs $\to$ Human rankings $\to$ Bradley–Terry Reward Model), Stage 3 (LLM policy optimized via PPO against Reward Model score with KL-divergence penalty back to SFT baseline).

## Stage 1: Supervised Fine-Tuning (SFT)

Fine-tunes the base LLM via standard cross-entropy on curated instruction–response demonstrations to yield a reference policy $\pi_{\text{SFT}}$. However, **SFT sets a behavioral floor, not a ceiling**: cross-entropy treats every demonstration equally without comparative ranking between merely adequate and optimal completions.

## Stage 2: Reward Modeling and the Bradley–Terry Model

For prompts $x$, $\pi_{\text{SFT}}$ generates candidate responses ranked side by side by human raters. **Pairwise rankings** impose lower cognitive load and yield higher inter-annotator consistency than absolute scalar ratings.

A **Reward Model** $r_\phi(x, y)$ maps prompt–response pairs to scalar scores trained under the **Bradley–Terry preference model** on winning ($y_w$) vs. losing ($y_l$) pairs ($y_w \succ y_l \mid x$):
$$
P(y_w \succ y_l \mid x) = \sigma\!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right), \qquad \sigma(z) = \frac{1}{1 + e^{-z}}
$$
For example, if $r_\phi(x, y_w) = 2.0$ and $r_\phi(x, y_l) = 0.0$, then $\sigma(2.0) \approx 0.88$. Maximizing preference log-likelihood raises $r_\phi(x, y_w)$ above $r_\phi(x, y_l)$, enabling automated scoring across large prompt spaces in Stage 3 without continuous human labeling.

## Stage 3: Policy Optimization with PPO and KL-Divergence Penalty

> [!note] Overloaded Mapping: LLM as RL Agent
> - **Policy ($\pi_\theta$):** The LLM token-generation distribution $\pi_\theta(y \mid x)$, initialized from $\pi_{\text{SFT}}$.
> - **State / Actions:** Prompt $x$ plus generated prefix / sequential token choices forming completion $y$.
> - **Reward:** Scalar score $r_\phi(x, y)$ from the frozen Stage 2 Reward Model.

Optimizing solely against the learned proxy $r_\phi$ causes **catastrophic drift (reward hacking)**, where $\pi_\theta$ exploits quirks in $r_\phi$ by emitting incoherent high-scoring text. Adding a **KL-divergence penalty** (Week 1 / Week 8) anchors $\pi_\theta$ near $\pi_{\text{SFT}}$:
$$
R_{\text{total}}(x, y) = r_\phi(x, y) - \beta \, D_{\text{KL}}\!\left(\pi_\theta(y \mid x) \,\|\, \pi_{\text{SFT}}(y \mid x)\right)
$$
where $\beta > 0$ ($\beta_{\text{KL}}$) controls regularization strength. **PPO** then updates $\pi_\theta$ with clipped policy steps against $R_{\text{total}}(x, y)$.

| Stage 3 Component | Role in RLHF Policy Optimization |
| :--- | :--- |
| **Policy ($\pi_\theta$)** | The LLM acting as the agent, generating token sequences as actions |
| **Reward Model ($r_\phi$)** | Frozen proxy evaluator scoring output quality and safety based on human preferences |
| **KL-Divergence Penalty** | Measures and penalizes drift from the SFT baseline to preserve coherence and prevent reward hacking |
| **PPO Update** | Takes stable, clipped gradient steps maximizing the regularized reward objective |

> [!summary] Key Takeaways from Section 11.5
> - RLHF aligns LLMs in three stages: SFT (behavioral floor $\pi_{\text{SFT}}$), Bradley–Terry Reward Modeling on pairwise human rankings, and PPO policy optimization.
> - Pairing PPO clipping with a KL penalty against $\pi_{\text{SFT}}$ prevents reward hacking while improving alignment.

Section 11.6 implements a complete PyTorch **DQN** agent from scratch on `CartPole-v1`.

---

# 11.6 Experiential Learning: Implementing Deep Q-Networks (DQN) on CartPole-v1

Synthesized from `Module_11_EL_.ipynb`, this implementation applies DQN (Mnih et al., 2015) to Gymnasium's continuous-state `CartPole-v1` benchmark ($+1$ reward per upright step, maximum score $500$).

## Problem Framing and Implementation Objectives

> [!example] Example: CartPole-v1 Deep Q-Network Implementation Task
> Implement and evaluate a complete PyTorch Deep Q-Network agent on Gymnasium's `CartPole-v1` environment satisfying four engineering objectives:
> 1. Construct a `ReplayBuffer` class using a fixed-capacity cyclic queue to store and randomly sample state transitions.
> 2. Build a Multi-Layer Perceptron `QNetwork` mapping continuous 4-dimensional environment states to 2 discrete action Q-values.
> 3. Implement a `DQNAgent` and training loop incorporating $\epsilon$-greedy exploration, periodic Target Network synchronization, and bootstrapped Temporal Difference (TD) target computation with Smooth L1 (Huber) loss.
> 4. Train and evaluate the agent over $250$ episodes on `CartPole-v1`, logging $25$-episode rolling averages and visualizing episode rewards plus a $10$-episode moving average against the maximum benchmark score of $500$.

**Solution:**
The sections below detail the complete PyTorch/Gymnasium implementation—replay buffer, Q-network, DQN agent updates, training loop, hyperparameters, and executed reward diagnostics—establishing stable convergence on `CartPole-v1`. $\blacksquare$

## Environment Setup and Reproducibility

Implemented with `gymnasium` (`1.3.0`), `PyTorch` (`2.8.0`), and `NumPy` (`1.26.4`) on CPU (`PyTorch: 2.8.0 | device: cpu`) with pinned seeds (`42`).

```python
# !pip install gymnasium

import random
from collections import deque
import gymnasium as gym
import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

torch.manual_seed(42)
np.random.seed(42)
random.seed(42)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

## Core Architecture: Replay Buffer and MLP Q-Network

1. **`ReplayBuffer`:** Backed by `collections.deque(maxlen=10000)` ($O(1)$ append, automatic FIFO eviction) storing $(s, a, r, s', d)$. `sample(batch_size)` draws $64$ random tuples, transposes via `zip(*...)`, packs `state` and `next_state` via `np.array(...)` before `torch.tensor(...)`, and assigns `torch.float32` to continuous/arithmetic tensors (`done` included) and `torch.long` to action indices (required by `.gather(...)`).
2. **`QNetwork`:** `CartPole-v1` exposes a $4$-dimensional Markovian state (cart position, cart velocity, pole angle, pole angular velocity), processed by a $3$-layer MLP `Linear(4, 128) -> ReLU -> Linear(128, 128) -> ReLU -> Linear(128, 2)` with **no final activation** so Q-values remain unbounded real-valued return estimates.

```python
# Replay Buffer & Q-Network Architecture

class ReplayBuffer:
    def __init__(self, capacity=10000):
        self.buffer = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, done):
        self.buffer.append((state, action, reward, next_state, done))

    def sample(self, batch_size):
        state, action, reward, next_state, done = zip(*random.sample(self.buffer, batch_size))
        return (
            torch.tensor(np.array(state), dtype=torch.float32, device=device),
            torch.tensor(action, dtype=torch.long, device=device),
            torch.tensor(reward, dtype=torch.float32, device=device),
            torch.tensor(np.array(next_state), dtype=torch.float32, device=device),
            torch.tensor(done, dtype=torch.float32, device=device)
        )

    def __len__(self):
        return len(self.buffer)


class QNetwork(nn.Module):
    def __init__(self, state_dim=4, action_dim=2, hidden_dim=128):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, action_dim)
        )

    def forward(self, state):
        return self.net(state)
```

## DQN Agent: Action Selection, TD Loss, and Target Synchronization

- **Dual Networks (`__init__`):** Instantiates `self.q_net` ($\theta$) and `self.target_net` ($\theta^-$) initialized identically; only `self.q_net.parameters()` are passed to Adam (`lr=1e-3`).
- **`select_action`:** Uniform random action with probability $\epsilon$; otherwise unsqueezes state to `(1, 4)` under `torch.no_grad()` and returns `torch.argmax(q_values, dim=1).item()`.
- **`train_step`:** Skips updates until `len(self.buffer) >= 64`. Computes `q_values = self.q_net(states).gather(1, actions.unsqueeze(1)).squeeze(1)` to extract executed-action Q-values from `(64, 2)` $\to$ `(64,)`. Under `torch.no_grad()`, computes `max_next_q = self.target_net(next_states).max(dim=1)[0]` and the terminal-masked Bellman target:
  $$
  y_i = r_i + (1 - d_i)\,\gamma \max_{a'} Q_{\text{target}}(s'_i, a'; \theta^-)
  $$
  where $(1 - d_i) = 0$ zeroes out future bootstrapping at terminal states ($d_i = 1$). Minimizes `smooth_l1_loss(q_values, target_q)` (quadratic for small errors, linear for large outliers).
- **`update_target_network`:** Hard-copies `self.q_net.state_dict()` into `self.target_net`.

```python
# DQN Agent Implementation

class DQNAgent:
    def __init__(self, state_dim, action_dim, lr=1e-3, gamma=0.99, batch_size=64):
        self.action_dim = action_dim
        self.gamma = gamma
        self.batch_size = batch_size

        # Primary and Target Networks
        self.q_net = QNetwork(state_dim, action_dim).to(device)
        self.target_net = QNetwork(state_dim, action_dim).to(device)
        self.target_net.load_state_dict(self.q_net.state_dict())

        self.optimizer = optim.Adam(self.q_net.parameters(), lr=lr)
        self.buffer = ReplayBuffer(capacity=10000)

    def select_action(self, state, epsilon):
        if random.random() < epsilon:
            return random.randint(0, self.action_dim - 1)

        state_tensor = torch.tensor(state, dtype=torch.float32, device=device).unsqueeze(0)
        with torch.no_grad():
            q_values = self.q_net(state_tensor)
        return torch.argmax(q_values, dim=1).item()

    def train_step(self):
        if len(self.buffer) < self.batch_size:
            return None

        states, actions, rewards, next_states, dones = self.buffer.sample(self.batch_size)

        # Current Q-values for executed actions
        q_values = self.q_net(states).gather(1, actions.unsqueeze(1)).squeeze(1)

        # Target Q-values via frozen Target Network
        with torch.no_grad():
            max_next_q = self.target_net(next_states).max(dim=1)[0]
            target_q = rewards + (1 - dones) * self.gamma * max_next_q

        # Smooth L1 Loss (Huber Loss)
        loss = nn.functional.smooth_l1_loss(q_values, target_q)

        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        return loss.item()

    def update_target_network(self):
        self.target_net.load_state_dict(self.q_net.state_dict())
```

## Training Loop, Hyperparameters, and Observed Results

Gymnasium returns two stopping flags from `env.step(action)`: `terminated` (physical failure) and `truncated` ($500$-step time limit), combined as `done = terminated or truncated`. After each episode, $\epsilon$ decays multiplicatively (`max(0.01, epsilon * 0.985)`) and `target_net` syncs every $10$ episodes.

| Hyperparameter / Configuration | Value |
| :--- | :--- |
| Environment | `CartPole-v1` ($s \in \mathbb{R}^4$, $\lvert A \rvert = 2$, max benchmark $= 500$) |
| Network Architecture | MLP: $4 \to 128 \to 128 \to 2$ (ReLU hidden activations) |
| Optimizer & Learning Rate ($\alpha$) | Adam, $\alpha = 1 \times 10^{-3}$ |
| Discount Factor ($\gamma$) | $0.99$ |
| Replay Buffer Capacity ($N$) | $10{,}000$ transitions |
| Mini-Batch Size | $64$ |
| Training Episodes | $250$ |
| Exploration Schedule ($\epsilon$) | $\epsilon_0 = 1.0$, decay $= 0.985$/episode, $\epsilon_{\min} = 0.01$ |
| Target Network Sync Interval | Every $10$ episodes |
| Loss Function | Smooth L1 (Huber) Loss |

```python
# Training Loop on CartPole-v1

env = gym.make("CartPole-v1")
state_dim = env.observation_space.shape[0]
action_dim = env.action_space.n

agent = DQNAgent(state_dim=state_dim, action_dim=action_dim, lr=1e-3, gamma=0.99, batch_size=64)

# Hyperparameters
num_episodes = 250
epsilon = 1.0
epsilon_decay = 0.985
epsilon_min = 0.01
target_update_freq = 10

episode_rewards = []

print("\nExecuting DQN Training Loop on CartPole-v1:")

for episode in range(num_episodes):
    state, _ = env.reset()
    total_reward = 0
    done = False

    while not done:
        action = agent.select_action(state, epsilon)
        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

        agent.buffer.push(state, action, reward, next_state, done)
        agent.train_step()

        state = next_state
        total_reward += reward

    episode_rewards.append(total_reward)
    epsilon = max(epsilon_min, epsilon * epsilon_decay)

    # Synchronize target network periodically
    if episode % target_update_freq == 0:
        agent.update_target_network()

    if (episode + 1) % 25 == 0:
        avg_reward = np.mean(episode_rewards[-25:])
        print(f"Episode [{episode+1}/{num_episodes}] | Epsilon: {epsilon:.3f} | 25-Ep Avg Reward: {avg_reward:.1f}")

env.close()
```

### Executed Training Progression and Reward Visualization

| Episode | Exploration Rate ($\epsilon$) | 25-Episode Average Reward |
| :---: | :---: | :---: |
| 25 / 250 | $0.685$ | $30.5$ |
| 50 / 250 | $0.470$ | $34.9$ |
| 75 / 250 | $0.322$ | $81.0$ |
| 100 / 250 | $0.221$ | $100.1$ |
| 125 / 250 | $0.151$ | $123.4$ |
| 150 / 250 | $0.104$ | $100.7$ |
| 175 / 250 | $0.071$ | $91.1$ |
| 200 / 250 | $0.049$ | $93.2$ |
| 225 / 250 | $0.033$ | $102.8$ |
| 250 / 250 | $0.023$ | $141.6$ |

Initial exploration ($\epsilon \ge 0.470$) keeps rewards near $30\text{--}35$ while filling the buffer, climbs to $123.4$ by Episode 125, undergoes a transient non-stationary dip ($100.7 \to 91.1 \to 93.2$) as policy updates shift the buffer's state distribution, and recovers to $141.6$ by Episode 250.

Raw returns are smoothed with a $10$-episode moving average (`np.convolve(rewards, np.ones(10) / 10, mode="valid")`, plotted from index `9`) against the $500$-step benchmark:

```python
# Rewards Visualization

def plot_training_rewards(rewards):
    plt.figure(figsize=(10, 4))
    plt.plot(rewards, label="Episode Reward", alpha=0.4, color="blue")

    # Calculate 10-episode moving average
    moving_avg = np.convolve(rewards, np.ones(10) / 10, mode="valid")
    plt.plot(range(9, len(rewards)), moving_avg, label="10-Episode Moving Avg", color="red")

    plt.title("DQN Learning Curve on CartPole-v1")
    plt.xlabel("Episode")
    plt.ylabel("Total Reward")
    plt.axhline(y=500, color="green", linestyle="--", label="Max Benchmark (500)")
    plt.legend()
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()
    plt.show()

plot_training_rewards(episode_rewards)
```

> [!figure] Figure Placeholder: Figure 11.13 - Executed Matplotlib learning curve (`1000x400`) titled "DQN Learning Curve on CartPole-v1" showing raw episode rewards (semi-transparent blue), the 10-episode moving average (red), and the horizontal dashed Max Benchmark line at $500$ (green) across $250$ training episodes.

## Key Engineering Takeaways and Observations

- **Target Sync Interval:** Periodic copying (every $10$ episodes) stabilizes Bellman targets without stalling updates.
- **Vectorized Buffer Sampling:** `collections.deque(maxlen=capacity)` plus contiguous `np.array` conversion prevents sampling bottlenecks.
- **Smooth L1 Loss:** Clips quadratic sensitivity to large initial TD errors.
- **Annealed $\epsilon$-Greedy:** Decaying $\epsilon$ from $1.0 \to 0.01$ ensures early state coverage before exploitation.

While three-stage RLHF aligns frontier foundation models using large compute clusters and human preference datasets, practical deployments require lightweight adaptation, external factual grounding, and tool orchestration—motivating **Week 12 (LoRA/QLoRA, RAG, and AI Agents)**.

---

# Skeleton Index

## 11.1 Introduction to Reinforcement Learning and Markov Decision Processes

### Introduction to Reinforcement Learning

**The Agent–Environment Interaction Loop**
- Contrast the objective of RL with supervised and generative modeling, define exploration vs. exploitation and an episode, diagram the interaction loop, and state the rule for drawing the agent–environment boundary.

**State vs. Observation**
- Contrast RL state with RNN hidden state, distinguish fully observable states $s$ from partial observations $o$ (POMDPs) with examples, and explain why partial observability increases learning difficulty.

**Action Spaces and Policies**
- Compare discrete and continuous action spaces with algorithmic implications, and define stochastic vs. deterministic policies $\pi$.

**Reward vs. Return**
- Distinguish immediate reward $r_t$ from cumulative return $G_t$, define the credit assignment problem, and state which quantity the agent optimizes.
- **Example: Immediate Reward vs. Long-Run Return in Chess** — Suppose a chess-playing agent faces a tactical position where sacrificing a valuable piece immediately incurs a negative step reward $r_t < 0$, yet forces a checkmate sequence several moves later that yields a large positive terminal reward. Compare how an agent optimizing immediate reward $r_t$ behaves versus an agent optimizing cumulative return $G_t$.

### Markov Decision Processes (MDPs)

**Formal MDP Formulation**
- State the MDP tuple $(S, A, T, R)$ (with $\gamma$) and define each component.

**The Markov Property**
- State the Markov property formally, relate an MDP to a Markov chain, list three consequences, and explain what happens when dynamical variables are omitted from $s_t$.

**Stochastic Transitions**
- Define $T(s, a, s')$, state its normalization constraint, and explain why stochasticity necessitates reactive closed-loop policies.

**Discounted Return and the Discount Factor ($\gamma$)**
- Contrast episodic and continuing tasks, write the discounted return $G_t$, explain the convergence role of $\gamma < 1$, and analyze how varying $\gamma$ changes planning horizon and optimal behavior.

**Policies, Optimal Policies, and Planning vs. Reflex Agents**
- Contrast deterministic, stochastic, and optimal policies $\pi^*$, and compare reflex agents with offline MDP planning agents.

## 11.2 Value-Based Reinforcement Learning Methods

### Value Functions and the Bellman Equation

**State-Value and Action-Value Functions**
- Contrast RL *value* with its overloaded uses in attention and GANs, order reward/return/value, define $V^\pi(s)$ and $Q^\pi(s, a)$, and explain why $Q^\pi$ enables model-free control.

**The Bellman Equation and Backup Diagrams**
- Derive $V(s) = \mathbb{E}[R + \gamma V(s')]$ recursively from $G_t$ and interpret both top-down and bottom-up readings of a Bellman backup diagram.

**Optimal Policies and Optimal Value Functions**
- Define $V^*(s)$ and $Q^*(s, a)$, state the Bellman optimality principle, and explain why acting is trivial once $Q^*$ is known.

**Dynamic Programming: Value Iteration and Policy Iteration**
- Compare Value Iteration and Policy Iteration (Policy Evaluation + Policy Improvement) and state the model-based bottleneck of DP.

### Q-Learning and Deep Q-Networks (DQN)

**Tabular Q-Learning**
- Describe the Q-table, $\epsilon$-greedy exploration, and the tabular TD update rule (identifying TD target, TD error, $\alpha$, and $\gamma$).
- Distinguish RL bootstrapping from statistical bootstrapping, explain off-policy learning (behavior vs. target policy), and explain why tabular Q-learning fails in continuous/high-dimensional spaces.

**Deep Q-Networks (DQN) Architecture**
- Describe the input, hidden, and single-pass multi-action output structure of DQN and relate its training to supervised regression.

**Stabilizing DQN Training: Experience Replay and Target Networks**
- Diagnose the two instabilities of naive neural Q-learning and define the **experience replay buffer** (including why off-policy learning makes it valid) and **target network** $Q(s, a; \theta^-)$ (with target formula and sync interval $C$).

## 11.3 Policy-Based and Actor-Critic Methods

### Policy Gradient Methods

**Direct Policy Optimization**
- State two limitations of value-only methods, explain direct parameterization $\pi_\theta(a \mid s)$, and describe gradient ascent on $J(\theta)$.

**The REINFORCE Algorithm (Monte Carlo Policy Gradient)**
- List three Monte Carlo properties of REINFORCE, derive how the log-derivative trick bypasses unknown $T(s, a, s')$, state the REINFORCE update rule, outline its four-step loop, and note local vs. global optimality.

**Variance Reduction: Causality Constraints, Baselines, and the Advantage Function**
- Explain the causality violation in full-episode returns and write reward-to-go $G_t$.
- Define the advantage function $A(s, a) = Q(s, a) - V(s)$ and prove why subtracting a state-dependent baseline $b(s)$ reduces variance with zero bias.

### Actor-Critic Methods, A2C, and PPO

**Limitations of Vanilla Policy Gradients**
- State the variance and on-policy data-efficiency weaknesses of REINFORCE.

**The Actor–Critic Architecture**
- Define the roles of the Actor $\pi_\theta$ and Critic $V_w$ and trace their coupled feedback loop.

**Advantage Actor-Critic (A2C)**
- Explain A2C's TD-bootstrapped advantage estimate $A_t \approx r_t + \gamma V_w(s_{t+1}) - V_w(s_t)$ and its synchronous parallel worker architecture.

**Proximal Policy Optimization (PPO)**
- Explain policy collapse, define the probability ratio $r_t(\theta)$ (distinguishing it from scalar reward $r_t$), write the PPO clipped surrogate objective $L^{\text{CLIP}}(\theta)$, analyze its behavior for $\hat{A}_t > 0$ and $\hat{A}_t < 0$, and compare REINFORCE, A2C, and PPO.

## 11.4 Applications of Reinforcement Learning

**The Universal RL Cycle Across Domains**
- Map Agent, Environment, Reward, and Policy across games, robotics, and LLMs.

**Gaming vs. Robotics: Contrasting Reward Structures**
- Contrast game playing and robotics across sparse vs. dense rewards, rollout/failure cost, and reward engineering bottlenecks.

**Post-Training and Reasoning in Large Language Models**
- Contrast SFT imitation vs. verifiable-outcome RL capability, citing DeepSeek-R1 chain-of-thought reasoning.

**Bridging Capability and Alignment: Human Feedback vs. Automated Verifiers**
- Trace the three conceptual steps of RLHF for subjective qualities and explain the shift toward automated verifiers (GRPO, GSPO).

## 11.5 Reinforcement Learning through Human Feedback (RLHF)

**Why RLHF Is Needed: The Alignment Problem**
- Explain why base LLMs require alignment, why subjective human values resist closed-form losses, and list the three RLHF stages.

**Stage 1: Supervised Fine-Tuning (SFT)**
- State the objective of Stage 1 SFT and explain why SFT sets a behavioral floor rather than a ceiling.

**Stage 2: Reward Modeling and the Bradley–Terry Model**
- Justify pairwise rankings over absolute scores, write the Bradley–Terry preference model, and explain how $r_\phi(x, y)$ scales evaluation.

**Stage 3: Policy Optimization with PPO and KL-Divergence Penalty**
- Map an LLM into RL (policy, state, actions, reward), define reward hacking (catastrophic drift), write $R_{\text{total}}(x, y)$ with the KL penalty against $\pi_{\text{SFT}}$, and summarize Stage 3's four components.

## 11.6 Experiential Learning: Implementing Deep Q-Networks (DQN) on CartPole-v1

**Problem Framing and Implementation Objectives**
- **Example: CartPole-v1 Deep Q-Network Implementation Task** — Implement and evaluate a complete PyTorch Deep Q-Network agent on Gymnasium's `CartPole-v1` environment satisfying four engineering objectives: (1) Construct a `ReplayBuffer` class using a fixed-capacity cyclic queue to store and randomly sample state transitions; (2) Build a Multi-Layer Perceptron `QNetwork` mapping continuous 4-dimensional environment states to 2 discrete action Q-values; (3) Implement a `DQNAgent` and training loop incorporating $\epsilon$-greedy exploration, periodic Target Network synchronization, and bootstrapped Temporal Difference (TD) target computation with Smooth L1 (Huber) loss; (4) Train and evaluate the agent over $250$ episodes on `CartPole-v1`, logging $25$-episode rolling averages and visualizing episode rewards plus a $10$-episode moving average against the maximum benchmark score of $500$.

**Core Architecture, Updates, and Observed Results**
- Explain `ReplayBuffer` (`deque`, `zip(*...)`, `float32` vs. `long`), `QNetwork` ($4 \to 128 \to 128 \to 2$, Markovian state, unbounded output), and `DQNAgent.train_step` (`.gather(...)`, `.max(dim=1)[0]`, `torch.no_grad()`, terminal masking $(1 - d_i)$, Smooth L1 loss).
- Distinguish Gymnasium's `terminated` vs. `truncated` flags, explain the stability effects of target sync interval, Huber loss, and annealed $\epsilon$-greedy decay, interpret the executed `CartPole-v1` reward progression across 250 episodes, and motivate Week 12 (LoRA/QLoRA, RAG, AI Agents).
