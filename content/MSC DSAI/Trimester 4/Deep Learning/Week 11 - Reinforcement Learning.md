# 11.1 Introduction to Reinforcement Learning and Markov Decision Processes

## Introduction to Reinforcement Learning

Up until now in Deep Learning, models have primarily focused on **prediction**—given a curated dataset, a model learns to describe it, generate samples from it, or assign labels to it. **Reinforcement Learning (RL)** shifts the paradigm entirely from prediction to **sequential decision making**. Instead of learning from a static dataset of input–output pairs, RL asks a fundamentally different question: *how does an agent learn to act well in a world that answers back?*

At its heart, reinforcement learning is learning by **trial and error**. Behavior that leads to positive outcomes (reward) becomes more likely, while behavior that leads to negative outcomes (punishment) becomes less likely. Remarkably, this single feedback principle is sufficient to produce highly sophisticated intelligent behavior. Everything that follows across this module—Markov Decision Processes, value functions, Bellman equations, Q-learning, Deep Q-Networks, policy gradients, actor-critic algorithms, and RLHF—rests on five foundational concepts: **agent**, **environment**, **state**, **action**, and **reward**.

### The Agent–Environment Interaction Loop

Imagine placing a learner inside an interactive world with no teacher standing over its shoulder. Unlike supervised learning, no supervisor ever tells the agent what the "correct" action was; the only teaching signal is the **consequence** of what the agent chose to do.

> [!abstract] Definition: Agent–Environment Interaction Loop
> At each discrete time step $t$:
> 1. The **agent** (the learner and decision maker) perceives the current state $s_t$ (or observation $o_t$) and selects an **action** $a_t$.
> 2. The **environment** (everything external to the agent's direct control) receives $a_t$ and transitions in response, returning two signals: a scalar **reward** $r_t$ evaluating how good that step was, and the **next state** $s_{t+1}$ describing the new situation.
> 3. The agent uses this feedback to update its decision-making behavior, and the cycle repeats continuously.

> [!figure] Figure Placeholder: Figure 11.1 - Clockwise agent–environment interaction loop showing action $a_t$ leaving the agent into the environment and reward $r_t$ together with next state $s_{t+1}$ returning across the agent–environment boundary.

Every turn of this clockwise loop gives the agent slightly more information about what works and what fails in its world.

A subtle but crucial design step is drawing the **agent–environment boundary**. Notice that this boundary is a *modeling decision*, not necessarily a physical boundary. The rule for drawing it is crisp and universal: **everything outside the agent's direct control belongs to the environment**. That encompasses not only the physics of the world and the rules of the task, but also any other actors sharing the world—such as an opponent in a board game or other vehicles on a highway. Furthermore, the environment does not merely react to the agent; it can evolve on its own even when the agent does nothing.

Exactly two communication channels cross this boundary: **actions** flowing out from the agent, and **state (or observation) plus reward** flowing back from the environment. Whenever you design an RL system, specifying this boundary is the very first step because it fixes what the agent is allowed to decide versus what it must simply cope with.

### State vs. Observation

Does an agent always see the entire truth about the world? Usually not, and confusing what *is* true with what the agent *perceives* causes serious confusion both in designing systems and in reading RL literature.

> [!abstract] Definition: State ($s$) vs. Observation ($o$)
> - A **state** $s$ is the complete, true description of the world at a given moment, with nothing hidden (**fully observable**).
> - An **observation** $o$ is a partial, filtered view of that underlying state (**partially observable**).

Think of the contrast between a chess player and a camera-equipped robot. On a **chess board**, the exact position of every single piece is visible to both players—the state $s$ is fully observable. By contrast, a **robot navigating through a camera feed** receives only an observation $o$: objects may fall outside the frame, lighting may obscure fine details, and anything behind the lens is invisible even though it still exists in the physical world. On a partially observable board, only the squares inside the agent's field of view (its camera cone) reach the agent, while the rest of the board remains hidden.

> [!figure] Figure Placeholder: Figure 11.2 - Comparison of a fully observable board (complete state $s$ visible) versus a partially observable board (only squares within a camera cone reach the agent as observation $o$, with remaining squares hidden).

When an agent receives observations $o$ rather than full states $s$, it must infer the missing context—often by remembering what it saw at earlier time steps. That memory and inference requirement makes partially observable learning problems considerably harder than fully observable ones.

### Action Spaces and Policies

Whatever the agent is capable of doing constitutes an **action** $a$, and the set of all possible actions defines its **action space** (its degrees of freedom). Action spaces fall into two broad categories:

| Action Space Type | Mathematical Form | Concrete Examples | Algorithmic Implication |
| :--- | :--- | :--- | :--- |
| **Discrete** | Finite set of named choices | *Left, right, jump, fire* in video games or grid navigation | Agent selects one option from a finite menu |
| **Continuous** | Real-valued vectors within bounded ranges | Joint torques sent to a robotic arm | Infinite possibilities; agent outputs continuous quantities rather than menu choices |

Why does this distinction matter so deeply? Because the algorithms that excel at choosing among four discrete buttons (such as tabular Q-learning or standard DQN) do not translate directly to outputting high-dimensional continuous torque vectors.

Despite this difference in action representation, both discrete and continuous settings rely on the exact same central decision maker: the **policy**.

> [!abstract] Definition: Policy ($\pi$)
> A **policy** $\pi$ is the agent's decision rule. It maps the agent's current observation (or state) to a probability distribution over available actions (or directly to a specific action in the deterministic case).

For instance, in a four-action game (*left, right, jump, fire*), a policy might currently assign the highest probability to *right* and the lowest probability to *fire* given what is on screen. Hold onto this core principle: **the policy is the object the agent is actually learning**—every other tool in reinforcement learning (value functions, Bellman backups, replay buffers, critics) exists solely to improve the policy.

### Reward vs. Return

One of the most frequent pitfalls in RL is treating *reward* and *return* as synonyms. They play distinct roles, and the gap between them is the exact reason RL requires long-horizon planning.

> [!abstract] Definition: Reward ($r_t$) vs. Return ($G_t$)
> - The **reward** $r_t$ is a single scalar feedback signal returned by the environment at time step $t$, measuring how good or bad that *immediate* transition was.
> - The **return** $G_t$ is the cumulative, discounted sum of all future rewards from time step $t$ onward. **Return—not immediate reward—is what the agent truly optimizes.**

Why can an agent not simply maximize immediate reward at every step? Consider a classic strategic trade-off.

> [!example] Example: Immediate Reward vs. Long-Run Return in Chess
> Suppose a chess-playing agent faces a tactical position where sacrificing a valuable piece immediately incurs a negative step reward $r_t < 0$, yet forces a checkmate sequence several moves later that yields a large positive terminal reward. Compare how an agent optimizing immediate reward $r_t$ behaves versus an agent optimizing cumulative return $G_t$.

**Solution:**
An agent that maximizes only the immediate reward $r_t$ refuses to make any move with a negative short-term reward; it protects its piece now, misses the winning combination, and ultimately loses the game. Conversely, an RL agent optimizing the cumulative return $G_t$ looks ahead across the entire stream of future rewards: it willingly absorbs the negative immediate reward of sacrificing the piece because the weighted sum of subsequent rewards—culminating in winning the game—yields a substantially higher total return $G_t$. This exact need to look beyond immediate gratification is why reinforcement learning requires value functions. $\blacksquare$

---

## Markov Decision Processes (MDPs)

Having established the intuitive vocabulary of RL, we now give it a rigorous mathematical home: the **Markov Decision Process (MDP)**. Almost every algorithm in reinforcement learning assumes that the sequential decision problem—whether it is a robot crossing a room, an automated trading system, or a game of chess—has been formulated as an MDP.

### Formal MDP Formulation

> [!abstract] Definition: Markov Decision Process (MDP)
> A **Markov Decision Process** is formally specified by the tuple $(S, A, T, R)$ (paired with a discount factor $\gamma \in [0, 1]$):
> - $S$: The set of **states** describing all situations the agent can occupy.
> - $A$: The set of **actions** available to the agent.
> - $T$: The **transition function** $T(s, a, s')$, giving the probability of reaching successor state $s'$ after taking action $a$ in state $s$. It encapsulates the stochasticity of the world.
> - $R$: The **reward function**, providing the scalar feedback signal for transitions.

Together, these four components formalize the complete agent–environment interaction loop introduced above. Writing a real-world task in this form is the entry ticket for every planning and learning algorithm that follows.

### The Markov Property

What makes reasoning about long sequences of states mathematically and computationally tractable? The answer is a powerful memorylessness assumption known as the **Markov property**.

> [!abstract] Definition: The Markov Property
> A system satisfies the **Markov property** if the probability distribution over the next state depends *only* on the current state and action, and is conditionally independent of the entire history of earlier states and actions:
> $$
> P(S_{t+1} = s' \mid S_t = s, A_t = a) = P(S_{t+1} = s' \mid S_0, A_0, \dots, S_t = s, A_t = a)
> $$

In plain English, *"the future depends only on the present, not on how you got here."* Because the present state $s_t$ already summarizes every relevant piece of historical context, the agent never needs to retain its past trajectory. Three major consequences follow from this assumption:

1. **Computational Simplicity:** No trajectory history needs to be stored or processed at decision time.
2. **Tractable Planning:** Even in large, complex environments, each state can be reasoned about locally on its own.
3. **State Design Responsibility:** The Markov property places an explicit burden on the system designer—the state representation must be rich enough to hold all decision-relevant context.

> [!warning] Practical Pitfall: Violating the Markov Property
> If an important variable (such as a robot's velocity or an opponent's recent move) is omitted from the state definition, the Markov property breaks down in practice. When that happens, it is usually a bug in **state design** rather than a flaw in the RL algorithm itself.

### Stochastic Transitions

In classical deterministic planning, an action has a single predictable effect: push the door, and the door opens. Markov Decision Processes drop that brittle assumption and embrace **stochastic transitions**. Taking the exact same action $a$ from the exact same state $s$ can land the agent in different successor states $s'$ on different occasions, governed by the transition probabilities $T(s, a, s')$.

> [!figure] Figure Placeholder: Figure 11.3 - Stochastic transition fan showing a single state–action pair $(s, a)$ branching into multiple possible successor states $s'$, each weighted by its transition probability $T(s, a, s')$.

This nondeterminism is not mere mathematical ornament; it captures genuine real-world uncertainty. A robot's wheels might slip on a smooth floor, a stock order might only partially fill, and a game opponent might act unpredictably. Because outcomes are probabilistic, an agent cannot simply memorize a fixed sequence of moves and hope everything goes according to script. Instead, it must learn a **policy** that reacts appropriately to whichever state actually occurs.

### Discounted Return and the Discount Factor ($\gamma$)

To evaluate long-term performance formally, we weight future rewards using a **discount factor** $\gamma \in [0, 1]$.

> [!abstract] Definition: Discounted Return ($G_t$)
> Starting from time step $t$, the **discounted return** $G_t$ is the weighted sum of all future rewards:
> $$
> G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}
> $$
> where $\gamma \in [0, 1]$ is the **discount factor** governing how strongly the agent values future rewards relative to immediate ones.

Every step further into the future multiplies that step's reward by another factor of $\gamma$. Changing this single scalar knob dramatically alters the agent's personality:

- **Myopic behavior ($\gamma \to 0$, e.g., $\gamma = 0.25$):** Future weights $\gamma^k$ decay almost immediately to zero. The agent prioritizes immediate rewards and acts greedily and short-sightedly.
- **Far-sighted behavior ($\gamma \to 1$, e.g., $\gamma = 0.95$):** Future weights stay nearly flat across many steps. Distant rewards count almost as heavily as immediate ones, encouraging the agent to plan deeply into the future.

> [!figure] Figure Placeholder: Figure 11.4 - Illustrative comparison of exponential discount weights $\gamma^k$ over future steps for a myopic agent ($\gamma = 0.25$, rapid collapse) versus a far-sighted agent ($\gamma = 0.95$, slow decay).

In practice, $\gamma$ is one of the most consequential modeling choices in any RL system: adjusting $\gamma$ does not merely rescale numbers—it fundamentally changes what behavior counts as optimal.

### Policies, Optimal Policies, and Planning vs. Reflex Agents

Because an MDP maps *every* possible state to an action choice, a policy $\pi$ is a far stronger object than a linear plan—it has a contingency ready for every situation the world might throw at the agent. Policies come in three key varieties:

1. **Deterministic Policy ($a = \pi(s)$):** Specifies one fixed action for every state $s \in S$.
2. **Stochastic Policy ($\pi(a \mid s)$):** Specifies a probability distribution over actions in state $s$. Stochasticity is vital both for **exploration** during learning and for competitive games where being predictable is an exploitable weakness.
3. **Optimal Policy ($\pi^*$):** A policy that maximizes the total expected discounted return across **all states simultaneously**.

> [!note] Reflex Agents vs. Planning Agents
> A pure **reflex agent** reacts instantaneously based on the current state with zero lookahead. A **planning agent** solves the MDP offline to compute $\pi^*$, and at runtime simply executes that policy. This delivers the ultimate practical prize of solving an MDP: all the heavy deliberation happens once during planning/learning, while runtime execution runs at the speed of a direct lookup table—combining reflex speed with deliberate long-term intelligence.

> [!summary] Key Takeaways from Section 11.1
> - RL operates in a closed trial-and-error loop: the agent observes, acts, receives reward and next state, updates its policy, and repeats.
> - The agent–environment boundary separates what the agent controls directly from everything else in the world.
> - State $s$ is the complete truth about the world, whereas observation $o$ is the agent's partial view; action spaces are either discrete (finite menus) or continuous (bounded real vectors).
> - MDPs formalize sequential decision making as $(S, A, T, R)$ under the Markov property, with stochastic transitions $T(s, a, s')$ and discount factor $\gamma$ balancing short-term vs. long-term return $G_t$ in pursuit of an optimal policy $\pi^*$.

---

# 11.2 Value-Based Reinforcement Learning Methods

## Value Functions and the Bellman Equation

Once a sequential decision problem is cast as an MDP, the immediate question is: *how do we put a number on how good a situation—or a choice within that situation—actually is before the game ends?* Value functions answer exactly that question, turning strategic foresight into concrete numbers.

### State-Value and Action-Value Functions

Rather than judging actions by immediate reward alone, value-based RL quantifies the long-term expected return achievable from any state or state–action pair under a policy $\pi$.

> [!abstract] Definition: State-Value Function $V^\pi(s)$ and Action-Value Function $Q^\pi(s, a)$
> - The **state-value function** $V^\pi(s)$ (often written $V(s)$ when $\pi$ is clear from context) is the expected cumulative discounted return starting from state $s$ and following policy $\pi$ thereafter:
>   $$
>   V^\pi(s) = \mathbb{E}_\pi \left[ G_t \mid S_t = s \right]
>   $$
>   It answers: *"How good is it to be here?"*
> - The **action-value function** $Q^\pi(s, a)$ (often written $Q(s, a)$) is the expected cumulative discounted return achieved by taking action $a$ in state $s$ and following policy $\pi$ thereafter:
>   $$
>   Q^\pi(s, a) = \mathbb{E}_\pi \left[ G_t \mid S_t = s, A_t = a \right]
>   $$
>   It answers: *"How good is it to do this here?"*

Look closely at the practical difference between the two functions: $V^\pi(s)$ attaches a single scalar score to each state, whereas $Q^\pi(s, a)$ assigns an individual quality score to *every* action available in that state. That per-action breakdown makes $Q(s, a)$ directly usable for control—an agent can simply compare the Q-values of available actions and pick the best one without needing the transition model to see where each action leads. Shifting from short-term greed to long-term value evaluation in this manner is the core insight of value-based reinforcement learning.

### The Bellman Equation and Backup Diagrams

How can we actually compute $V(s)$ without simulating infinitely many future trajectories? The **Bellman equation** is the center of gravity of reinforcement learning, and its entire recursive insight fits into one sentence: *the value of a state today equals the immediate reward plus the discounted value of the next state.*

> [!theorem] Bellman Expectation Equation
> For a given policy $\pi$, the value of state $s$ decomposes recursively into the expected immediate reward plus the discounted value of the successor state $s'$:
> $$
> V(s) = \mathbb{E}\left[ R + \gamma V(s') \right]
> $$
> where $\gamma \in [0, 1]$ is the discount factor balancing immediate reward against future value.

What makes this equation so powerful is self-consistency. The exact same local relationship holds again at $s'$, and at the state after $s'$, linking values across the entire state space into a coupled system of equations. Instead of simulating entire futures from scratch, an algorithm can iteratively sweep over states and refine estimates using local neighbors—which is precisely what unlocks **dynamic programming**.

To visualize this recursive sweep, RL relies on a canonical sketch called the **Bellman backup diagram**.

> [!figure] Figure Placeholder: Figure 11.5 - Bellman backup diagram: read top-down from current state $s$ through available actions $a$ to stochastic successor states $s'$; read bottom-up along the backup arrow as value estimates from $s'$ propagate backward to update $V(s)$.

Read the backup diagram in two directions:
1. **Top-down (structure):** At the top sits the current state $s$; branching downward from $s$ are the available actions $a$; branching downward from each action are the stochastic successor states $s'$ the environment might produce.
2. **Bottom-up (backup):** A single **Bellman backup** propagates value estimates *backward* from the future successor states $s'$ to improve the value estimate at $s$.

Nothing is simulated forward in time; value flows backward through the MDP graph. Repeating these sweeps across the entire state space steadily builds an accurate map of every state's true long-term worth.

### Optimal Policies and Optimal Value Functions

Among all possible policies, we seek an **optimal policy** $\pi^*$ that maximizes expected cumulative return from *every* state simultaneously—not merely on average over some starting distribution, meaning it cannot be improved upon anywhere in the state space. Paired with $\pi^*$ is the **optimal value function** $V^*(s)$, representing the maximum achievable expected return starting from state $s$ across all possible choices.

Here is the key payoff: once $V^*(s)$ is known, acting optimally becomes effortless. At every step, the agent performs a simple **one-step greedy lookahead**—checking which action leads to the highest immediate reward plus discounted optimal successor value, and taking it. No deep tree search and no rollout simulation are needed at execution time. Therefore, the real computational challenge is not *acting* once values are known, but *computing* $V^*(s)$ (or $Q^*(s, a)$) in the first place—resolving the fundamental tension between immediate reward and long-term potential.

### Dynamic Programming: Value Iteration and Policy Iteration

When a complete model of the environment (both $T$ and $R$) is known, **Dynamic Programming (DP)** turns the Bellman recursion into executable algorithms that sweep over all states until convergence. Two classical methods dominate this family:

1. **Value Iteration:** Repeatedly applies the **Bellman optimality update** directly to every state across the state space—updating each state's value to the maximum over actions of immediate reward plus discounted successor value—until $V(s)$ stabilizes and converges to $V^*(s)$.
2. **Policy Iteration:** Alternates systematically between two distinct phases until the policy stops changing:
   - **Policy Evaluation:** Compute the state-value function $V^\pi(s)$ for the current policy $\pi$.
   - **Policy Improvement:** Construct a strictly better (or equally optimal) policy by acting greedily with respect to the updated value estimates.

Both algorithms exhibit the same characteristic convergence curve: early sweeps produce large leaps toward the optimal value function, followed by progressively smaller refinements until values stabilize below a stopping threshold.

> [!warning] The Model-Based Bottleneck
> Dynamic programming (both value iteration and policy iteration) requires a **complete, exact model** of the environment—knowing $T(s, a, s')$ and $R$ for every state and action—as well as sweeping over the entire state space. In realistic domains where environment dynamics are unknown or states are too numerous to enumerate, we must lift both requirements and learn directly from experience.

---

## Q-Learning and Deep Q-Networks (DQN)

### Tabular Q-Learning

**Q-learning** removes the model requirement completely. Instead of sweeping over known transition probabilities, a Q-learning agent interacts with the environment directly and learns the optimal action-value function $Q^*(s, a)$ purely from sampled experience.

In its classical **tabular** form, the agent maintains a **Q-table**: a two-dimensional lookup grid with one row per state $s$ and one column per action $a$, where each cell holds the current estimate of the expected discounted future return $Q(s, a)$.

Learning proceeds continuously inside the interaction loop through two coupled mechanisms:

1. **$\epsilon$-Greedy Action Selection (Exploration vs. Exploitation):** If the agent always picked the action with the highest current Q-value, it might get trapped in a suboptimal habit and never discover better alternatives. Conversely, acting purely randomly wastes everything it has learned. An **$\epsilon$-greedy policy** balances both:
   - With probability $1 - \epsilon$, **exploit** by choosing the best-known greedy action $\arg\max_a Q(s, a)$.
   - With probability $\epsilon$, **explore** by choosing a random action uniformly from the action space.
2. **Temporal-Difference (TD) Update Rule:** After taking action $a$, observing reward $r$, and landing in next state $s'$, the agent forms a bootstrapped target from the Bellman optimality equation—$r + \gamma \max_{a'} Q(s', a')$—and nudges the current entry $Q(s, a)$ toward it using the **TD error**:

> [!theorem] Tabular Q-Learning Update Rule
> $$
> Q(s, a) \leftarrow Q(s, a) + \alpha \underbrace{\left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]}_{\text{Temporal-Difference (TD) Error}}
> $$
> where $\alpha$ is the learning rate and $\gamma$ is the discount factor.

Look at the beauty of this rule: no transition probabilities $T(s, a, s')$ appear anywhere! The agent updates its table directly from individual experienced transitions $(s, a, r, s')$.

Yet tabular Q-learning suffers from a fatal **structural limitation**: it scales only to small, discrete state and action spaces. Even a modest world with thousands of states demands a bulky table, and once states become continuous or high-dimensional—such as raw pixel frames from an Atari game—the number of distinct screens is astronomically large. Not only is storing a table impossible, but almost every screen would be visited at most once, leaving a lookup table with zero ability to generalize across visually similar situations.

### Deep Q-Networks (DQN) Architecture

To break the tabular barrier, **Deep Q-Networks (DQN)** replace the lookup table with a deep neural network $Q(s, a; \theta)$ parameterized by weights $\theta$. Rather than mapping a $(s, a)$ pair one at a time, the network takes a state $s$ as input and outputs estimated Q-values for **all discrete actions simultaneously** in a single forward pass.

| DQN Layer Stage | Role in Architecture | Functional Benefit |
| :--- | :--- | :--- |
| **Input Layer** | Receives raw pixel frames or a continuous state vector $s$ | Handles high-dimensional or continuous sensory inputs directly |
| **Hidden Layers** | Convolutional layers (for visual inputs) followed by fully connected layers | Extracts hierarchical features so similar states share representations and **generalize** |
| **Output Layer** | Outputs one scalar Q-value estimate per discrete action | Scores every action in a single forward pass for fast $\arg\max$ selection |

> [!figure] Figure Placeholder: Figure 11.6 - Deep Q-Network architecture showing a state input (raw pixels or state vector) passing through convolutional and fully connected hidden layers to emit one Q-value per discrete action simultaneously.

Structurally, training this network looks just like supervised regression: gradient descent updates the weights $\theta$ to minimize the **Mean Squared Error (MSE)** (or Smooth L1 / Huber loss in practice) between the network's predicted Q-values $Q(s, a; \theta)$ and the Bellman target Q-values.

### Stabilizing DQN Training: Experience Replay and Target Networks

In theory, plugging a neural network into Q-learning sounds effortless. In practice, naive neural Q-learning is notoriously unstable—often oscillating wildly or diverging completely. DQN (which first achieved human-level performance on Atari games) tames this instability by diagnosing and fixing two distinct root causes: **correlated sequential data** and **moving regression targets**.

#### 1. Experience Replay Buffer

Supervised learning assumes training mini-batches consist of independent and identically distributed (i.i.d.) samples. Reinforcement learning violates this badly: consecutive transitions along a trajectory are heavily **temporally correlated** (neighboring video frames within a single second of gameplay are nearly identical). Updating the network sequentially on transitions as they arrive biases the weights heavily toward the most recent trajectory, causing catastrophic forgetting, oscillations, or divergence.

> [!abstract] Definition: Experience Replay Buffer
> An **experience replay buffer** is a fixed-size circular queue (holding the most recent $N$ transitions) that stores experienced tuples $(s, a, r, s')$ (plus terminal status). During training, the agent draws **random mini-batches** from across the buffer rather than training on consecutive steps.

> [!figure] Figure Placeholder: Figure 11.7 - Fixed-capacity circular replay buffer storing historical transitions $(s, a, r, s')$, from which randomly shuffled mini-batches spanning diverse time steps are sampled for gradient descent.

Drawing random mini-batches out of order yields two major advantages:
- **Decorrelation:** Transitions in a mini-batch come from completely different moments in time, breaking temporal correlations and restoring the stable supervised-learning regime that stochastic gradient descent was built for.
- **Data Efficiency:** Every costly environment interaction can be sampled and learned from multiple times rather than discarded after a single step.

#### 2. Target Networks

The second instability has an evocative nickname: **the network chases its own tail**. Look back at the TD target $y = r + \gamma \max_{a'} Q(s', a'; \theta)$. If the *exact same* parameter vector $\theta$ produces both the prediction $Q(s, a; \theta)$ and the target $y$, then every single gradient step that moves the prediction closer to the target *also moves the target itself*. Chasing a continuously shifting goal prevents optimization from ever settling.

> [!abstract] Definition: Target Network
> A **target network** $Q(s, a; \theta^-)$ is a separate, frozen copy of the online Q-network $Q(s, a; \theta)$ used exclusively to compute the Bellman targets:
> $$
> y = r + \gamma \max_{a'} Q(s', a'; \theta^-)
> $$
> Its weights $\theta^-$ are held fixed and periodically synchronized from the online network ($\theta^- \leftarrow \theta$) every $C$ updates (for example, every $1{,}000$ steps).

> [!figure] Figure Placeholder: Figure 11.8 - Dual-network DQN training flow: the online Q-network produces predictions $Q(s, a; \theta)$, the periodically frozen target network produces stationary targets $r + \gamma \max_{a'} Q(s', a'; \theta^-)$, and the loss between them updates only $\theta$.

Because the target network remains frozen across $C$ updates, the optimization locally resembles ordinary supervised regression against fixed labels. Decoupling the target from immediate weight updates dramatically stabilizes training and suppresses divergence. Together—a deep neural function approximator, experience replay, and target networks—form the triad that launched modern Deep Reinforcement Learning.

> [!summary] Key Takeaways from Section 11.2
> - State-value $V(s)$ and action-value $Q(s, a)$ functions quantify expected long-term returns; the Bellman equation $V(s) = \mathbb{E}[R + \gamma V(s')]$ decomposes value recursively, enabling backward value propagation via backup diagrams.
> - Dynamic programming (Value Iteration and Policy Iteration) solves MDPs iteratively to find $V^*$ and $\pi^*$, but requires a full environment model.
> - Tabular Q-learning learns $Q(s, a)$ model-free via $\epsilon$-greedy exploration and TD error updates, but cannot scale to large or continuous state spaces.
> - Deep Q-Networks replace the Q-table with a neural network and stabilize training using **experience replay** (breaking temporal correlations) and **target networks** (fixing moving regression targets).

---

# 11.3 Policy-Based and Actor-Critic Methods

## Policy Gradient Methods

Every algorithm we have built so far takes an indirect route: learn value functions first, and derive behavior afterward by taking greedy $\arg\max$ actions over those values. What if we cut out the middleman and optimize the policy *directly*? That is the core philosophy of **policy gradient methods**.

### Direct Policy Optimization

In policy gradient methods, we explicitly parameterize the policy as $\pi_\theta(a \mid s)$—a function (such as a neural network) with parameter vector $\theta$ that outputs a probability distribution over actions given state $s$. Rather than estimating Q-values, we define an objective function $J(\theta)$ equal to the **expected cumulative return** under $\pi_\theta$, and optimize $\theta$ directly via **gradient ascent**—climbing uphill on the surface of expected return just as supervised learning descends a loss surface.

> [!figure] Figure Placeholder: Figure 11.9 - Illustrative expected return surface $J(\theta)$ showing policy parameter $\theta$ climbing uphill via gradient ascent updates toward higher-return policies.

Underneath all the calculus lies a crystal-clear intuition worth memorizing verbatim: **reinforce good actions, suppress bad ones**. Increase the probability of actions that lead to high returns, and decrease the probability of actions that lead to poor returns.

### The REINFORCE Algorithm (Monte Carlo Policy Gradient)

**REINFORCE** is the foundational policy gradient algorithm and the cleanest entry point into direct policy optimization. It is a **Monte Carlo** method: the agent rolls out complete episodes from start to finish and uses the actual observed episode returns to estimate $\nabla_\theta J(\theta)$.

Three defining properties flow directly from this Monte Carlo design:
1. **Unbiased Gradient Estimates:** Because returns are computed from genuine full trajectories without any function-approximation bias, the gradient estimate is exact in expectation.
2. **Full-Episode Requirement:** The agent must wait until an entire episode terminates before making a single parameter update. This slows down wall-clock learning and prevents use in continuing (non-terminating) tasks.
3. **Zero Bootstrapping:** Returns are calculated end-to-end from actual experienced rewards rather than bootstrapped from a learned value estimate.

> [!theorem] REINFORCE Policy Gradient Update Rule
> For each time step $t$ of a sampled trajectory, the policy parameters $\theta$ are updated by gradient ascent:
> $$
> \Delta \theta = \alpha \, \nabla_\theta \log \pi_\theta(a_t \mid s_t) \, G_t
> $$
> where:
> - $\alpha$ is the **learning rate** (step size),
> - $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ is the **score function**—the direction in parameter space that increases the log-probability of taking action $a_t$ in state $s_t$, and
> - $G_t$ is the **return** acting as a signed weight that scales (or reverses) the step—pushing well-rewarded actions up and poorly rewarded actions down.

Putting the algorithm in motion gives a clean four-step iterative loop:
1. **Sample an episode** by executing the current policy $\pi_\theta$ until termination.
2. **Compute returns** associated with every time step in the episode.
3. **Weight each action's log-probability gradient** by the return that followed it.
4. **Update $\theta$** via gradient ascent so high-return actions become more probable and low-return actions become less probable, then repeat with the improved policy.

> [!warning] Local vs. Global Optimality
> Because the expected return objective $J(\theta)$ is generally non-convex, gradient ascent converges to a **locally optimal** policy rather than a guaranteed global optimum. Good parameter initialization and sustained exploration therefore remain essential.

### Variance Reduction: Causality Constraints, Baselines, and the Advantage Function

Being mathematically unbiased is not enough to make REINFORCE work smoothly in practice. Because every gradient estimate comes from a single sampled trajectory—and random episodes can differ wildly in outcome—raw Monte Carlo returns fluctuate drastically from episode to episode. This **high variance** injects severe noise into gradient updates, slowing convergence to a crawl or derailing learning altogether. Two classic variance-reduction refinements tame this noise without breaking unbiasedness.

#### 1. Causality Constraint (Reward-to-Go)

If you weight action $a_t$ by the *entire* episode return (including rewards collected *before* time step $t$), you commit a **causality violation**. Action $a_t$ could not possibly have caused rewards earned prior to $t$; those past rewards carry zero signal about $a_t$ and contribute pure variance.

The remedy is immediate: weight each action $a_t$ strictly by the **rewards that occur from step $t$ onward** (the *reward-to-go*):

$$
G_t = \sum_{t' = t}^{T-1} \gamma^{t' - t} r_{t'+1}
$$

(or the undiscounted sum $\sum_{t' \ge t} r_{t'+1}$ when $\gamma = 1$). Applying causality tightens the gradient estimate immediately by attributing to each action only the consequences it could genuinely influence.

#### 2. Baselines and the Advantage Function

Even with causality applied, raw returns have a subtle flaw. Suppose you are in a very favorable state where *every* action yields a large positive return (say $+90$ for a mediocre move and $+100$ for a great move). Weighting by raw return pushes *both* probabilities up, forcing the optimizer to fight over noisy relative magnitudes.

The sharper question is not *"how much return followed this action?"* but *"how much better was this action than what we typically achieve in this state?"* Subtracting the state-value baseline $V(s)$ produces the **advantage function**.

> [!abstract] Definition: Advantage Function $A(s, a)$
> The **advantage function** measures the relative merit of taking action $a$ in state $s$ compared to the average value of state $s$:
> $$
> A(s, a) = Q(s, a) - V(s)
> $$

Subtracting the baseline $V(s)$ centers the learning signal cleanly around zero:
- If $A(s, a) > 0$, action $a$ outperformed the state's typical expectation $\to$ **reinforce** it.
- If $A(s, a) < 0$, action $a$ underperformed the state's typical expectation $\to$ **suppress** it (even if its absolute return happened to be positive!).

Crucially, subtracting a state-dependent baseline $V(s)$ removes massive variance **without introducing any bias** into the policy gradient expectation. And once we decide to *learn* both the policy $\pi_\theta(a \mid s)$ and the baseline value function $V_w(s)$ simultaneously, we arrive directly at the **Actor–Critic** architecture.

---

## Actor-Critic Methods, A2C, and PPO

### Limitations of Vanilla Policy Gradients

Before diving into modern algorithms, notice how three compounding weaknesses render vanilla REINFORCE impractical for complex tasks:

1. **High Variance:** Monte Carlo sampling from full episodes injects enormous run-to-run noise into every gradient update.
2. **Severe Data Inefficiency:** REINFORCE is strictly **on-policy**—collected trajectories must be discarded immediately after a single parameter update, forcing expensive fresh rollouts on every iteration.
3. **The Path Forward (Learned Critics):** Replacing noisy raw returns with a learned value function anchors the gradient estimates inside a dramatically narrower variance band, motivating the shift to Actor–Critic architectures.

### The Actor–Critic Architecture

Actor–Critic methods split RL into a tight division of labor between two jointly trained neural networks:

- **The Actor ($\pi_\theta(a \mid s)$):** Learns the policy and selects actions to maximize expected return. It updates its parameters using advantage feedback supplied by the critic.
- **The Critic ($V_w(s)$):** Learns the state-value function to judge how good each state is. It continuously sharpens its value predictions using environment feedback $(s, r, s')$ via bootstrapping.

> [!figure] Figure Placeholder: Figure 11.10 - Actor–Critic feedback loop: the Actor $\pi_\theta(a \mid s)$ selects action $a$, the environment returns next state $s'$ and reward $r$, the Critic $V_w(s)$ updates its value estimate and computes advantage $A(s, a)$, which flows back to guide the Actor's update.

Follow the closed loop: the actor takes an action, the environment answers with a reward and next state, the critic updates its estimate of $V(s)$ and calculates how much better or worse the action was via the advantage $A(s, a)$, and that centered advantage signal guides the actor's policy update. Both halves depend intimately on one another, which is why they are always trained together as a pair.

### Advantage Actor-Critic (A2C)

**A2C (Advantage Actor-Critic)** turns the actor–critic concept into a workhorse practical algorithm through two algorithmic refinements and one key engineering design:

1. **Advantage-Centered Updates:** Rather than weighting policy gradients by raw returns, A2C uses advantage estimates $A(s, a)$ so updates reflect relative action quality compared to the state average.
2. **Bootstrapping via the Critic:** Instead of waiting until the end of an episode to collect Monte Carlo returns, A2C bootstraps using the critic's next-state estimate $V_w(s')$ (forming a TD advantage estimate $A_t \approx r_t + \gamma V_w(s_{t+1}) - V_w(s_t)$). Updates happen much sooner and carry drastically lower variance.
3. **Synchronous Parallel Workers:** A2C spawns multiple worker agents running in parallel, each interacting with its own copy of the environment. Crucially, A2C places a **synchronization barrier** so the learner waits for all workers to finish collecting their rollout batch before computing a unified gradient update. That synchronization prevents mixing gradients computed from slightly stale, out-of-sync policies—yielding clean, consistent, lower-variance updates and more reliable convergence.

### Proximal Policy Optimization (PPO)

While A2C dramatically reduces variance, two practical headaches remain: taking an overly large gradient step on a policy can catastrophically collapse performance (because bad actions generate bad future data), and discarding every batch after one gradient step keeps sample efficiency low. **Proximal Policy Optimization (PPO)** solves both issues with a remarkably elegant clipping mechanism—making it the industry-standard default across robotics, complex games (such as OpenAI Five), and LLM alignment (ChatGPT-style RLHF).

At every update, PPO compares how likely the *new* policy $\pi_\theta$ makes an action relative to the *old* policy $\pi_{\theta_{\text{old}}}$ that originally collected the data via the **probability ratio**:

$$
r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}
$$

If $r_t(\theta) = 1$, the policy has not changed on that action; if $r_t(\theta) > 1$, the action has become more likely; if $r_t(\theta) < 1$, less likely. PPO restricts this ratio to remain inside a safe trust band $[1 - \epsilon, 1 + \epsilon]$ using its **clipped surrogate objective**:

> [!theorem] PPO Clipped Surrogate Objective
> $$
> L^{\text{CLIP}}(\theta) = \mathbb{E}_t \left[ \min\Big( r_t(\theta)\,\hat{A}_t, \; \operatorname{clip}\!\big(r_t(\theta),\, 1 - \epsilon,\, 1 + \epsilon\big)\,\hat{A}_t \Big) \right]
> $$
> where $r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$ is the policy probability ratio, $\hat{A}_t$ is the estimated advantage, and $\epsilon$ defines the clipping band $[1 - \epsilon, 1 + \epsilon]$.

> [!figure] Figure Placeholder: Figure 11.11 - PPO clipping mechanism illustrating the policy ratio $r(\theta)$ constrained within the trust band $[1 - \epsilon, 1 + \epsilon]$, flattening the objective whenever an update tries to push the policy outside the safe zone.

Look at why this clipping device is so effective:
- **Safe, Bounded Updates:** No matter how tempting a huge advantage estimate looks, if a gradient step attempts to push $r_t(\theta)$ outside $[1 - \epsilon, 1 + \epsilon]$, the objective clips flat at the boundary, zeroing out further incentive to drift too far in a single update.
- **Superior Sample Efficiency via Data Reuse:** Because clipping guarantees that $\pi_\theta$ stays close to the behavior policy $\pi_{\theta_{\text{old}}}$ that gathered the batch, PPO can safely **reuse the same batch of transitions for multiple gradient updates** rather than discarding it after one step—making PPO dramatically more sample-efficient than A2C.

| Algorithm | Return / Signal Estimate | Bootstrapping | Data Reuse / Sample Efficiency | Key Stabilization Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **REINFORCE** | Full Monte Carlo return $G_t$ (optionally reward-to-go) | No | Single update per rollout (low) | Causality constraint & state baseline |
| **A2C** | Advantage $A(s, a)$ via learned critic $V_w(s)$ | Yes | Single synchronized update per batch (moderate) | Bootstrapped advantage + synchronous parallel workers |
| **PPO** | Advantage $\hat{A}_t$ with probability ratio $r_t(\theta)$ | Yes | Multiple epochs per batch (high) | Clipped policy ratio within $[1 - \epsilon, 1 + \epsilon]$ |

> [!summary] Key Takeaways from Section 11.3
> - Policy gradient methods parameterize $\pi_\theta(a \mid s)$ directly and climb expected return $J(\theta)$ via gradient ascent: reinforce good actions, suppress bad ones.
> - REINFORCE is unbiased but suffers from severe variance and data inefficiency; causality (reward-to-go) and subtracting a state-value baseline $V(s)$ to form the advantage $A(s, a) = Q(s, a) - V(s)$ reduce variance without introducing bias.
> - Actor–Critic architectures jointly train a policy (actor) and a bootstrapped value estimator (critic); A2C adds bootstrapped advantages with synchronous parallel workers.
> - PPO clips the policy probability ratio inside $[1 - \epsilon, 1 + \epsilon]$, preventing destructive policy drift while enabling multi-epoch batch reuse for high sample efficiency.

---

# 11.4 Applications of Reinforcement Learning

## The Universal RL Cycle Across Domains

Having built the theoretical and algorithmic machinery of reinforcement learning, let us step back and ask: *where is all of this actually deployed in the real world?* Remarkably, whether you look at superhuman board-game bots, dexterous robotic manipulators, or frontier reasoning language models, every single system runs the **exact same four-part RL cycle**:

- **Agent:** The decision maker (a game bot, a robotic arm controller, or a large language model).
- **Environment:** The interactive world supplying observations (an Atari emulator, a physical laboratory floor, or an ongoing conversation).
- **Reward:** The scalar feedback signal (a game score, a physical control cost/success metric, or a human preference/verifier score).
- **Policy:** The state-to-action mapping continuously refined to maximize cumulative return.

As we compare three major domains below, keep this loop in view and notice the recurring theme: **the loop never changes, yet the reward signal looks completely different in each setting—and defining that reward is often the hardest engineering problem.**

## Gaming vs. Robotics: Contrasting Reward Structures

Game playing and robotics are the two classical proving grounds of RL, and setting them side by side reveals how profoundly the reward structure dictates engineering effort.

In **game playing** (landmark systems such as **AlphaGo** and **Atari DQN agents**), the agent learns through pure trial and error to maximize an **explicit, discrete scalar score** that the game already hands out (for instance, $+1$ point when scoring or winning). Equally important, the environment is fully simulated: agents can take billions of training steps cheaply, and crashing or losing a match costs nothing.

In **robotics**, agents learn physical control policies to navigate real or simulated physical space. Unlike a video game, physical reality does not come with a built-in scoreboard. Engineers must manually construct **dense, continuous, environment-centric reward functions** that simultaneously balance competing physical objectives—for example, rewarding progress toward a goal while penalizing excessive energy consumption, mechanical instability, and positional error all at once. Consequently, in robotics projects, **reward design**—rather than choosing between RL algorithms—is frequently the most difficult part of the entire system.

| Dimension | Game Playing (Atari, AlphaGo) | Robotics (Physical Control) | Large Language Models (Reasoning & Alignment) |
| :--- | :--- | :--- | :--- |
| **Agent** | Game-playing bot | Robotic arm / physical controller | Large Language Model (LLM) |
| **Environment** | Fully simulated game / emulator | Physical space or physics simulator | Prompt / multi-turn conversation |
| **Reward Signal** | Explicit, discrete scalar score (e.g., $+1$) | Dense, continuous, manually engineered multi-term objective (penalizing energy, instability, positional error) | Verifiable outcome checkers (reasoning) or learned Reward Model from human rankings (RLHF) |
| **Rollout / Failure Cost** | Negligible; billions of cheap simulated steps | High in physical hardware; safety & wear constraints | Expensive inference & costly human annotation (mitigated by learned RMs / automated verifiers) |
| **Primary Engineering Bottleneck** | Exploration and long-horizon credit assignment | Careful reward engineering reflecting physical constraints | Defining alignment/quality rewards & scaling verifiable feedback |

## Post-Training and Reasoning in Large Language Models

The newest—and most publicly transformative—application of RL is the **post-training of Large Language Models (LLMs)**. Only a few years ago, RL was associated mainly with Atari games and Go; today, RL is the primary engine turning raw next-token predictors into systems that reason deeply and behave safely.

This marks a fundamental **paradigm shift** between supervised learning and reinforcement learning:

- **Supervised Fine-Tuning (SFT) teaches imitation:** The model learns to mimic the surface style and content of reference responses present in its dataset.
- **Reinforcement Learning teaches capability:** Because RL optimizes directly for **verifiable outcomes** rather than similarity to a fixed reference answer, the model can discover novel problem-solving strategies that never appeared anywhere in its training data.

Frontier **reasoning models** provide the clearest proof of this shift. Systems such as **DeepSeek-R1** rely on reinforcement learning as the primary driver of **chain-of-thought reasoning**, achieving frontier performance through policy optimization rather than relying on parameter scaling alone.

## Bridging Capability and Alignment: Human Feedback vs. Automated Verifiers

RL shines whenever an outcome can be checked programmatically (like a game score, a math answer, or passing unit tests). However, when we want an LLM to be *safe, helpful, funny, or ethical*, we hit an immediate wall: no simple closed-form formula can evaluate whether a paragraph is tactful or ethically sound.

**Reinforcement Learning from Human Feedback (RLHF)** bypasses this wall indirectly:
1. Human raters compare candidate model responses and rank them.
2. A **Reward Model** is trained on those preference pairs to translate human judgment into a continuous scalar score for any output.
3. **Policy optimization** improves the language model against that learned proxy reward.

In this chain, human judgment is the input, aligned model behavior is the output, and the reward model is the differentiable bridge connecting them. At the same time, because collecting human annotations at scale is slow and costly, the field is now shifting rapidly toward **automated verifiers**—using modern policy optimization frameworks such as **GRPO** and **GSPO**—to train reasoning capabilities without heavy dependence on manual human labeling.

> [!summary] Key Takeaways from Section 11.4
> - Every RL deployment—games, robotics, and LLMs—shares the exact same agent–environment–state–action–reward loop; the key differentiator is the nature of the reward signal.
> - Gaming provides cheap simulation and explicit discrete scores, whereas robotics requires carefully engineered dense continuous rewards balancing physical constraints like energy, stability, and error.
> - In LLM post-training, SFT teaches imitation while RL unlocks genuine reasoning capability (exemplified by chain-of-thought models like DeepSeek-R1).
> - RLHF turns subjective human preferences into a differentiable reward objective, while the frontier is increasingly moving toward automated verifiers (such as GRPO and GSPO) to reduce costly human annotation.

---

# 11.5 Reinforcement Learning through Human Feedback (RLHF)

## Why RLHF Is Needed: The Alignment Problem

Why can we not stop after pre-training a massive language model on internet-scale text? Because a pre-trained base LLM is optimized strictly for **next-token prediction**. Nothing inside that language-modeling objective mentions user intent, helpfulness, honesty, or safety—which is why raw base models are often unpredictable, unhelpful, or potentially unsafe without further alignment.

A natural first instinct would be to add extra terms to the loss function rewarding helpfulness and safety. Immediately, however, we run into the core obstacle of alignment: **qualities such as ethics, humor, tact, and safety cannot be written down as explicit closed-form loss functions.** Nobody can specify an algebraic equation defining what makes an answer tactful.

RLHF resolves this dilemma through a powerful guiding philosophy:

> [!note] Guiding Philosophy of RLHF
> **Do not encode human values—model them through interaction.** Human preferences are learned from comparative feedback rather than hard-coded into a mathematical loss function.

From this principle flows the structured **three-stage RLHF alignment pipeline**, where each stage supplies exactly what the next stage needs:
1. **Stage 1 — Supervised Fine-Tuning (SFT):** Establishes a strong behavioral baseline.
2. **Stage 2 — Reward Modeling (RM):** Converts human preference rankings into a continuous scalar reward signal.
3. **Stage 3 — Policy Optimization (PPO + KL Penalty):** Fine-tunes the LLM policy against the reward model while constraining drift away from the baseline.

> [!figure] Figure Placeholder: Figure 11.12 - End-to-end three-stage RLHF alignment pipeline: Stage 1 (Base LLM $\to$ SFT on human demonstrations), Stage 2 (Prompt $\to$ Multiple candidate outputs $\to$ Human rankings $\to$ Bradley–Terry Reward Model), Stage 3 (LLM policy optimized via PPO against Reward Model score with KL-divergence penalty back to SFT baseline).

## Stage 1: Supervised Fine-Tuning (SFT)

Starting from the pre-trained base LLM, **Stage 1** fine-tunes the model via standard supervised learning on a curated dataset of human-written instruction and response pairs. Through these demonstrations, the model learns the format, tone, and conventions of desirable dialogue: answering the question that was actually asked, staying on topic, and refusing safely when a request is inappropriate.

Why is Stage 1 necessary yet *insufficient* on its own? Because **SFT sets a behavioral floor, not a ceiling.** In supervised training, every curated example is treated as equally correct—there is no comparative signal telling the model that one good response is *better* than another merely acceptable response. Consequently, SFT teaches the model what is *acceptable*, yielding a structured, instruction-following starting point. Climbing beyond that floor toward what is truly *best* requires an explicit notion of preference—which brings us to Stage 2.

## Stage 2: Reward Modeling and the Bradley–Terry Model

**Stage 2** bridges human judgment and numerical optimization. For a given prompt $x$, the model generates several candidate responses. Human raters compare those outputs side by side and **rank** them according to quality, helpfulness, and safety. A separate neural network—the **Reward Model** $r_\phi(x, y)$—is then trained to replicate those human preference rankings as continuous scalar scores.

Two design details make Stage 2 work reliably at scale:

1. **Why Pairwise Rankings Instead of Absolute Scores?** Asking human raters to assign an absolute score (say, $7.4$ out of $10$) is mentally taxing and notoriously inconsistent across annotators. Asking which of two responses is better carries far **lower cognitive load** and yields much more consistent, reliable preference data across raters.
2. **The Bradley–Terry Model:** To turn discrete binary pairwise comparisons (*"response $y_w$ is preferred over response $y_l$"*) into a smooth, continuous scalar reward signal, RLHF relies on the **Bradley–Terry model**:
   $$
   P(y_w \succ y_l \mid x) = \sigma\!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
   $$
   where $\sigma(\cdot)$ is the logistic sigmoid function. Training the reward model to maximize the likelihood of observed human rankings turns discrete preference comparisons into a smooth, differentiable scoring function.

Once trained, this reward model unlocks scalability: it can evaluate and score *any* new output automatically across vast response spaces without requiring a human in the loop during every optimization iteration, making Stage 3 computationally affordable.

## Stage 3: Policy Optimization with PPO and KL-Divergence Penalty

**Stage 3** brings reinforcement learning directly onto the language model itself. In this stage, the LLM serves as the **policy (agent)** $\pi_\theta$, and its **actions** are the token sequences $y$ it generates in response to prompts $x$. **Proximal Policy Optimization (PPO)**—developed in Section 11.3—updates $\pi_\theta$ to maximize the scalar quality score returned by the frozen reward model $r_\phi(x, y)$.

However, optimizing solely against a learned proxy reward model exposes a serious hazard: **catastrophic drift (reward hacking)**. Left unconstrained, the policy can discover quirks or blind spots in the reward model and drift into strange, degenerate, unreadable text that scores artificially high while making no sense to humans.

To prevent this collapse, Stage 3 adds a **KL-divergence penalty** measuring how far the active policy $\pi_\theta$ has drifted from the frozen SFT baseline policy $\pi_{\text{SFT}}$, charging the model proportionally for diverging too far:

$$
R_{\text{total}}(x, y) = r_\phi(x, y) - \beta \, D_{\text{KL}}\!\left(\pi_\theta(y \mid x) \,\|\, \pi_{\text{SFT}}(y \mid x)\right)
$$

where $\beta > 0$ controls the strength of the tether back to the SFT foundation. This constraint secures both improvement and linguistic coherence simultaneously.

| Stage 3 Component | Role in RLHF Policy Optimization |
| :--- | :--- |
| **Policy ($\pi_\theta$)** | The LLM acting as the agent, generating token sequences as actions |
| **Reward Model ($r_\phi$)** | Frozen proxy evaluator scoring output quality and safety based on human preferences |
| **KL-Divergence Penalty** | Measures and penalizes drift from the SFT baseline to preserve coherence and prevent reward hacking |
| **PPO Update** | Takes stable, clipped gradient steps maximizing the regularized reward objective |

> [!summary] Key Takeaways from Section 11.5
> - **Alignment is a three-stage pipeline:** SFT builds the behavioral baseline, the Reward Model encodes human preferences into a continuous score, and PPO optimizes the policy safely against that score.
> - **SFT is a floor, not a ceiling:** Imitating demonstrations teaches acceptable behavior, but preference-driven RL is needed to distinguish what is truly best.
> - **Human preferences become scalable:** Collecting pairwise rankings (lower cognitive load, higher consistency) and fitting a Bradley–Terry reward model enables scoring massive output spaces without a human in every iteration.
> - **Stability comes through constraint:** Pairing PPO's clipped updates with a KL-divergence penalty back to the SFT baseline prevents degenerate drift while preserving fluency and coherence.
> - **Values are modeled, not coded:** Rather than hard-coding ethics or helpfulness into a loss function, RLHF models human values through interaction and feedback.

---

# 11.6 Experiential Learning: Implementing Deep Q-Networks (DQN) on CartPole-v1

In this hands-on walkthrough—synthesized directly from the Week 11 Experiential Learning notebook (`Module_11_EL_.ipynb`)—we move from theory to working PyTorch code. Recall from Section 11.2 that tabular Q-learning collapses on continuous state spaces, while naive neural Q-learning diverges due to temporally correlated transitions and moving TD targets. Here we implement **Deep Q-Networks (DQN)** (Mnih et al., 2015) from scratch to solve Gymnasium's classic continuous-state control benchmark, **`CartPole-v1`**, where the agent must balance an inverted pole vertically on a moving cart directly from continuous 4-dimensional state measurements without manual feature engineering.

## Problem Framing and Implementation Objectives

> [!example] Example: CartPole-v1 Deep Q-Network Implementation Task
> Implement and evaluate a complete PyTorch Deep Q-Network agent on Gymnasium's `CartPole-v1` environment satisfying four engineering objectives:
> 1. Construct a `ReplayBuffer` class using a fixed-capacity cyclic queue to store and randomly sample state transitions.
> 2. Build a Multi-Layer Perceptron `QNetwork` mapping continuous 4-dimensional environment states to 2 discrete action Q-values.
> 3. Implement a `DQNAgent` and training loop incorporating $\epsilon$-greedy exploration, periodic Target Network synchronization, and bootstrapped Temporal Difference (TD) target computation with Smooth L1 (Huber) loss.
> 4. Train and evaluate the agent over $250$ episodes on `CartPole-v1`, logging $25$-episode rolling averages and visualizing episode rewards plus a $10$-episode moving average against the maximum benchmark score of $500$.

**Solution:**
Below, we walk through every module of the implementation—environment setup, replay buffer, Q-network architecture, DQN agent updates, training loop, and observed training metrics—unpacking the exact engineering choices that keep training stable. $\blacksquare$

## Environment Setup and Reproducibility

First, we install `gymnasium` (`1.3.0`), import PyTorch (`2.8.0`), NumPy (`1.26.4`), Matplotlib, and Python's `collections.deque`, and fix random seeds across PyTorch, NumPy, and Python's `random` module (`42`) for reproducible runs. In the executed notebook environment, training runs cleanly on CPU (`PyTorch: 2.8.0 | device: cpu`).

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

Two clean building blocks form the backbone of the agent:

1. **`ReplayBuffer`:** Uses `collections.deque(maxlen=capacity)` as a fixed-capacity circular queue ($N = 10{,}000$) that automatically evicts the oldest transitions once full. Each entry stores the $5$-tuple $(s, a, r, s', d)$, where $d$ (`done`) indicates whether the episode terminated or truncated. During `sample(batch_size)`, `random.sample` draws an uncorrelated mini-batch, `zip(*...)` transposes the tuples into separate column arrays, and vectorized `np.array(...)` $\to$ `torch.tensor(...)` conversion moves the entire batch onto `device` without slow Python loops. Notice the data types: continuous tensors (`state`, `reward`, `next_state`, `done`) use `torch.float32`, while discrete action indices use `torch.long` so they can index directly into network outputs via `.gather(...)`.
2. **`QNetwork`:** Because `CartPole-v1` exposes a compact $4$-dimensional continuous state vector (cart position, cart velocity, pole angle, pole angular velocity) rather than raw pixel images, a $3$-layer **Multi-Layer Perceptron (MLP)** replaces convolutional layers: `Linear(4, 128) -> ReLU -> Linear(128, 128) -> ReLU -> Linear(128, 2)`. Notice there is **no activation function on the final layer**, since Q-values are unbounded real-valued return estimates.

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

The `DQNAgent` class wires together both stabilizing mechanisms from Section 11.2:

- **Dual Networks:** Initializes the online network `self.q_net` and the target network `self.target_net` with identical initial weights (`load_state_dict`). Only `self.q_net` parameters are passed to the Adam optimizer (`lr=1e-3`).
- **$\epsilon$-Greedy Action Selection (`select_action`):** With probability $\epsilon$, returns a uniform random discrete action; otherwise passes the single state through `self.q_net` under `torch.no_grad()` and returns `argmax`.
- **TD Update Step (`train_step`):**
  - Waits until the replay buffer holds at least `batch_size` ($64$) transitions before starting gradient updates.
  - Extracts the predicted Q-value specifically for each action that was actually taken in the batch using `self.q_net(states).gather(1, actions.unsqueeze(1)).squeeze(1)`.
  - Computes the bootstrapped Bellman target under `torch.no_grad()` using the frozen `target_net`:
    $$
    y_i = r_i + (1 - d_i)\,\gamma \max_{a'} Q_{\text{target}}(s'_i, a'; \theta^-)
    $$
    Look closely at the terminal mask $(1 - d_i)$: whenever a transition ends the episode ($d_i = 1$), there is no next state to bootstrap from, so the factor zeroes out future value and sets $y_i = r_i$.
  - Computes **Smooth L1 Loss (Huber Loss)** via `nn.functional.smooth_l1_loss(q_values, target_q)` instead of plain MSE, preventing huge early TD errors from triggering destabilizing gradient spikes.
- **Periodic Hard Sync (`update_target_network`):** Copies the current online weights straight into `self.target_net`.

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

The training pipeline instantiates `CartPole-v1` and trains for $250$ episodes. After every environment step, the transition is pushed into the replay buffer and one gradient update (`agent.train_step()`) is executed. At the end of each episode, $\epsilon$ decays multiplicatively by $0.985$ (floored at $\epsilon_{\min} = 0.01$), gradually shifting the policy from pure exploration ($\epsilon = 1.0$) toward near-greedy exploitation. Every $10$ episodes, the target network is synchronized with the online Q-network.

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

Running the notebook produced the following exact $25$-episode rolling reward progression as $\epsilon$ annealed from $1.000$ down to $0.023$:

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

Look at the dynamics revealed in these numbers: during the first $50$ episodes, high exploration ($\epsilon \ge 0.470$) keeps average rewards around $30\text{--}35$ while populating the replay buffer with diverse experience. Between Episodes $50$ and $125$, the agent learns strong balancing behavior rapidly, quadrupling its $25$-episode average from $34.9$ to $123.4$. Between Episodes $150$ and $200$, notice a temporary non-stationary dip ($100.7 \to 91.1 \to 93.2$)—a common phenomenon in value-based deep RL as the evolving policy shifts the state distribution—before recovering strongly to its highest $25$-episode average of $141.6$ by Episode $250$.

To visualize both episode-to-episode variance and the underlying learning trend, the notebook plots raw per-episode returns overlaid with a $10$-episode moving average computed via `np.convolve` and a dashed reference line marking the `CartPole-v1` maximum benchmark of $500$:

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

Synthesizing the notebook's empirical results highlights four practical engineering lessons for implementing value-based Deep RL:

- **Target Network Synchronization Interval:** Synchronizing `target_net` too frequently reintroduces moving-target divergence, whereas periodic copying (every $10$ episodes here) keeps Bellman regression targets stationary long enough for Adam gradients to converge smoothly.
- **Buffer Sampling Efficiency:** Backing `ReplayBuffer` with `collections.deque(maxlen=capacity)` and converting sampled batches via vectorized NumPy arrays into PyTorch tensors avoids Python loop bottlenecks as buffer size grows.
- **Huber (Smooth L1) Loss Stability:** Replacing standard MSE with Smooth L1 loss damps extreme gradient spikes triggered by large initial TD errors early in training.
- **Annealed $\epsilon$-Greedy Schedule:** Decaying $\epsilon$ smoothly from $1.0$ toward $\epsilon_{\min} = 0.01$ ensures broad initial state coverage before transitioning to fine-tuned exploitation as Q-value estimates mature.

---

# Skeleton Index

## 11.1 Introduction to Reinforcement Learning and Markov Decision Processes

### Introduction to Reinforcement Learning

**Foundations & The Agent–Environment Interaction Loop**
- Contrast the overarching objective of reinforcement learning with that of supervised or generative modeling.
- State the core trial-and-error principle driving reinforcement learning and explain why no explicit supervisor is required.
- Sketch and label the complete agent–environment interaction loop, identifying all five foundational components and the signals crossing the boundary at time step $t$.
- State the rule for drawing the agent–environment boundary and explain why it is a modeling decision rather than a physical fact.

**State vs. Observation**
- Distinguish between a state $s$ and an observation $o$, illustrating each with a concrete example.
- Explain why receiving observations rather than full states increases the difficulty of learning.

**Action Spaces and Policies**
- Compare discrete and continuous action spaces with examples, and explain why the distinction impacts algorithm design.
- Define a policy $\pi$ and explain its central role relative to every other component in reinforcement learning.

**Reward vs. Return**
- Distinguish between immediate reward $r_t$ and cumulative return $G_t$, and state which quantity the agent truly optimizes.
- **Example: Immediate Reward vs. Long-Run Return in Chess** — Suppose a chess-playing agent faces a tactical position where sacrificing a valuable piece immediately incurs a negative step reward $r_t < 0$, yet forces a checkmate sequence several moves later that yields a large positive terminal reward. Compare how an agent optimizing immediate reward $r_t$ behaves versus an agent optimizing cumulative return $G_t$.

### Markov Decision Processes (MDPs)

**Formal MDP Formulation**
- State the formal mathematical tuple defining a Markov Decision Process and explain the role of each component.

**The Markov Property**
- State the Markov property formally in probabilistic notation and explain its meaning in plain language.
- Identify three consequences of the Markov property, including its practical implication for state representation design.

**Stochastic Transitions**
- Define the transition function $T(s, a, s')$, give real-world examples of nondeterminism, and explain why stochastic transitions require policies rather than fixed action sequences.

**Discounted Return and the Discount Factor ($\gamma$)**
- Write the mathematical formula for the discounted return $G_t$ in terms of future rewards and $\gamma$.
- Analyze how varying $\gamma$ across its range shapes an agent's planning horizon and decision-making behavior.

**Policies, Optimal Policies, and Planning vs. Reflex Agents**
- Define and distinguish deterministic policies, stochastic policies, and an optimal policy $\pi^*$.
- Explain why stochastic policies can be advantageous in specific settings.
- Compare a reflex agent with a planning agent executing $\pi^*$ offline, identifying the practical advantage of solving an MDP.

## 11.2 Value-Based Reinforcement Learning Methods

### Value Functions and the Bellman Equation

**State-Value and Action-Value Functions**
- Define the state-value function $V^\pi(s)$ and the action-value function $Q^\pi(s, a)$, contrasting the question each answers and explaining why one is more directly useful for control.

**The Bellman Equation and Backup Diagrams**
- State the Bellman equation formally and explain its recursive insight in one sentence.
- Sketch a Bellman backup diagram from memory and explain both its top-down structural reading and its bottom-up value propagation reading.

**Optimal Policies and Optimal Value Functions**
- Define the optimal policy $\pi^*$ and optimal value function $V^*(s)$, emphasizing what "simultaneously across all states" means.
- Explain how knowing $V^*(s)$ simplifies action selection at runtime and identify where the true computational difficulty lies.

**Dynamic Programming: Value Iteration and Policy Iteration**
- Explain the general framework of dynamic programming and state its primary requirement/limitation.
- Contrast Value Iteration and Policy Iteration, detailing the alternating phases of Policy Iteration and the typical convergence behavior shared by both methods.

### Q-Learning and Deep Q-Networks (DQN)

**Tabular Q-Learning**
- Describe the structure of a Q-table and explain how Q-learning operates without a model of the environment.
- Explain the $\epsilon$-greedy action selection mechanism and the trade-off it manages.
- State the tabular Q-learning update rule, identifying the bootstrapped target and the temporal-difference (TD) error.
- Explain the structural limitation that makes tabular Q-learning intractable for high-dimensional or continuous state spaces.

**Deep Q-Networks (DQN) Architecture**
- Describe how a Deep Q-Network replaces a Q-table, detailing the function of its input, hidden, and output layers and how it enables generalization and single-pass action scoring.
- State how DQN training parallels supervised regression.

**Stabilizing DQN Training: Experience Replay and Target Networks**
- Diagnose the two distinct sources of instability that cause naive neural Q-learning to oscillate or diverge.
- Define an experience replay buffer, explain its data structure and sampling procedure, and state two benefits it provides.
- Define a target network, explain how and when its weights are updated, and explain how it stabilizes Bellman target regression.

## 11.3 Policy-Based and Actor-Critic Methods

### Policy Gradient Methods

**Direct Policy Optimization**
- Contrast direct policy optimization with value-based methods, stating the objective $J(\theta)$, the optimization procedure, and the core intuitive rule guiding updates.

**The REINFORCE Algorithm (Monte Carlo Policy Gradient)**
- Describe the Monte Carlo design of REINFORCE and list three properties resulting from using full episodes.
- State the REINFORCE parameter update rule and interpret each of its three multiplicative components.
- Outline the four-step operational loop of REINFORCE and state the optimality guarantee (local vs. global) of gradient ascent on $J(\theta)$.

**Variance Reduction: Causality Constraints, Baselines, and the Advantage Function**
- Explain why unbiased Monte Carlo gradient estimates still hinder learning in REINFORCE.
- Identify the causality violation in full-episode returns and state the modification used to resolve it.
- Define the advantage function $A(s, a)$, explain how subtracting a state-value baseline transforms the gradient signal, and state its effect on bias and variance.

### Actor-Critic Methods, A2C, and PPO

**Limitations of Vanilla Policy Gradients**
- Identify the compounding weaknesses of vanilla policy gradients and explain how introducing a learned value function addresses them.

**The Actor–Critic Architecture**
- Define the respective responsibilities of the Actor and the Critic, and trace the joint feedback loop connecting them with the environment.

**Advantage Actor-Critic (A2C)**
- Explain the two core algorithmic improvements A2C introduces over vanilla policy gradients.
- Describe the parallel worker and synchronization architecture of A2C and explain its effect on gradient stability.

**Proximal Policy Optimization (PPO)**
- Define the policy probability ratio $r_t(\theta)$ and state the PPO clipped surrogate objective.
- Explain how clipping constrains policy updates and why this mechanism simultaneously improves sample efficiency over A2C.
- Compare REINFORCE, A2C, and PPO across return estimation, bootstrapping, sample efficiency/data reuse, and stabilization mechanisms.

## 11.4 Applications of Reinforcement Learning

**The Universal RL Cycle Across Domains**
- Map the four core RL components (agent, environment, reward, policy) across game playing, robotics, and large language models.

**Gaming vs. Robotics: Contrasting Reward Structures**
- Compare game playing and robotics in terms of reward structure, simulation/failure cost, and the primary engineering bottleneck.

**Post-Training and Reasoning in Large Language Models**
- Contrast what supervised fine-tuning teaches versus what reinforcement learning teaches in LLM post-training.
- Explain the role of RL in frontier chain-of-thought reasoning models (such as DeepSeek-R1) and identify the condition required for verifiable-outcome RL.

**Bridging Capability and Alignment: Human Feedback vs. Automated Verifiers**
- Explain why subjective qualities motivate RLHF, trace the indirect chain from human rankings to an aligned model, and identify the emerging shift toward automated verifiers (including named modern methods).

## 11.5 Reinforcement Learning through Human Feedback (RLHF)

**Why RLHF Is Needed: The Alignment Problem**
- Explain why pre-trained language models require alignment beyond next-token prediction and why desired human qualities cannot simply be added directly to a closed-form loss function.
- State the guiding philosophy of RLHF and map out its three sequential stages.

**Stage 1: Supervised Fine-Tuning (SFT)**
- Describe the training data and behavioral goals of Stage 1 SFT.
- Explain why SFT alone is insufficient for full alignment and how it relates to subsequent preference-based stages.

**Stage 2: Reward Modeling and the Bradley–Terry Model**
- Trace the Stage 2 workflow from prompt generation through human evaluation to reward model training.
- Explain why pairwise rankings are preferred over absolute numerical scores when collecting human feedback.
- State the role of the Bradley–Terry model in converting pairwise comparisons into a scalar reward signal and explain how the trained reward model enables scalable optimization.

**Stage 3: Policy Optimization with PPO and KL-Divergence Penalty**
- Map the LLM into the RL formalism for Stage 3, identifying the policy, actions, and reward source.
- Explain the danger of optimizing purely against a learned reward model and describe how the KL-divergence penalty mitigates it.
- Summarize the four interacting components of Stage 3 (policy, reward model, KL penalty, and PPO update).

## 11.6 Experiential Learning: Implementing Deep Q-Networks (DQN) on CartPole-v1

**CartPole-v1 DQN Implementation Specification**
- **Example: CartPole-v1 Deep Q-Network Implementation Task** — Implement and evaluate a complete PyTorch Deep Q-Network agent on Gymnasium's `CartPole-v1` environment satisfying four engineering objectives: (1) Construct a `ReplayBuffer` class using a fixed-capacity cyclic queue to store and randomly sample state transitions; (2) Build a Multi-Layer Perceptron `QNetwork` mapping continuous 4-dimensional environment states to 2 discrete action Q-values; (3) Implement a `DQNAgent` and training loop incorporating $\epsilon$-greedy exploration, periodic Target Network synchronization, and bootstrapped Temporal Difference (TD) target computation with Smooth L1 (Huber) loss; (4) Train and evaluate the agent over $250$ episodes on `CartPole-v1`, logging $25$-episode rolling averages and visualizing episode rewards plus a $10$-episode moving average against the maximum benchmark score of $500$.

**Architecture, Updates, and Empirical Observations**
- Describe the data structure, stored transition tuple, and tensor dtype choices in `ReplayBuffer`, explaining how it avoids sampling bottlenecks.
- Specify the MLP architecture of `QNetwork` for `CartPole-v1` and justify the choice of activation functions across its layers.
- Write out the batched TD target equation with terminal masking as implemented in `DQNAgent.train_step` and explain the roles of `.gather(...)` and `torch.no_grad()`.
- Analyze the practical training-stability impact of each engineering choice in the notebook: target network synchronization interval, loss function selection, and exploration schedule decay.
- Describe the empirical learning progression observed across the `CartPole-v1` training run and explain how the visualization separates episode-to-episode variance from the underlying trend.
