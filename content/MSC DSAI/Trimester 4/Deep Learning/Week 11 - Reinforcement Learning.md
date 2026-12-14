Up through Week 10, every neural network we built—from supervised classifiers and attention-powered Transformers (Weeks 1–7) to VAEs, GANs, and Diffusion Models (Weeks 8–10)—learned from a **static dataset** prepared in advance. Whether we predicted class labels or modeled data distributions, the training examples sat passively on disk, completely unaffected by whatever the model output. **Week 11** breaks out of static datasets entirely and enters **Reinforcement Learning (RL)**: a paradigm where an agent acts sequentially inside a dynamic environment, changes the very future situations it will face, and discovers optimal behavior through trial, error, and delayed scalar rewards.

Our journey across Week 11 follows a tightly connected arc. We begin by formalizing sequential decision-making as a **Markov Decision Process (MDP)** (`11.1`), then learn to price long-term outcomes with **Value Functions, Bellman Equations, Tabular Q-Learning, and Deep Q-Networks (DQN)** (`11.2`). When discrete action lookup hits its ceiling, we pivot to optimizing behavior directly via **Policy Gradients (REINFORCE), Actor–Critic architectures, A2C, and PPO** (`11.3`), survey how this single feedback loop powers games, robotics, and reasoning models (`11.4`), and circle straight back to **Week 6's Large Language Models** to unpack how **Reinforcement Learning from Human Feedback (RLHF)** aligns frontier chatbots with human preferences (`11.5`). Finally, we put the math to work on our own PyTorch workbench by coding and training a full **DQN** agent on `CartPole-v1` (`11.6`).

# 11.1 Introduction to Reinforcement Learning and Markov Decision Processes

## Introduction to Reinforcement Learning

Whereas supervised and generative models focus on **prediction**—describing a curated dataset, generating samples from it, or assigning labels to it—**Reinforcement Learning (RL)** shifts the entire objective to **sequential decision making**. Instead of learning from a fixed table of input–output pairs, RL asks a fundamentally different question: *how does an agent learn to act well in a world that answers back?*

At its heart, reinforcement learning is learning by **trial and error**. Actions that lead to positive outcomes (reward) become more likely in similar future situations, while actions that lead to negative outcomes (punishment) become less likely. Remarkably, this single feedback principle is rich enough to produce superhuman board-game play, agile robotic control, and aligned conversational AI. Every method across this entire module—Markov Decision Processes, value functions, Bellman equations, Q-learning, Deep Q-Networks, policy gradients, actor–critic algorithms, and RLHF—rests on five foundational concepts: **agent**, **environment**, **state**, **action**, and **reward**.

### The Agent–Environment Interaction Loop

Imagine dropping a learner into an interactive world with no teacher standing over its shoulder. Unlike supervised learning, no supervisor ever hands the agent a label saying *"you should have pressed left."* Instead, the agent must discover good behavior solely from the **consequences** of its own choices—balancing **exploration** (trying unfamiliar actions to learn how the world works) against **exploitation** (reusing actions that already seem to pay off).

> [!abstract] Definition: Agent–Environment Interaction Loop
> At each discrete time step $t = 0, 1, 2, \dots$:
> 1. The **agent** (the learner and decision maker) perceives the current **state** $s_t$ (or partial **observation** $o_t$) and selects an **action** $a_t$.
> 2. The **environment** (everything external to the agent's direct control) receives $a_t$ and transitions in response, returning two signals: a scalar **reward** $r_t$ evaluating how good that step was, and the **next state** $s_{t+1}$ describing the new situation.
> 3. The agent uses this feedback to update its decision-making behavior, and the cycle repeats continuously.

> [!figure] Figure Placeholder: Figure 11.1 - Clockwise agent–environment interaction loop showing action $a_t$ leaving the agent into the environment and reward $r_t$ together with next state $s_{t+1}$ returning across the agent–environment boundary.

Every turn of this clockwise loop gives the agent a fresh piece of experience—a transition $(s_t, a_t, r_t, s_{t+1})$—that tells it slightly more about what works and what fails in its world. A full sequence of such interactions from start to finish (such as a single game of chess or a single run of a pole-balancing task) is called an **episode** (or **trajectory**).

A subtle but crucial design step is drawing the **agent–environment boundary**. Notice that this boundary is a *modeling decision*, not necessarily a physical boundary around a robot's metal chassis. The rule for drawing it is crisp and universal: **everything outside the agent's direct control belongs to the environment**. That encompasses not only the physics of the world and the rules of the task, but also sensor noise, motor wear, and any other actors sharing the world—such as an opponent in a board game or other vehicles on a highway. Furthermore, the environment does not merely react passively to the agent; it can evolve on its own even when the agent chooses to do nothing.

Exactly two communication channels cross this boundary: **actions** flowing out from the agent, and **state (or observation) plus reward** flowing back from the environment. Whenever you design an RL system, specifying this boundary is the very first step because it fixes what the agent is allowed to decide versus what it must simply cope with.

### State vs. Observation

Before going further, let us flag an important **overloaded term** from earlier in the course. Back in **Week 4 (RNNs and LSTMs)**, the word *state* referred to a neural network's internal **hidden state** $h_t$—a learned memory vector carried inside the recurrent layer. In Reinforcement Learning, **state** $s_t$ means something quite different: it is the **external configuration of the environment itself** at time step $t$ (such as the positions of all pieces on a board or a cart's position and velocity).

Moreover, does an agent always see the entire truth about that environment state? Usually not, and confusing what *is* true in the world with what the agent actually *perceives* causes serious confusion both in designing systems and in reading RL literature.

> [!abstract] Definition: State ($s$) vs. Observation ($o$)
> - A **state** $s$ is the complete, true description of the world at a given moment, with nothing hidden (**fully observable**).
> - An **observation** $o$ is a partial, filtered, or noisy view of that underlying state (**partially observable**).

Think of the contrast between a chess player and a camera-equipped robot. On a **chess board**, the exact position of every single piece is visible to both players—the state $s$ is fully observable, so the agent's observation equals the true state ($o_t = s_t$). By contrast, a **robot navigating through a camera feed** receives only an observation $o_t$: obstacles may sit outside the camera frame, shadows may obscure fine details, and anything behind the lens is invisible even though it still exists in the physical world. On a partially observable board, only the squares inside the agent's field of view (its camera cone) reach the agent, while the rest of the board remains hidden.

> [!figure] Figure Placeholder: Figure 11.2 - Comparison of a fully observable board (complete state $s$ visible) versus a partially observable board (only squares within a camera cone reach the agent as observation $o$, with remaining squares hidden).

When an agent receives observations $o_t$ rather than full states $s_t$ (a setting formalized as a **Partially Observable MDP**, or **POMDP**), it cannot make optimal decisions from the single current snapshot alone. Instead, it must infer the hidden context—often by stacking recent frames or maintaining an internal memory (which is precisely where a recurrent hidden state $h_t$ from Week 4 can re-enter the picture!). That extra memory and inference burden makes partially observable learning problems considerably harder than fully observable ones.

### Action Spaces and Policies

Whatever the agent is capable of doing constitutes an **action** $a$, and the set of all legal actions defines its **action space** (its degrees of freedom). Action spaces fall into two broad categories:

| Action Space Type | Mathematical Form | Concrete Examples | Algorithmic Implication |
| :--- | :--- | :--- | :--- |
| **Discrete** | Finite set of named choices | *Left, right, jump, fire* in video games or grid navigation | Agent selects one option from a finite menu |
| **Continuous** | Real-valued vectors within bounded ranges | Joint torques sent to a robotic arm | Infinite possibilities; agent outputs continuous quantities rather than menu choices |

Why does this distinction matter so deeply? Because the algorithms that excel at picking the highest-scoring button from a four-item menu (such as tabular Q-learning or standard DQN in Section 11.2) cannot easily take a maximum over infinitely many real-valued torque vectors—a limitation that will motivate direct policy methods in Section 11.3.

Despite this split in action representation, both discrete and continuous settings revolve around the exact same central decision maker: the **policy**.

> [!abstract] Definition: Policy ($\pi$)
> A **policy** $\pi$ is the agent's decision rule (its behavioral strategy). In the stochastic case, $\pi(a \mid s)$ maps the current state $s$ (or observation $o$) to a conditional probability distribution over available actions $a$—where the vertical bar $\mid$ reads *"given that the agent is currently in state $s$."* In the deterministic case, $\pi(s)$ maps state $s$ directly to a single chosen action.

For instance, in a four-action game (*left, right, jump, fire*), a stochastic policy might assign $\pi(\text{right} \mid s) = 0.70$, $\pi(\text{jump} \mid s) = 0.20$, $\pi(\text{left} \mid s) = 0.08$, and $\pi(\text{fire} \mid s) = 0.02$ given what is currently on screen. Hold onto this core principle throughout the week: **the policy is the object the agent is actually trying to learn**—every other piece of machinery in reinforcement learning (value functions, Bellman backups, replay buffers, critics) exists solely to help us find a better policy.

### Reward vs. Return

One of the easiest ways to misread RL equations is to treat **reward** and **return** as synonyms. They are closely related, yet they live on completely different time scales—and the gap between them is the exact reason RL demands long-horizon planning and triggers the **credit assignment problem** (figuring out *which* earlier action deserves credit or blame when a decisive reward arrives many steps later).

> [!abstract] Definition: Reward ($r_t$) vs. Return ($G_t$)
> - The **reward** $r_t$ is a single scalar feedback signal returned by the environment at time step $t$, measuring how good or bad that *immediate* single transition was.
> - The **return** $G_t$ is the cumulative, discounted sum of all future rewards collected from time step $t$ onward. **Return—not immediate reward—is what the agent truly optimizes.**

Why can an agent not simply chase the highest immediate reward $r_t$ at every step? Consider a classic strategic trade-off on the chessboard.

> [!example] Example: Immediate Reward vs. Long-Run Return in Chess
> Suppose a chess-playing agent faces a tactical position where sacrificing a valuable piece immediately incurs a negative step reward $r_t < 0$, yet forces a checkmate sequence several moves later that yields a large positive terminal reward. Compare how an agent optimizing immediate reward $r_t$ behaves versus an agent optimizing cumulative return $G_t$.

**Solution:**
An agent that maximizes only the immediate reward $r_t$ behaves myopically: it rejects any move carrying a negative short-term reward, clings to its piece on turn $t$, misses the forced checkmate combination, and ultimately loses the game. Conversely, an RL agent optimizing the cumulative return $G_t$ evaluates the entire trajectory of consequences flowing from turn $t$ onward. It willingly absorbs the negative immediate reward of sacrificing the piece because the discounted sum of subsequent rewards—culminating in the large terminal reward for checkmate—produces a substantially higher total return $G_t$. This exact tension between short-term pain and long-term gain is why reinforcement learning requires mathematical tools (value functions and Bellman equations) that price future outcomes before they arrive. $\blacksquare$

## Markov Decision Processes (MDPs)

Having established the intuitive vocabulary of RL—agent, environment, state, observation, action, policy, reward, and return—we need a rigorous mathematical framework that ties them together cleanly so algorithms can reason about future consequences. That universal mathematical home is the **Markov Decision Process (MDP)**. Almost every algorithm in reinforcement learning assumes that the sequential decision problem—whether it is a robot crossing a room, an automated trading system, a game of chess, or even a language model generating tokens—has been formulated as an MDP.

### Formal MDP Formulation

> [!abstract] Definition: Markov Decision Process (MDP)
> A **Markov Decision Process** is formally specified by the tuple $(S, A, T, R)$ (paired with a discount factor $\gamma \in [0, 1]$):
> - $S$: The **state space**—the set of all possible situations $s$ the environment can occupy.
> - $A$: The **action space**—the set of all actions $a$ available to the agent.
> - $T$: The **transition function** $T(s, a, s')$ (often written $P(s' \mid s, a)$ in probability-focused texts), giving the probability of landing in successor state $s'$ after taking action $a$ in state $s$. It encapsulates the stochastic dynamics of the world.
> - $R$: The **reward function**, mapping transitions (e.g., $R(s, a)$ or $R(s, a, s')$) to the scalar feedback signal $r$ earned by the agent.

Together, these four components—plus the discount factor $\gamma$—formalize the entire agent–environment interaction loop from Figure 11.1. Casting a real-world task into this tuple is the entry ticket for every planning and learning algorithm that follows.

### The Markov Property

What makes reasoning about arbitrarily long sequences of interactions mathematically and computationally tractable? The answer is a powerful memorylessness assumption known as the **Markov property**—a concept you already met in **Week 10 (Diffusion Models)**, where each noisy image $x_t$ in the forward diffusion chain depended *only* on the immediately preceding step $x_{t-1}$ and not on $x_0, \dots, x_{t-2}$. An MDP takes that exact Markov chain structure and adds two new ingredients at every step: an agent's **action** $A_t$ steering the transition and a scalar **reward** $R_t$ scoring it.

> [!abstract] Definition: The Markov Property
> A system satisfies the **Markov property** if the probability distribution over the next state $S_{t+1}$ depends *only* on the current state $S_t$ and current action $A_t$, and is conditionally independent of the entire history of earlier states and actions:
> $$
> P(S_{t+1} = s' \mid S_t = s, A_t = a) = P(S_{t+1} = s' \mid S_0, A_0, \dots, S_t = s, A_t = a)
> $$
> Here, uppercase letters ($S_t, A_t, S_{t+1}$) denote random variables representing the state and action at each time step, while lowercase letters ($s, a, s'$) denote their specific realized values.

In plain English, *"the future depends only on the present, not on how you got here."* Because the current state $s_t$ already packs inside it every relevant fact from the past, the agent does not need to drag along a growing transcript of its earlier trajectory. Three major consequences follow from this assumption:

1. **Computational Simplicity:** No trajectory history needs to be stored or processed at decision time.
2. **Tractable Planning:** Even in large, complex environments, each state can be reasoned about locally on its own rather than across exponentially many possible histories.
3. **State Design Responsibility:** The Markov property places an explicit burden on the system designer—the state representation $s_t$ must be rich enough to hold all decision-relevant context.

> [!warning] Practical Pitfall: Violating the Markov Property
> If an important variable (such as a robot's current velocity or an opponent's recent move) is omitted from the state definition, the Markov property breaks down in practice—two identical-looking snapshots can evolve in completely different ways. When that happens, it is usually a bug in **state design** rather than a flaw in the RL algorithm itself. For example, a single frozen screenshot of a bouncing ball cannot tell you which way the ball is moving, so you must include velocity (or stack consecutive frames) in $s_t$ to restore the Markov property.

### Stochastic Transitions

In classical deterministic planning, an action has a single guaranteed effect: push the door, and the door opens. Markov Decision Processes drop that brittle assumption and embrace **stochastic transitions**. Taking the exact same action $a$ from the exact same state $s$ can land the agent in different successor states $s'$ on different occasions, governed by the transition probabilities $T(s, a, s')$ (where $\sum_{s' \in S} T(s, a, s') = 1$ for every valid state–action pair $(s, a)$).

> [!figure] Figure Placeholder: Figure 11.3 - Stochastic transition fan showing a single state–action pair $(s, a)$ branching into multiple possible successor states $s'$, each weighted by its transition probability $T(s, a, s')$.

This nondeterminism is not mere mathematical ornament; it captures genuine real-world uncertainty. A robot's wheels might slip on a smooth floor, a stock order might only partially fill, and a game opponent might act unpredictably. Because outcomes are probabilistic, an agent cannot simply memorize an open-loop script—a rigid pre-planned list of moves like *"forward, forward, right"*—and hope everything goes according to plan. Instead, it must learn a reactive **policy** that checks whichever state $s'$ actually materialized and responds appropriately from there.

### Discounted Return and the Discount Factor ($\gamma$)

Now let us write down the return $G_t$ mathematically. Some RL tasks are **episodic**—they break naturally into finite episodes ending at a terminal step $T$ (like a chess match or a single attempt at balancing a pole)—while others are **continuing** tasks that run indefinitely without ever resetting (like regulating a data center's cooling system). To handle both cleanly and model a preference for receiving rewards sooner rather than later, we weight future rewards using a **discount factor** $\gamma \in [0, 1]$.

> [!abstract] Definition: Discounted Return ($G_t$)
> Starting from time step $t$, the **discounted return** $G_t$ is the weighted sum of all future rewards collected after step $t$:
> $$
> G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}
> $$
> where $r_{t+k+1}$ is the scalar reward received $k+1$ steps after time $t$, and $\gamma \in [0, 1]$ is the **discount factor** governing how strongly the agent values future rewards relative to immediate ones. (In an episodic task ending at step $T$, rewards after termination are simply $0$, truncating the sum naturally; in a continuing task, choosing $\gamma < 1$ also guarantees that the infinite sum converges to a finite number whenever single-step rewards are bounded.)

Every step further into the future multiplies that step's reward by another factor of $\gamma$. To feel how sharply this single scalar knob reshapes an agent's personality, suppose an agent can earn a delayed bonus of $+10$ four steps from now ($k = 3$, weighting factor $\gamma^3$):

- **Myopic behavior ($\gamma \to 0$, e.g., $\gamma = 0.25$):** Future weights $\gamma^k$ collapse almost immediately to zero—by $k = 3$, $\gamma^3 = 0.25^3 \approx 0.0156$, shrinking a $+10$ reward down to just $0.156$ in today's eyes! The agent prioritizes immediate gratification and acts greedily and short-sightedly.
- **Far-sighted behavior ($\gamma \to 1$, e.g., $\gamma = 0.95$):** Future weights stay nearly flat across many steps—by $k = 3$, $\gamma^3 = 0.95^3 \approx 0.857$, preserving $8.57$ of that $+10$ reward! Distant rewards count almost as heavily as immediate ones, encouraging the agent to plan deeply and even accept temporary sacrifices for long-run gains.

> [!figure] Figure Placeholder: Figure 11.4 - Illustrative comparison of exponential discount weights $\gamma^k$ over future steps for a myopic agent ($\gamma = 0.25$, rapid collapse) versus a far-sighted agent ($\gamma = 0.95$, slow decay).

In practice, $\gamma$ is one of the most consequential modeling choices in any RL system: adjusting $\gamma$ does not merely rescale the return numbers—it fundamentally changes which policy counts as optimal.

### Policies, Optimal Policies, and Planning vs. Reflex Agents

Because an MDP defines a policy over *every* state $s \in S$, a policy $\pi$ is a far stronger object than a linear plan—it holds a ready-made contingency for every situation the stochastic world might throw at the agent. Policies come in three key varieties:

1. **Deterministic Policy ($a = \pi(s)$):** Specifies one fixed action for every state $s \in S$.
2. **Stochastic Policy ($\pi(a \mid s)$):** Specifies a probability distribution over actions in state $s$. Stochasticity is vital both for **exploration** during learning and for competitive games (such as poker or rock–paper–scissors) where being predictable is an exploitable weakness.
3. **Optimal Policy ($\pi^*$):** A policy that maximizes the total expected discounted return across **all states simultaneously**—no alternative policy can achieve a higher expected return starting from *any* state $s \in S$.

> [!note] Reflex Agents vs. Planning Agents
> A pure **reflex agent** reacts instantaneously based on the current state with zero lookahead. A **planning agent** solves the MDP offline to compute $\pi^*$, and at runtime simply executes that policy. This delivers the ultimate practical prize of solving an MDP: all the heavy deliberation happens once during planning or learning, while runtime execution runs at the speed of a direct lookup—combining reflex speed with deliberate long-term intelligence.

> [!summary] Key Takeaways from Section 11.1
> - RL operates in a closed trial-and-error loop: the agent observes, acts, receives reward and next state, updates its policy, and repeats.
> - The agent–environment boundary separates what the agent controls directly from everything else in the world.
> - State $s$ is the complete truth about the world, whereas observation $o$ is the agent's partial view; action spaces are either discrete (finite menus) or continuous (bounded real vectors).
> - MDPs formalize sequential decision making as $(S, A, T, R)$ under the Markov property, with stochastic transitions $T(s, a, s')$ and discount factor $\gamma$ balancing short-term vs. long-term return $G_t$ in pursuit of an optimal policy $\pi^*$.

We now have a crisp mathematical model of the world and a precise definition of long-term success ($G_t$). The immediate next question is practical: *how can an agent actually score how promising a state or action is right now, without waiting until the end of time to see what happens?* That brings us directly to value functions and the Bellman equation in Section 11.2.

---

# 11.2 Value-Based Reinforcement Learning Methods

## Value Functions and the Bellman Equation

Once a sequential decision problem is cast as an MDP, the immediate challenge is clear: *how do we put a number on how good a situation—or a choice within that situation—actually is before the episode ends?* **Value functions** answer exactly that question, turning strategic foresight into concrete numbers that an agent can compare at every step.

### State-Value and Action-Value Functions

Before introducing the symbols $V$ and $Q$, let us flag another heavily **overloaded term** across Deep Learning. In **Week 5 (Attention & Transformers)**, $V$ stood for the projected **Value** matrix retrieved by query–key attention weights; in **Week 9 (GANs)**, $V(D, G)$ denoted the two-player minimax **Value function** of a zero-sum game. Here in Reinforcement Learning, **value** means something specific and distinct: the **expected cumulative discounted future return** starting from a given state (or state–action pair).

Notice how this completes a three-step hierarchy that you should keep razor-sharp in your mind:
1. **Reward ($r_t$):** One immediate scalar step signal handed out by the environment.
2. **Return ($G_t$):** The discounted sum of future rewards along *one realized trajectory* starting after step $t$.
3. **Value ($V^\pi(s)$ or $Q^\pi(s, a)$):** The *expected* (average) return over all possible stochastic futures when following policy $\pi$.

Value-based RL relies on two complementary value functions—one scoring states and one scoring individual state–action choices.

> [!abstract] Definition: State-Value Function $V^\pi(s)$ and Action-Value Function $Q^\pi(s, a)$
> - The **state-value function** $V^\pi(s)$ (often written $V(s)$ when policy $\pi$ is clear from context) is the expected cumulative discounted return starting from state $s$ and following policy $\pi$ thereafter:
>   $$
>   V^\pi(s) = \mathbb{E}_\pi \left[ G_t \mid S_t = s \right]
>   $$
>   Here, the expectation $\mathbb{E}_\pi[\cdot]$ averages over both the randomness in the policy's action choices and the environment's stochastic transitions $T$, conditioned on being in state $S_t = s$. It answers: *"How good is it to be here?"*
> - The **action-value function** $Q^\pi(s, a)$ (often called the **Q-value** and written $Q(s, a)$) is the expected cumulative discounted return achieved by first taking a specific action $a$ in state $s$ and following policy $\pi$ thereafter:
>   $$
>   Q^\pi(s, a) = \mathbb{E}_\pi \left[ G_t \mid S_t = s, A_t = a \right]
>   $$
>   It answers: *"How good is it to do this specific action here?"*

Look closely at the practical difference between the two functions: $V^\pi(s)$ attaches a single scalar score to each state $s$, whereas $Q^\pi(s, a)$ assigns an individual quality score to *every* action $a$ available in that state. That per-action breakdown makes $Q(s, a)$ directly usable for **control** (choosing actions): without knowing the environment's transition model $T(s, a, s')$ to predict where each action lands, an agent knowing $V(s)$ alone would not know which action reaches the best next state, whereas an agent knowing $Q(s, a)$ can simply compare the Q-values of all available actions in state $s$ and pick the highest one. Shifting from short-term greed ($r_t$) to long-term expected value ($V$ and $Q$) is the foundational insight of value-based reinforcement learning.

### The Bellman Equation and Backup Diagrams

How can we actually compute $V(s)$ without simulating infinitely many future trajectories? The answer lies in a recursive identity buried right inside the definition of the discounted return $G_t$ from Section 11.1:

$$
G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = r_{t+1} + \gamma \left( r_{t+2} + \gamma r_{t+3} + \dots \right) = r_{t+1} + \gamma G_{t+1}
$$

Factoring out $\gamma$ splits the entire infinite future into just two pieces: *what happens on the very next step*, plus *$\gamma$ times the return from the successor state onward*. Taking expectations on both sides yields the **Bellman equation**—the mathematical center of gravity of reinforcement learning—whose entire insight fits into one sentence: *the value of a state today equals the expected immediate reward plus the discounted value of the next state.*

> [!theorem] Bellman Expectation Equation
> For a given policy $\pi$, the value of state $s$ decomposes recursively into the expected immediate reward $R$ plus the discounted value of the successor state $s'$:
> $$
> V(s) = \mathbb{E}\left[ R + \gamma V(s') \right]
> $$
> where $R$ denotes the immediate step reward, $s'$ is the resulting next state drawn from the transition dynamics under policy $\pi$, and $\gamma \in [0, 1]$ is the discount factor balancing immediate reward against future value.

To make this recursion concrete, imagine a tiny 1-step calculation: suppose in state $s$, our policy earns an immediate reward of $r = 1$ and transitions with certainty to a successor state $s'$ whose current value estimate is $V(s') = 10$, with discount factor $\gamma = 0.9$. Then the Bellman equation immediately prices state $s$ at $1 + 0.9 \times 10 = 10$—without needing to roll out a single step beyond $s'$.

What makes this equation so powerful is **self-consistency**. The exact same local relationship holds again at $s'$, and at the state after $s'$, linking values across the entire state space into a coupled system of equations. Instead of simulating entire futures from scratch, an algorithm can iteratively sweep over states and refine each estimate from its immediate local neighbors—which is precisely what unlocks **dynamic programming**.

To visualize this recursive sweep, RL relies on a canonical sketch called the **Bellman backup diagram**.

> [!figure] Figure Placeholder: Figure 11.5 - Bellman backup diagram: read top-down from current state $s$ through available actions $a$ to stochastic successor states $s'$; read bottom-up along the backup arrow as value estimates from $s'$ propagate backward to update $V(s)$.

Read the backup diagram in two directions:
1. **Top-down (structure):** At the top sits the current state $s$; branching downward from $s$ are the available actions $a$; branching downward from each action are the stochastic successor states $s'$ the environment might produce according to $T(s, a, s')$.
2. **Bottom-up (backup):** A single **Bellman backup** propagates value estimates *backward* from the future successor states $s'$—weighted by transition and policy probabilities—to refine the value estimate at $s$.

Nothing is simulated forward in time; value flows backward through the MDP graph one step per sweep. Repeating these local sweeps across the entire state space steadily builds an accurate map of every state's true long-term worth.

### Optimal Policies and Optimal Value Functions

Evaluating a *fixed* policy $\pi$ via $V^\pi(s)$ is only half the job—ultimately we want to find the *best* policy. Among all possible policies, we seek an **optimal policy** $\pi^*$ that maximizes expected cumulative return from *every* state simultaneously—not merely on average over some starting distribution, meaning no alternative policy can beat it anywhere in the state space. Paired with $\pi^*$ are the **optimal state-value function** $V^*(s) = \max_\pi V^\pi(s)$ and **optimal action-value function** $Q^*(s, a) = \max_\pi Q^\pi(s, a)$, representing the highest achievable expected return starting from state $s$ (or pair $(s, a)$) across all legal policies. Rather than averaging over a fixed policy's action probabilities, the optimal values obey the **Bellman optimality principle**: the optimal value of a state equals the *maximum* over all candidate actions $a \in A$ of the expected immediate reward plus discounted optimal successor value.

Here is the key payoff: once $V^*(s)$ (or $Q^*(s, a)$) is known, acting optimally becomes effortless. At every step, the agent performs a simple **one-step greedy lookahead**—checking which action yields the highest immediate reward plus discounted optimal successor value (or simply taking $\arg\max_a Q^*(s, a)$), and executing it. No deep tree search and no rollout simulation are needed at execution time. Therefore, the real computational challenge is not *acting* once values are known, but *computing* $V^*(s)$ or $Q^*(s, a)$ in the first place—resolving the fundamental tension between immediate reward and long-term potential.

### Dynamic Programming: Value Iteration and Policy Iteration

When a complete, exact model of the environment (both the transition probabilities $T$ and reward function $R$) is known upfront—a regime called **model-based** planning—**Dynamic Programming (DP)** turns the Bellman equations directly into iterative algorithms that sweep over all states until convergence. Two classical methods dominate this family:

1. **Value Iteration:** Repeatedly applies the **Bellman optimality update** directly to every state across the state space—updating each state's value to the maximum over actions of immediate reward plus discounted successor value—until $V(s)$ stabilizes and converges to $V^*(s)$.
2. **Policy Iteration:** Alternates systematically between two distinct phases until the policy stops changing:
   - **Policy Evaluation:** Compute the state-value function $V^\pi(s)$ for the current policy $\pi$ via Bellman expectation sweeps.
   - **Policy Improvement:** Construct a strictly better (or equally optimal) policy by acting greedily with respect to the updated value estimates.

Both algorithms exhibit the same characteristic convergence curve: early sweeps produce large leaps toward the optimal value function, followed by progressively smaller refinements until values stabilize below a stopping threshold.

> [!warning] The Model-Based Bottleneck
> Dynamic programming (both value iteration and policy iteration) requires a **complete, exact model** of the environment—knowing $T(s, a, s')$ and $R$ for every state and action—as well as sweeping exhaustively over the entire state space. In realistic domains where environment dynamics are unknown or states are far too numerous to enumerate, we must lift both requirements and learn directly from sampled experience.

## Q-Learning and Deep Q-Networks (DQN)

Dynamic programming gave us the exact Bellman blueprint, yet left us stuck behind a practical wall: in almost no real problem—from Atari video games to physical robots—do we possess an analytical formula for the transition probabilities $T(s, a, s')$. To break through the model-based bottleneck, we shift to **model-free** reinforcement learning, where the agent discovers optimal action values purely by interacting with the environment and learning from sampled transitions $(s, a, r, s')$.

### Tabular Q-Learning

**Q-learning** is the landmark model-free value-based algorithm. Instead of sweeping over known transition probabilities, a Q-learning agent learns the optimal action-value function $Q^*(s, a)$ directly from trial-and-error experience—and because it learns $Q(s, a)$ rather than $V(s)$, it never needs $T(s, a, s')$ to pick the best action.

In its classical **tabular** form, the agent stores its knowledge in a **Q-table**: a two-dimensional lookup grid with one row per discrete state $s \in S$ and one column per discrete action $a \in A$, where cell $(s, a)$ holds the current estimate $Q(s, a)$ of the optimal expected discounted return from taking action $a$ in state $s$.

Learning proceeds step by step inside the agent–environment loop through two coupled mechanisms:

1. **$\epsilon$-Greedy Action Selection (Exploration vs. Exploitation):** If the agent always picked the action with the highest current Q-value, it could lock into a mediocre early habit and never discover a hidden high-reward path. Conversely, acting purely at random throws away everything it has learned. An **$\epsilon$-greedy policy** (controlled by the exploration rate $\epsilon \in [0, 1]$) balances both:
   - With probability $1 - \epsilon$, **exploit** current knowledge by choosing the greedy action $\arg\max_a Q(s, a)$ (the action with the highest Q-value in state $s$).
   - With probability $\epsilon$, **explore** by choosing a random action uniformly from the action space $A$.
2. **Temporal-Difference (TD) Update Rule:** After executing action $a$ in state $s$, receiving immediate reward $r$, and arriving in successor state $s'$, the agent does *not* wait until the episode finishes to learn. Instead, it constructs a **TD target** directly from the Bellman optimality principle—$y = r + \gamma \max_{a'} Q(s', a')$—and nudges the current entry $Q(s, a)$ partway toward that target using the **Temporal-Difference (TD) error**:

> [!theorem] Tabular Q-Learning Update Rule
> $$
> Q(s, a) \leftarrow Q(s, a) + \alpha \underbrace{\left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]}_{\text{Temporal-Difference (TD) Error}}
> $$
> where:
> - $Q(s, a)$ is the agent's **old estimate** before observing the transition,
> - $r + \gamma \max_{a'} Q(s', a')$ is the **TD target**—the immediate reward $r$ plus the discounted best estimated Q-value available from the next state $s'$ across all possible next actions $a' \in A$,
> - the bracketed difference $\delta = r + \gamma \max_{a'} Q(s', a') - Q(s, a)$ is the **TD error** (measuring how much better or worse the transition turned out compared to our prior prediction),
> - $\alpha \in (0, 1]$ is the **learning rate** (step size) determining what fraction of that TD error we fold into our updated estimate, and
> - $\gamma \in [0, 1]$ is the **discount factor**.

Let us trace a single concrete step so the algebra clicks immediately. Suppose our Q-table currently predicts $Q(s, a) = 4.0$, with $\gamma = 0.9$ and $\alpha = 0.1$. We take action $a$, earn an immediate reward $r = 1.0$, and land in state $s'$ whose best available action currently has value $\max_{a'} Q(s', a') = 6.0$. The TD target is $1.0 + 0.9 \times 6.0 = 6.4$, producing a positive TD error of $6.4 - 4.0 = +2.4$—the outcome beat our expectation! Nudging our estimate by $\alpha = 0.1$ of that surprise updates $Q(s, a) \leftarrow 4.0 + 0.1 \times 2.4 = 4.24$.

Before moving to neural networks, notice two essential RL terms embedded inside this single equation—one of them an **overloaded term** from statistics:
- **Bootstrapping (RL vs. Statistics):** In statistics, *bootstrapping* means resampling a dataset with replacement to estimate confidence intervals. In **Temporal-Difference learning**, **bootstrapping** means **updating a value estimate using another learned value estimate**—specifically, plugging the network's or table's own guess $\max_{a'} Q(s', a')$ into the TD target rather than waiting for the true cumulative return $G_t$ at the end of the episode.
- **Off-Policy Learning:** Q-learning is strictly **off-policy**. Even though the agent *acts* using an exploratory $\epsilon$-greedy policy (the **behavior policy**), the update target uses $\max_{a'} Q(s', a')$—estimating the value of the purely greedy optimal policy (the **target policy**). In other words, the agent can explore recklessly and still learn the true optimal values $Q^*(s, a)$ from those transitions (a property that contrasts sharply with **on-policy** algorithms in Section 11.3, and one that will make replay buffers legally usable in DQN just below!).

Look at the beauty of this rule: no transition probabilities $T(s, a, s')$ appear anywhere! The agent updates its table directly from individual experienced transitions $(s, a, r, s')$.

Yet tabular Q-learning suffers from a fatal **structural limitation**: it scales only to small, discrete state and action spaces. Even a modest world with thousands of states demands a bulky table, and once states become continuous (like a robot's joint angles) or high-dimensional (such as raw pixel frames from an Atari screen), the number of distinct states explodes astronomically. Not only is storing a table physically impossible, but almost every screen configuration would be visited at most once, leaving a lookup table with zero ability to generalize across visually similar situations.

### Deep Q-Networks (DQN) Architecture

To break the tabular barrier, **Deep Q-Networks (DQN)** replace the lookup table with a deep neural network $Q(s, a; \theta)$ parameterized by learnable weights $\theta$. Rather than taking a single $(s, a)$ pair as input and running a separate forward pass for every candidate action, a DQN takes the state $s$ alone as input and outputs estimated Q-values for **all discrete actions simultaneously** in a single forward pass—making greedy $\arg\max_a Q(s, a; \theta)$ selection instantaneous.

| DQN Layer Stage | Role in Architecture | Functional Benefit |
| :--- | :--- | :--- |
| **Input Layer** | Receives raw pixel frames or a continuous state vector $s$ | Handles high-dimensional or continuous sensory inputs directly |
| **Hidden Layers** | Convolutional layers (for visual inputs) followed by fully connected layers | Extracts hierarchical features so similar states share representations and **generalize** |
| **Output Layer** | Outputs one scalar Q-value estimate per discrete action | Scores every action in a single forward pass for fast $\arg\max$ selection |

> [!figure] Figure Placeholder: Figure 11.6 - Deep Q-Network architecture showing a state input (raw pixels or state vector) passing through convolutional and fully connected hidden layers to emit one Q-value per discrete action simultaneously.

Structurally, training this network looks just like supervised regression from Weeks 1–3: gradient descent updates the weights $\theta$ to minimize the **Mean Squared Error (MSE)** (or Smooth L1 / Huber loss in practice, which behaves quadratically for small errors and linearly for large outliers) between the network's predicted Q-values $Q(s, a; \theta)$ and the Bellman target Q-values $y$.

### Stabilizing DQN Training: Experience Replay and Target Networks

In theory, plugging a neural network into Q-learning sounds effortless. In practice, naive neural Q-learning is notoriously unstable—often oscillating wildly or diverging to infinity. DQN (which famously achieved human-level performance across Atari games) tames this instability by diagnosing and fixing two distinct root causes: **correlated sequential data** and **moving regression targets**.

#### 1. Experience Replay Buffer

Supervised learning assumes training mini-batches consist of independent and identically distributed (i.i.d.) samples. Online reinforcement learning violates this assumption badly: consecutive transitions along a trajectory are heavily **temporally correlated** (neighboring video frames within a single second of gameplay are nearly identical). Updating the network sequentially on transitions as they stream in biases the gradients repeatedly toward the most recent few seconds of gameplay, overwriting what the network learned in earlier regions of the state space (**catastrophic forgetting**) and sparking oscillations or divergence.

> [!abstract] Definition: Experience Replay Buffer
> An **experience replay buffer** is a fixed-size circular queue (holding the most recent $N$ transitions) that stores experienced tuples $(s, a, r, s')$ (plus terminal status). During training, the agent draws **random mini-batches** uniformly from across the buffer rather than training sequentially on consecutive steps.

> [!figure] Figure Placeholder: Figure 11.7 - Fixed-capacity circular replay buffer storing historical transitions $(s, a, r, s')$, from which randomly shuffled mini-batches spanning diverse time steps are sampled for gradient descent.

Drawing random mini-batches out of chronological order yields two major advantages—and works cleanly precisely because Q-learning is **off-policy**, meaning historical transitions generated by older $\epsilon$-greedy policies remain valid training data for $Q^*$:
- **Decorrelation:** Transitions inside each mini-batch come from completely different episodes and moments in time, breaking temporal correlations and restoring the near-i.i.d. regime that stochastic gradient descent relies on.
- **Data Efficiency:** Every costly environment interaction can be replayed and learned from multiple times rather than discarded after a single gradient update.

#### 2. Target Networks

The second instability has an evocative nickname: **the network chases its own tail**. Look closely at the bootstrapped TD target $y = r + \gamma \max_{a'} Q(s', a'; \theta)$. If the *exact same* parameter vector $\theta$ produces both the prediction $Q(s, a; \theta)$ and the target $y$, then every single gradient step that moves $Q(s, a; \theta)$ closer to $y$ *also shifts $Q(s', a'; \theta)$ and moves the target $y$ itself*—often amplifying errors in a runaway feedback loop!

> [!abstract] Definition: Target Network
> A **target network** $Q(s, a; \theta^-)$ is a separate, periodically frozen copy of the online Q-network $Q(s, a; \theta)$ used exclusively to compute the Bellman targets:
> $$
> y = r + \gamma \max_{a'} Q(s', a'; \theta^-)
> $$
> Here, $\theta$ denotes the actively trained **online network** parameters, while $\theta^-$ denotes the frozen **target network** parameters. The weights $\theta^-$ are held fixed during gradient updates and periodically synchronized from the online network ($\theta^- \leftarrow \theta$) every $C$ updates (for example, every $1{,}000$ steps).

> [!figure] Figure Placeholder: Figure 11.8 - Dual-network DQN training flow: the online Q-network produces predictions $Q(s, a; \theta)$, the periodically frozen target network produces stationary targets $r + \gamma \max_{a'} Q(s', a'; \theta^-)$, and the loss between them updates only $\theta$.

Because $\theta^-$ remains frozen across $C$ updates, the regression target $y$ stays stationary long enough for gradient descent to settle, turning each window of updates into something much closer to ordinary supervised regression against fixed labels. Decoupling the target from immediate weight updates dramatically stabilizes training and suppresses divergence. Together—a deep neural function approximator, experience replay, and target networks—form the triad that launched modern Deep Reinforcement Learning.

> [!summary] Key Takeaways from Section 11.2
> - State-value $V(s)$ and action-value $Q(s, a)$ functions quantify expected long-term returns; the Bellman equation $V(s) = \mathbb{E}[R + \gamma V(s')]$ decomposes value recursively, enabling backward value propagation via backup diagrams.
> - Dynamic programming (Value Iteration and Policy Iteration) solves MDPs iteratively to find $V^*$ and $\pi^*$, but requires a full environment model.
> - Tabular Q-learning learns $Q(s, a)$ model-free and off-policy via $\epsilon$-greedy exploration and bootstrapped TD error updates, but cannot scale to large or continuous state spaces.
> - Deep Q-Networks replace the Q-table with a neural network $Q(s, a; \theta)$ and stabilize training using **experience replay** (breaking temporal correlations) and **target networks** $Q(s, a; \theta^-)$ (fixing moving regression targets).

DQN conquered high-dimensional state spaces like Atari pixels, yet one structural assumption still anchors every value-based method we have seen: taking $\arg\max_a Q(s, a; \theta)$ requires enumerating a finite menu of discrete actions—and always produces a deterministic choice. What happens when a robotic arm needs smooth continuous torques, or when a strategic game demands an inherently randomized policy? To solve both, Section 11.3 bypasses action-value maximization altogether and optimizes the policy directly.

---

# 11.3 Policy-Based and Actor-Critic Methods

## Policy Gradient Methods

Every algorithm we have built so far takes an indirect route: learn value functions first, and derive behavior afterward by taking greedy $\arg\max$ actions over those values. That indirect route works brilliantly for discrete menus like video-game buttons, yet hits two structural roadblocks:
- **Continuous action spaces:** When an agent outputs continuous vectors (like robotic joint torques), taking $\max_a Q(s, a; \theta)$ requires solving a continuous optimization problem inside every single time step!
- **Stochastic optimal policies:** A greedy $\arg\max$ is always deterministic, which cannot naturally represent situations where randomization is strategically optimal (such as bluffing in poker or playing rock–paper–scissors) or where small Q-value errors cause abrupt, brittle flips in behavior.

What if we cut out the value-function middleman and optimize the policy *directly*? That is the core philosophy of **policy gradient methods**.

### Direct Policy Optimization

In policy gradient methods, we explicitly parameterize the policy as a differentiable function $\pi_\theta(a \mid s)$—typically a neural network with weights $\theta$ that takes state $s$ and outputs a probability distribution over actions $a$ (for example, softmax probabilities for discrete actions, or the mean and standard deviation of a Gaussian distribution for continuous actions). Rather than estimating Q-values, we define a scalar performance objective $J(\theta)$ equal to the **expected cumulative return** obtained by running $\pi_\theta$ in the environment, and update $\theta$ directly via **gradient ascent** ($\theta \leftarrow \theta + \alpha \nabla_\theta J(\theta)$)—climbing *uphill* on the surface of expected return just as supervised learning descends a loss surface.

> [!figure] Figure Placeholder: Figure 11.9 - Illustrative expected return surface $J(\theta)$ showing policy parameter $\theta$ climbing uphill via gradient ascent updates toward higher-return policies.

Underneath all the calculus lies a crystal-clear intuition worth memorizing verbatim: **reinforce good actions, suppress bad ones**. Increase the probability of actions that lead to high returns, and decrease the probability of actions that lead to poor returns.

### The REINFORCE Algorithm (Monte Carlo Policy Gradient)

**REINFORCE** is the foundational policy gradient algorithm and the cleanest entry point into direct policy optimization. It is a **Monte Carlo** method—meaning it estimates expected returns empirically by rolling out complete episodes from start to finish and using the actual observed episode returns, rather than using a learned value estimate to bootstrap step by step.

Three defining properties flow directly from this Monte Carlo design:
1. **Unbiased Gradient Estimates:** Because returns are computed from genuine full trajectories without any function-approximation bias, the gradient estimate equals the true gradient $\nabla_\theta J(\theta)$ in expectation.
2. **Full-Episode Requirement:** The agent must wait until an entire episode terminates before making a single parameter update. This slows down wall-clock learning and prevents use in continuing (non-terminating) tasks.
3. **Zero Bootstrapping:** Returns are calculated end-to-end from actual experienced rewards rather than bootstrapped from a learned value estimate (in direct contrast to TD learning in Section 11.2).

Wait: how can we compute $\nabla_\theta J(\theta)$ when the expected return depends on the unknown environment transition probabilities $T(s, a, s')$, which we cannot differentiate through? The secret weapon is the **log-derivative trick** from elementary calculus: since $\nabla_\theta \log \pi_\theta(a \mid s) = \frac{\nabla_\theta \pi_\theta(a \mid s)}{\pi_\theta(a \mid s)}$, we can rewrite $\nabla_\theta \pi_\theta(a \mid s) = \pi_\theta(a \mid s)\,\nabla_\theta \log \pi_\theta(a \mid s)$. That factor of $\pi_\theta(a \mid s)$ pulls the derivative cleanly back inside an expectation over trajectories sampled from the policy itself—letting us estimate $\nabla_\theta J(\theta)$ purely from sampled rollouts, with *zero* need to know or differentiate the environment dynamics!

> [!theorem] REINFORCE Policy Gradient Update Rule
> For each time step $t$ of a sampled trajectory, the policy parameters $\theta$ are updated by gradient ascent:
> $$
> \Delta \theta = \alpha \, \nabla_\theta \log \pi_\theta(a_t \mid s_t) \, G_t
> $$
> where:
> - $\alpha > 0$ is the **learning rate** (step size),
> - $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ is the **score function**—the gradient vector in parameter space pointing in the exact direction that most steeply increases the log-probability of taking action $a_t$ in state $s_t$, and
> - $G_t$ is the observed **return** acting as a signed weight that scales (or reverses) the step—pushing well-rewarded actions up and poorly rewarded actions down.

Picture how this works geometrically on a single step: if taking action $a_t$ in state $s_t$ was followed by a large positive return $G_t = +50$, multiplying $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ by $+50$ pulls $\theta$ strongly uphill so $\pi_\theta(a_t \mid s_t)$ rises next time we visit $s_t$. If instead the action ended in disaster with $G_t = -20$, the negative sign flips the gradient vector completely around, pushing $\log \pi_\theta(a_t \mid s_t)$ *down* so the agent avoids that mistake in the future.

Putting the algorithm in motion gives a clean four-step iterative loop:
1. **Sample an episode** by executing the current policy $\pi_\theta$ until termination.
2. **Compute returns** associated with every time step in the episode.
3. **Weight each action's log-probability gradient** by the return that followed it.
4. **Update $\theta$** via gradient ascent so high-return actions become more probable and low-return actions become less probable, then repeat with the improved policy.

> [!warning] Local vs. Global Optimality
> Because the expected return objective $J(\theta)$ is generally non-convex, gradient ascent converges to a **locally optimal** policy rather than a guaranteed global optimum. Good parameter initialization and sustained exploration therefore remain essential.

### Variance Reduction: Causality Constraints, Baselines, and the Advantage Function

Being mathematically unbiased is not enough to make REINFORCE work smoothly in practice. Because every gradient estimate comes from a single sampled trajectory—and a long episode sums noisy rewards across dozens or hundreds of stochastic transitions—raw Monte Carlo returns fluctuate wildly from one episode to the next. This **high variance** injects severe noise into $\Delta \theta$: the exact same sensible move might look lucky in one rollout and unlucky in the next, slowing convergence to a crawl or derailing learning altogether. Two classic variance-reduction refinements tame this noise without introducing bias.

#### 1. Causality Constraint (Reward-to-Go)

If you weight action $a_t$ by the *entire* episode return $G_0$ (including rewards collected *before* time step $t$), you commit a **causality violation**. Action $a_t$ could not possibly have caused rewards earned prior to $t$; those past rewards carry zero credit-assignment signal about $a_t$ and inject pure random noise into the gradient.

The remedy is immediate: weight each action $a_t$ strictly by the **rewards that occur from step $t$ onward** (known as the **reward-to-go**):

$$
G_t = \sum_{t' = t}^{T-1} \gamma^{t' - t} r_{t'+1}
$$

Here, the summation index $t'$ runs from the current step $t$ through the final step $T - 1$ of the episode, the exponent $t' - t$ starts at $0$ on the immediate reward $r_{t+1}$, and $\gamma \in [0, 1]$ discounts later rewards (reducing to the undiscounted sum $\sum_{t' \ge t} r_{t'+1}$ when $\gamma = 1$). Applying causality tightens the gradient estimate immediately by attributing to each action only the future consequences it could genuinely influence.

#### 2. Baselines and the Advantage Function

Even with causality applied, raw returns carry a subtle flaw. Suppose you find yourself in a very favorable state where *every* action yields a large positive return—say $+90$ for a mediocre move and $+100$ for a brilliant move. Weighting by raw return $G_t$ pushes *both* action probabilities upward, forcing the optimizer to fight over noisy relative magnitudes instead of cleanly suppressing the mediocre choice.

The sharper question is not *"how much total return followed this action?"* but *"how much better (or worse) was this action than what we typically achieve in this state?"* Subtracting the state-value function $V(s)$ as a **baseline** shifts the reference point to the state's average expectation and produces the **advantage function**.

> [!abstract] Definition: Advantage Function $A(s, a)$
> The **advantage function** measures the relative merit of taking a specific action $a$ in state $s$ compared to the average expected return of state $s$ under the current policy:
> $$
> A(s, a) = Q(s, a) - V(s)
> $$
> where $Q(s, a)$ is the expected return from taking action $a$ in state $s$ and $V(s)$ is the baseline average value of state $s$.

Subtracting the baseline $V(s)$ centers the learning signal cleanly around zero:
- If $A(s, a) > 0$, action $a$ outperformed the state's typical expectation $\to$ **reinforce** it (increase $\log \pi_\theta(a \mid s)$).
- If $A(s, a) < 0$, action $a$ underperformed the state's typical expectation $\to$ **suppress** it (decrease $\log \pi_\theta(a \mid s)$—even if its raw return of $+90$ happened to be positive!).

Crucially, subtracting any state-dependent baseline $b(s)$ (such as $V(s)$) that does not depend on the chosen action $a$ strips away huge amounts of variance **without introducing any bias** into the expected policy gradient—because in expectation over actions, $\mathbb{E}_{a \sim \pi_\theta}[\nabla_\theta \log \pi_\theta(a \mid s)\, b(s)] = b(s)\nabla_\theta \sum_a \pi_\theta(a \mid s) = b(s)\nabla_\theta(1) = 0$. And the moment we decide to *learn* both the policy $\pi_\theta(a \mid s)$ and the baseline value function $V_w(s)$ simultaneously with neural networks, we arrive directly at the **Actor–Critic** architecture.

## Actor-Critic Methods, A2C, and PPO

### Limitations of Vanilla Policy Gradients

Before diving into modern algorithms, notice how three compounding weaknesses render vanilla REINFORCE impractical for complex tasks:

1. **High Variance:** Monte Carlo sampling from full episodes injects enormous run-to-run noise into every gradient update.
2. **Severe Data Inefficiency:** Unlike off-policy Q-learning (Section 11.2), REINFORCE is strictly **on-policy**—its gradient expectation is mathematically valid only for trajectories generated by the *current* policy $\pi_\theta$. The moment $\theta$ changes by a single gradient step, the entire batch of collected trajectories becomes stale and must be discarded, forcing expensive fresh environment rollouts on every iteration.
3. **The Path Forward (Learned Critics):** Replacing noisy full-episode returns with a learned value function anchors the gradient estimates inside a dramatically narrower variance band, motivating the shift to Actor–Critic architectures.

### The Actor–Critic Architecture

Actor–Critic methods marry the best of Section 11.2 (bootstrapped value estimation) and Section 11.3 (direct policy optimization) through a tight division of labor between two jointly trained neural networks:

- **The Actor ($\pi_\theta(a \mid s)$, parameterized by weights $\theta$):** Learns the policy and chooses actions to maximize expected return. It updates $\theta$ using the centered advantage feedback supplied by the critic.
- **The Critic ($V_w(s)$, parameterized by weights $w$):** Learns the state-value function to judge how good each state $s$ is. It continuously sharpens its predictions using environment transitions $(s, r, s')$ via TD bootstrapping.

> [!figure] Figure Placeholder: Figure 11.10 - Actor–Critic feedback loop: the Actor $\pi_\theta(a \mid s)$ selects action $a$, the environment returns next state $s'$ and reward $r$, the Critic $V_w(s)$ updates its value estimate and computes advantage $A(s, a)$, which flows back to guide the Actor's update.

Follow the closed loop: the actor takes an action $a$, the environment answers with a reward $r$ and next state $s'$, the critic updates its estimate of $V_w(s)$ and computes how much better or worse that transition turned out via the advantage $A(s, a)$, and that low-variance advantage signal steers the actor's gradient ascent update. Both halves rely intimately on each other—an inaccurate critic misleads the actor, while a stagnant actor stops feeding the critic new states—which is why they are always trained together as a coupled pair.

### Advantage Actor-Critic (A2C)

**A2C (Advantage Actor-Critic)** turns the actor–critic blueprint into a reliable workhorse algorithm through two algorithmic refinements and one crucial systems design:

1. **Advantage-Centered Updates:** Rather than weighting policy gradients by noisy raw returns, A2C uses advantage estimates $A(s, a)$ so updates reflect each action's merit *relative* to the average quality of state $s$.
2. **Bootstrapping via the Critic:** Instead of waiting until the end of an episode to collect Monte Carlo returns, A2C bootstraps from the critic's next-state value estimate $V_w(s_{t+1})$ to form a one-step TD advantage estimate:
   $$
   A_t \approx r_t + \gamma V_w(s_{t+1}) - V_w(s_t)
   $$
   Look closely at the right-hand side: it is *literally the critic's Temporal-Difference error*! If the actual reward $r_t$ plus discounted next-state value $\gamma V_w(s_{t+1})$ beats what the critic expected ($V_w(s_t)$), then $A_t > 0$ and the actor reinforces action $a_t$; if it falls short, $A_t < 0$ and the actor suppresses $a_t$. Updates happen far sooner and with drastically lower variance than full-episode Monte Carlo.
3. **Synchronous Parallel Workers:** A2C spawns multiple worker agents running simultaneously, each interacting with its own independent copy of the environment. Crucially, A2C enforces a **synchronization barrier** so the central learner waits for *all* workers to finish collecting their rollout batch before computing a single unified gradient update. That barrier prevents mixing gradients computed from slightly stale, out-of-sync policy copies—yielding clean, consistent, lower-variance updates and more reliable convergence.

### Proximal Policy Optimization (PPO)

While A2C tames variance impressively, two practical headaches remain. First, in RL, taking one overly aggressive gradient step on $\pi_\theta$ is far deadlier than in supervised learning: a damaged policy immediately collects terrible future trajectories, feeding garbage back into training and triggering irreversible **policy collapse**. Second, discarding every rollout batch after a single gradient step keeps sample efficiency low. **Proximal Policy Optimization (PPO)** solves both issues with a remarkably simple clipping mechanism—making it the industry-standard default across robotics, complex games (such as OpenAI Five), and LLM alignment (ChatGPT-style RLHF in Section 11.5).

At every update, PPO tracks how much the *new* policy $\pi_\theta$ has shifted relative to the *frozen old* policy $\pi_{\theta_{\text{old}}}$ that originally collected the rollout batch using the **probability ratio**:

$$
r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}
$$

Pause and flag a subtle **overloaded notation** here: earlier in the chapter, $r_t$ (with no argument) stood for the environment's scalar **reward** at step $t$. In PPO equations, $r_t(\theta)$ (written explicitly as a function of $\theta$) denotes the **policy probability ratio**—the numerator is the probability the *updated* policy assigns to the taken action $a_t$ in state $s_t$, and the denominator is the probability the *old behavior* policy assigned when collecting the data.
- At the very start of an update epoch ($\theta = \theta_{\text{old}}$), $r_t(\theta) = 1$ (no change yet).
- If $r_t(\theta) > 1$, the update made action $a_t$ *more* likely than before.
- If $r_t(\theta) < 1$, the update made action $a_t$ *less* likely than before.

PPO prevents destructive policy leaps by confining this ratio inside a narrow trust band $[1 - \epsilon, 1 + \epsilon]$ (typically with $\epsilon \approx 0.1\text{--}0.2$) using its **clipped surrogate objective**:

> [!theorem] PPO Clipped Surrogate Objective
> $$
> L^{\text{CLIP}}(\theta) = \mathbb{E}_t \left[ \min\Big( r_t(\theta)\,\hat{A}_t, \; \operatorname{clip}\!\big(r_t(\theta),\, 1 - \epsilon,\, 1 + \epsilon\big)\,\hat{A}_t \Big) \right]
> $$
> where:
> - $r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$ is the policy probability ratio,
> - $\hat{A}_t$ is the estimated advantage of action $a_t$ in state $s_t$ (supplied by the critic),
> - $\operatorname{clip}(r_t(\theta), 1 - \epsilon, 1 + \epsilon)$ clamps the ratio to stay between $1 - \epsilon$ and $1 + \epsilon$, and
> - $\epsilon > 0$ sets the width of the safe trust band around $r_t(\theta) = 1$.

> [!figure] Figure Placeholder: Figure 11.11 - PPO clipping mechanism illustrating the policy ratio $r(\theta)$ constrained within the trust band $[1 - \epsilon, 1 + \epsilon]$, flattening the objective whenever an update tries to push the policy outside the safe zone.

Let us verify how the $\min$ and $\operatorname{clip}$ work together for both positive and negative advantages—say with $\epsilon = 0.2$ (so the trust band is $[0.8, 1.2]$):
- **When $\hat{A}_t > 0$ (a good action we want to reinforce):** Gradient ascent wants to raise $r_t(\theta)$ above $1$. Once $r_t(\theta)$ exceeds $1.2$, $\operatorname{clip}$ caps the ratio at $1.2$, so $\min\big(r_t(\theta)\hat{A}_t,\; 1.2\hat{A}_t\big) = 1.2\hat{A}_t$—a flat plateau with **zero gradient**, stripping away any incentive to over-commit to that action in a single batch.
- **When $\hat{A}_t < 0$ (a bad action we want to suppress):** Gradient ascent wants to lower $r_t(\theta)$ below $1$ (making $r_t(\theta)\hat{A}_t$ less negative). Once $r_t(\theta)$ drops below $0.8$, multiplying the clamped ratio $0.8$ by the *negative* $\hat{A}_t$ yields $0.8\hat{A}_t < r_t(\theta)\hat{A}_t$, so the $\min$ selects the flat constant $0.8\hat{A}_t$—again zeroing the gradient and stopping the policy from overshooting downward! Meanwhile, if an update moves in the *wrong* direction, the $\min$ keeps the unclipped slope active so the optimizer is still penalized for moving away from good behavior.

Look at the two huge practical wins this clipping mechanism delivers:
- **Safe, Bounded Updates:** No matter how large or noisy an advantage estimate $\hat{A}_t$ looks, if a gradient step attempts to push $r_t(\theta)$ outside $[1 - \epsilon, 1 + \epsilon]$ in the beneficial direction, the objective clips flat at the boundary, removing further incentive to drift too far in one update.
- **Superior Sample Efficiency via Data Reuse:** Because clipping guarantees that $\pi_\theta$ stays close to the behavior policy $\pi_{\theta_{\text{old}}}$ that gathered the batch, PPO can safely **reuse the exact same batch of transitions for multiple gradient epochs** rather than throwing it away after a single update—making PPO dramatically more sample-efficient than A2C.

| Algorithm | Return / Signal Estimate | Bootstrapping | Data Reuse / Sample Efficiency | Key Stabilization Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **REINFORCE** | Full Monte Carlo return $G_t$ (optionally reward-to-go) | No | Single update per rollout (low) | Causality constraint & state baseline |
| **A2C** | Advantage $A(s, a)$ via learned critic $V_w(s)$ | Yes | Single synchronized update per batch (moderate) | Bootstrapped advantage + synchronous parallel workers |
| **PPO** | Advantage $\hat{A}_t$ with probability ratio $r_t(\theta)$ | Yes | Multiple epochs per batch (high) | Clipped policy ratio within $[1 - \epsilon, 1 + \epsilon]$ |

> [!summary] Key Takeaways from Section 11.3
> - Policy gradient methods parameterize $\pi_\theta(a \mid s)$ directly and climb expected return $J(\theta)$ via gradient ascent: reinforce good actions, suppress bad ones.
> - REINFORCE is unbiased but suffers from severe variance and on-policy data inefficiency; causality (reward-to-go) and subtracting a state-value baseline $V(s)$ to form the advantage $A(s, a) = Q(s, a) - V(s)$ reduce variance without introducing bias.
> - Actor–Critic architectures jointly train a policy (actor) and a bootstrapped value estimator (critic); A2C adds bootstrapped advantages with synchronous parallel workers.
> - PPO clips the policy probability ratio inside $[1 - \epsilon, 1 + \epsilon]$, preventing destructive policy drift while enabling multi-epoch batch reuse for high sample efficiency.

With our core algorithmic toolkit in place—DQN for discrete value-based control, and A2C and PPO for scalable policy optimization—let us zoom out in Section 11.4 to see how this exact same RL cycle transforms three wildly different real-world domains: video games, physical robotics, and modern reasoning LLMs.

---

# 11.4 Applications of Reinforcement Learning

## The Universal RL Cycle Across Domains

Having built the theoretical and algorithmic machinery of reinforcement learning—from MDPs and DQN to Actor–Critic and PPO—let us step back and ask: *where is all of this actually deployed in the real world?* Remarkably, whether you examine superhuman board-game bots, dexterous robotic manipulators, or frontier reasoning language models, every single system executes the **exact same four-part RL cycle**:

- **Agent:** The decision maker (a game bot, a robotic arm controller, or a large language model).
- **Environment:** The interactive world supplying states or observations (an Atari emulator, a physical laboratory floor, or a user prompt / ongoing conversation).
- **Reward:** The scalar feedback signal evaluating behavior (a game score, a physical control cost/success metric, or a human preference / automated verifier score).
- **Policy:** The state-to-action mapping continuously refined to maximize cumulative return.

As we compare three major domains below, keep this invariant loop in view and notice the recurring lesson: **the underlying RL loop never changes, yet the reward signal looks completely different in each setting—and defining that reward cleanly is often the hardest engineering problem of all.**

## Gaming vs. Robotics: Contrasting Reward Structures

Game playing and robotics are the two classical proving grounds of RL, and setting them side by side exposes how profoundly the reward structure dictates engineering difficulty.

In **game playing** (landmark systems such as **AlphaGo** and **Atari DQN agents**), the agent learns through pure trial and error to maximize an **explicit, discrete scalar score** that the game already hands out natively—for instance, $+1$ point when scoring or winning. Notice that in board games like Go, this reward is often **sparse** (arriving only at the very end of the match, making long-horizon credit assignment challenging), yet it is completely unambiguous and bug-free. Equally important, the environment is fully simulated: agents can collect billions of training transitions cheaply, and crashing or losing a match costs nothing.

In **robotics**, agents learn physical control policies to act in real or simulated physical space. Unlike a video game, physical reality does not come with a built-in scoreboard. If you wait until a robot arm successfully grasps an object to hand out a single sparse $+1$ reward, random exploration may almost never stumble onto success. Engineers must therefore manually craft **dense, continuous, environment-centric reward functions** that provide continuous step-by-step feedback while balancing competing physical objectives—for example, rewarding steady progress toward a target pose while simultaneously penalizing excessive energy consumption, mechanical instability, and positional error. If those penalty weights are even slightly miscalibrated, the agent may discover bizarre loopholes (such as staying motionless to save energy!). Consequently, in robotics projects, **reward design**—rather than choosing between RL algorithms—is frequently the most difficult part of the entire system.

| Dimension | Game Playing (Atari, AlphaGo) | Robotics (Physical Control) | Large Language Models (Reasoning & Alignment) |
| :--- | :--- | :--- | :--- |
| **Agent** | Game-playing bot | Robotic arm / physical controller | Large Language Model (LLM) |
| **Environment** | Fully simulated game / emulator | Physical space or physics simulator | Prompt / multi-turn conversation |
| **Reward Signal** | Explicit, discrete scalar score (e.g., $+1$) | Dense, continuous, manually engineered multi-term objective (penalizing energy, instability, positional error) | Verifiable outcome checkers (reasoning) or learned Reward Model from human rankings (RLHF) |
| **Rollout / Failure Cost** | Negligible; billions of cheap simulated steps | High in physical hardware; safety & wear constraints | Expensive inference & costly human annotation (mitigated by learned RMs / automated verifiers) |
| **Primary Engineering Bottleneck** | Exploration and long-horizon credit assignment | Careful reward engineering reflecting physical constraints | Defining alignment/quality rewards & scaling verifiable feedback |

## Post-Training and Reasoning in Large Language Models

The newest—and most publicly transformative—application of RL brings us straight back to **Week 6 (Large Language Models)**: the **post-training of LLMs**. Only a few years ago, RL was associated primarily with Atari screens and Go boards; today, RL is the primary engine turning raw next-token predictors into systems that reason step by step and behave safely around human users.

This marks a fundamental **paradigm shift** between supervised learning and reinforcement learning:

- **Supervised Fine-Tuning (SFT) teaches imitation:** Using standard cross-entropy loss on curated prompt–answer pairs, the model learns to mimic the surface style, tone, and content of reference responses present in its dataset.
- **Reinforcement Learning teaches capability:** Because RL optimizes directly for **verifiable outcomes** (such as arriving at a mathematically correct final answer or passing a suite of unit tests) rather than token-by-token similarity to one fixed reference solution, the model can explore and discover novel problem-solving strategies that never appeared anywhere in its training data.

Frontier **reasoning models** provide the clearest proof of this shift. Systems such as **DeepSeek-R1** rely on reinforcement learning as the primary driver of **chain-of-thought reasoning** (generating explicit intermediate reasoning steps before committing to an answer), achieving frontier problem-solving performance through policy optimization rather than relying on raw parameter scaling alone.

## Bridging Capability and Alignment: Human Feedback vs. Automated Verifiers

RL thrives whenever an outcome can be checked programmatically—like an Atari score, a solved math equation, or passing unit tests. However, the moment we ask an LLM to be *safe, helpful, funny, tactful, or ethical*, we hit an immediate wall: no simple closed-form formula or Python unit test can tell you whether an essay is genuinely empathetic or ethically sound.

**Reinforcement Learning from Human Feedback (RLHF)** bypasses this wall indirectly in three conceptual steps:
1. Human raters inspect candidate model responses side by side and rank which ones are better.
2. A **Reward Model** is trained on those preference pairs to translate subjective human judgment into a continuous scalar score for any output.
3. **Policy optimization** improves the language model against that learned proxy reward.

In this chain, human judgment is the input, aligned model behavior is the output, and the reward model is the differentiable bridge connecting them. At the same time, because collecting human annotations at scale is slow and expensive, the field is shifting rapidly toward **automated verifiers**—programmatic graders paired with modern policy optimization frameworks such as **GRPO** and **GSPO**—to scale up reasoning capabilities without heavy dependence on manual human labeling.

> [!summary] Key Takeaways from Section 11.4
> - Every RL deployment—games, robotics, and LLMs—shares the exact same agent–environment–state–action–reward loop; the key differentiator is the nature of the reward signal.
> - Gaming provides cheap simulation and explicit discrete scores, whereas robotics requires carefully engineered dense continuous rewards balancing physical constraints like energy, stability, and error.
> - In LLM post-training, SFT teaches imitation while RL unlocks genuine reasoning capability (exemplified by chain-of-thought models like DeepSeek-R1).
> - RLHF turns subjective human preferences into a differentiable reward objective, while the frontier is increasingly moving toward automated verifiers (such as GRPO and GSPO) to reduce costly human annotation.

Now that we understand *why* RL sits at the heart of modern LLM post-training—and why subjective human values resist hand-crafted formulas—let us open the hood in Section 11.5 to examine every mathematical and architectural stage of the **RLHF alignment pipeline**.

---

# 11.5 Reinforcement Learning through Human Feedback (RLHF)

## Why RLHF Is Needed: The Alignment Problem

Why can we not stop right after pre-training a massive Transformer language model on internet-scale text (as we studied in **Week 6**)? Because a pre-trained base LLM is optimized strictly for **next-token prediction**—maximizing the statistical likelihood of predicting whatever token would plausibly appear next on the web. Nothing inside that language-modeling objective distinguishes helpful instructions from toxic rants, honest explanations from confident fabrications, or safe refusals from dangerous advice. Consequently, raw base models are often unpredictable, unhelpful, or potentially unsafe without further **alignment** to human intent.

A natural first instinct would be to add extra terms to the training loss rewarding helpfulness and safety. Immediately, however, we run into the core obstacle of alignment: **qualities such as ethics, humor, tact, and safety cannot be written down as explicit closed-form loss functions.** Nobody can specify an algebraic equation defining what makes an answer tactful or genuinely helpful.

RLHF resolves this dilemma through a powerful guiding philosophy:

> [!note] Guiding Philosophy of RLHF
> **Do not encode human values—model them through interaction.** Human preferences are learned from comparative feedback rather than hard-coded into a mathematical loss function.

From this principle flows the structured **three-stage RLHF alignment pipeline**, where each stage supplies exactly what the next stage needs:
1. **Stage 1 — Supervised Fine-Tuning (SFT):** Establishes a strong instruction-following behavioral baseline.
2. **Stage 2 — Reward Modeling (RM):** Converts human preference rankings into a continuous scalar reward signal.
3. **Stage 3 — Policy Optimization (PPO + KL Penalty):** Fine-tunes the LLM policy against the reward model while constraining drift away from the SFT baseline.

> [!figure] Figure Placeholder: Figure 11.12 - End-to-end three-stage RLHF alignment pipeline: Stage 1 (Base LLM $\to$ SFT on human demonstrations), Stage 2 (Prompt $\to$ Multiple candidate outputs $\to$ Human rankings $\to$ Bradley–Terry Reward Model), Stage 3 (LLM policy optimized via PPO against Reward Model score with KL-divergence penalty back to SFT baseline).

## Stage 1: Supervised Fine-Tuning (SFT)

Starting from the pre-trained base LLM, **Stage 1** fine-tunes the model via standard supervised learning (cross-entropy loss) on a curated dataset of human-written instruction and response pairs. Through these demonstrations, the model learns the format, tone, and conventions of desirable dialogue: answering the question that was actually asked, staying on topic, and refusing safely when a request is inappropriate.

Why is Stage 1 necessary yet *insufficient* on its own? Because **SFT sets a behavioral floor, not a ceiling.** In supervised training, every curated example in the dataset is treated as equally correct—there is no comparative signal telling the model that one thoughtful, nuanced response is *better* than another merely adequate response, nor any direct penalty for subtle errors that lie outside the demonstration set. Consequently, SFT teaches the model what is *acceptable*, yielding a structured, instruction-following reference model $\pi_{\text{SFT}}$. Climbing beyond that floor toward what is truly *best* requires an explicit notion of comparative preference—which brings us to Stage 2.

## Stage 2: Reward Modeling and the Bradley–Terry Model

**Stage 2** builds the numerical bridge between subjective human judgment and gradient-based RL optimization. For a given prompt $x$, the SFT model generates several candidate responses. Human raters compare those outputs side by side and **rank** them according to quality, helpfulness, and safety. A separate neural network—the **Reward Model** $r_\phi(x, y)$ (parameterized by weights $\phi$)—is then trained to map any prompt–response pair $(x, y)$ to a continuous scalar quality score that agrees with those human rankings.

Two design details make Stage 2 work reliably at scale:

1. **Why Pairwise Rankings Instead of Absolute Scores?** Asking human raters to assign an absolute score (say, $7.4$ out of $10$) is mentally taxing and notoriously inconsistent across annotators—one rater's $7$ is another rater's $9$. Asking simply *"which of these two responses is better?"* carries far **lower cognitive load** and produces much cleaner, more consistent preference data across raters.
2. **The Bradley–Terry Model:** To turn discrete binary pairwise comparisons—*"for prompt $x$, winning response $y_w$ is preferred over losing response $y_l$"* (written $y_w \succ y_l \mid x$)—into a smooth, continuous scalar reward signal, RLHF uses the **Bradley–Terry preference model**:
   $$
   P(y_w \succ y_l \mid x) = \sigma\!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
   $$
   Here:
   - $x$ is the input prompt,
   - $y_w$ is the **winning** (human-preferred) candidate response and $y_l$ is the **losing** (dispreferred) candidate response,
   - $r_\phi(x, y_w) - r_\phi(x, y_l)$ is the scalar score gap predicted by the reward model with weights $\phi$, and
   - $\sigma(z) = \frac{1}{1 + e^{-z}}$ is the logistic sigmoid mapping that score gap into a preference probability in $(0, 1)$.

   Look at how naturally this works on a concrete pair: if the reward model assigns $r_\phi(x, y_w) = 2.0$ and $r_\phi(x, y_l) = 0.0$, the gap is $+2.0$, giving $\sigma(2.0) \approx 0.88$—an $88\%$ predicted probability that humans prefer $y_w$. Conversely, if the reward model ranks them backward ($r_\phi(x, y_w) < r_\phi(x, y_l)$), the gap turns negative ($\sigma(\cdot) < 0.5$), and training the reward model to maximize the log-likelihood of observed human preferences pushes $r_\phi(x, y_w)$ upward while pushing $r_\phi(x, y_l)$ downward. In one stroke, discrete pairwise clicks are transformed into a smooth, differentiable scalar scoring function!

Once trained, this reward model unlocks scalability: it can evaluate and score *any* newly generated response automatically across massive prompt spaces without keeping a human in the loop during every optimization step, making Stage 3 computationally practical.

## Stage 3: Policy Optimization with PPO and KL-Divergence Penalty

**Stage 3** brings reinforcement learning directly onto the language model itself. Pause to notice how our RL vocabulary maps cleanly onto an LLM—another crucial **overloaded mapping** to keep clear:
- The **policy (agent)** $\pi_\theta$ *is* the LLM's own conditional token-generation distribution $\pi_\theta(y \mid x)$, initialized from the Stage 1 SFT checkpoint $\pi_{\text{SFT}}$.
- The **state** is the user prompt $x$ (together with the prefix of tokens generated so far), and the **actions** are the token choices forming the complete generated response $y$ (a full episode/trajectory of tokens).
- The **reward** is supplied by the frozen Stage 2 reward model $r_\phi(x, y)$ evaluating the finished response.

**Proximal Policy Optimization (PPO)**—developed in Section 11.3—then updates $\pi_\theta$ using clipped, bounded policy steps to maximize the quality score returned by $r_\phi(x, y)$.

However, optimizing solely against a learned proxy reward model exposes a dangerous RL failure mode known as **catastrophic drift** or **reward hacking**. Because $r_\phi$ is only an imperfect neural approximation trained on finite human comparisons, an unconstrained optimizer quickly discovers blind spots or quirks in $r_\phi$—drifting into bizarre, repetitive, or unreadable gibberish that triggers abnormally high proxy scores from $r_\phi$ while completely destroying actual human usefulness.

To stop reward hacking dead in its tracks, Stage 3 adds a **KL-divergence penalty**—revisiting the exact **Kullback–Leibler divergence** $D_{\text{KL}}$ we met in **Week 1 (Information Theory)** and **Week 8 (Variational Autoencoders)**. Just as a VAE's KL term kept its encoder tethered close to a clean Gaussian prior, here the KL penalty measures how far the active LLM policy $\pi_\theta(y \mid x)$ has drifted from the frozen SFT baseline policy $\pi_{\text{SFT}}(y \mid x)$, charging the model proportionally whenever its token probabilities stray too far from fluent English:

$$
R_{\text{total}}(x, y) = r_\phi(x, y) - \beta \, D_{\text{KL}}\!\left(\pi_\theta(y \mid x) \,\|\, \pi_{\text{SFT}}(y \mid x)\right)
$$

Here, $r_\phi(x, y)$ pulls the LLM toward higher human-preference scores, the subtracted KL term penalizes deviating from the SFT reference distribution, and $\beta > 0$ (often written $\beta_{\text{KL}}$) is the regularization strength controlling how tightly the model stays tethered to its SFT foundation. Together, PPO's clipped updates and the KL anchor secure genuine alignment improvement and linguistic coherence at the same time.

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
> - **Stability comes through constraint:** Pairing PPO's clipped updates with a KL-divergence penalty back to the SFT baseline prevents degenerate drift (reward hacking) while preserving fluency and coherence.
> - **Values are modeled, not coded:** Rather than hard-coding ethics or helpfulness into a loss function, RLHF models human values through interaction and feedback.

Having traced Reinforcement Learning all the way from basic MDPs to frontier LLM alignment, it is time to make these mechanisms concrete in code. In Section 11.6, we step down to our PyTorch workbench and implement a complete **Deep Q-Network (DQN)** from scratch—watching experience replay, frozen target networks, terminal masking, and annealed $\epsilon$-greedy exploration solve a continuous-state control task live.

---

# 11.6 Experiential Learning: Implementing Deep Q-Networks (DQN) on CartPole-v1

In this hands-on walkthrough—synthesized directly from the Week 11 Experiential Learning notebook (`Module_11_EL_.ipynb`)—we move from theory to working PyTorch code. Recall from Section 11.2 that tabular Q-learning collapses on continuous state spaces, while naive neural Q-learning diverges due to temporally correlated transitions and moving TD targets. Here we implement **Deep Q-Networks (DQN)** (Mnih et al., 2015) from scratch to solve Gymnasium's classic continuous-state control benchmark, **`CartPole-v1`**, where the agent must balance an inverted pole vertically on a moving cart directly from continuous 4-dimensional state measurements without manual feature engineering. At every time step the pole stays upright, the environment hands out a reward of $+1$, up to a maximum benchmark score of $500$.

## Problem Framing and Implementation Objectives

> [!example] Example: CartPole-v1 Deep Q-Network Implementation Task
> Implement and evaluate a complete PyTorch Deep Q-Network agent on Gymnasium's `CartPole-v1` environment satisfying four engineering objectives:
> 1. Construct a `ReplayBuffer` class using a fixed-capacity cyclic queue to store and randomly sample state transitions.
> 2. Build a Multi-Layer Perceptron `QNetwork` mapping continuous 4-dimensional environment states to 2 discrete action Q-values.
> 3. Implement a `DQNAgent` and training loop incorporating $\epsilon$-greedy exploration, periodic Target Network synchronization, and bootstrapped Temporal Difference (TD) target computation with Smooth L1 (Huber) loss.
> 4. Train and evaluate the agent over $250$ episodes on `CartPole-v1`, logging $25$-episode rolling averages and visualizing episode rewards plus a $10$-episode moving average against the maximum benchmark score of $500$.

**Solution:**
Below, we walk through every module of the implementation—environment setup, replay buffer, Q-network architecture, DQN agent updates, training loop, and observed training metrics—unpacking both the PyTorch/Gymnasium idioms and the exact engineering choices that keep training stable. $\blacksquare$

## Environment Setup and Reproducibility

First, we install `gymnasium` (`1.3.0`)—the standard Python toolkit providing standardized RL environments with a clean `reset()` / `step()` API—import PyTorch (`2.8.0`), NumPy (`1.26.4`), Matplotlib, and Python's `collections.deque`, and fix random seeds across PyTorch, NumPy, and Python's `random` module (`42`) so exploratory draws and mini-batch shuffles are reproducible. Because `CartPole-v1` uses a compact $4$-dimensional state vector and a tiny MLP, training runs cleanly on CPU in the executed notebook environment (`PyTorch: 2.8.0 | device: cpu`).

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

Two clean building blocks form the backbone of the agent, translating the theory from Section 11.2 directly into Python classes:

1. **`ReplayBuffer`:** Wraps `collections.deque(maxlen=capacity)`—a double-ended queue with $O(1)$ append and automatic FIFO eviction that acts as a fixed-capacity circular buffer ($N = 10{,}000$), silently dropping the oldest transitions once full. Each entry stores the $5$-tuple $(s, a, r, s', d)$, where $d$ (`done`) is a boolean flag indicating whether the episode ended on that transition. Inside `sample(batch_size)`:
   - `random.sample(self.buffer, batch_size)` draws an uncorrelated mini-batch uniformly without replacement from across history.
   - `zip(*...)` unpacks that list of $64$ transition $5$-tuples and transposes it into $5$ separate column tuples (`state`, `action`, `reward`, `next_state`, `done`).
   - Wrapping `state` and `next_state` in `np.array(...)` before calling `torch.tensor(...)` packs the list of NumPy vectors into a single contiguous array first (avoiding slow Python loops and PyTorch's list-of-arrays warning) and transfers the whole batch straight to `device`.
   - Look closely at the tensor data types (`dtype`): continuous numerical quantities (`state`, `reward`, `next_state`, and the terminal indicator `done` used in arithmetic) use `torch.float32`, whereas discrete action indices (`0` = push left, `1` = push right) use `torch.long` (64-bit integer) because PyTorch's `.gather(...)` indexing operation strictly requires integer indices.
2. **`QNetwork`:** Because `CartPole-v1` exposes a compact $4$-dimensional continuous state vector—cart position, cart velocity, pole angle, and pole angular velocity (notice how including *both* positions and velocities satisfies the Markov property from Section 11.1!)—rather than raw pixel images, a $3$-layer **Multi-Layer Perceptron (MLP)** replaces convolutional layers: `Linear(4, 128) -> ReLU -> Linear(128, 128) -> ReLU -> Linear(128, 2)`. Crucially, there is **no activation function on the final layer**, because Q-values are unbounded real-valued estimates of cumulative return rather than probabilities in $[0, 1]$.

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

The `DQNAgent` class wires together both stabilizing mechanisms from Section 11.2—experience replay and frozen target networks—inside four focused methods:

- **Dual Networks (`__init__`):** Instantiates the actively trained online network `self.q_net` ($Q(s, a; \theta)$) and the frozen copy `self.target_net` ($Q(s, a; \theta^-)$), immediately cloning the initial weights via `self.target_net.load_state_dict(self.q_net.state_dict())`. Notice that *only* `self.q_net.parameters()` are registered with the Adam optimizer (`lr=1e-3`), so gradient descent never modifies `self.target_net` directly.
- **$\epsilon$-Greedy Action Selection (`select_action`):** With probability $\epsilon$, returns a uniform random discrete action (`0` or `1`). Otherwise, converts the single 4D state into a batched tensor of shape `(1, 4)` via `.unsqueeze(0)` (adding the batch dimension expected by `nn.Linear`), runs a forward pass inside `with torch.no_grad():` (saving memory and compute by skipping autograd graph construction during inference), and extracts the greedy action index with `torch.argmax(q_values, dim=1).item()`.
- **TD Update Step (`train_step`):**
  - First checks `len(self.buffer) < self.batch_size` ($64$) so training waits until a full mini-batch of transitions is available.
  - **Extracting executed-action Q-values via `.gather(...)`:** Passing `states` of shape `(64, 4)` through `self.q_net(states)` outputs a `(64, 2)` tensor holding Q-values for *both* actions in every transition. We need only the single Q-value corresponding to the action $a_i$ that was actually executed! Calling `actions.unsqueeze(1)` reshapes the `(64,)` action indices into `(64, 1)`; `.gather(1, actions.unsqueeze(1))` selects along column dimension `1` the exact entry indexed by each transition's action; and `.squeeze(1)` flattens `(64, 1)` back to a `(64,)` vector `q_values`.
  - **Computing stationary Bellman targets under `torch.no_grad()`:** Wrapping the target calculation in `torch.no_grad()` ensures gradients cannot backpropagate through the target network. Calling `self.target_net(next_states).max(dim=1)[0]` finds the maximum Q-value across the two next actions for each of the $64$ next states (`.max(dim=1)` returns a `(values, indices)` named tuple, so `[0]` grabs just the maximum values of shape `(64,)`). Combining these with the rewards and terminal flags yields the batched Bellman target:
    $$
    y_i = r_i + (1 - d_i)\,\gamma \max_{a'} Q_{\text{target}}(s'_i, a'; \theta^-)
    $$
    Look closely at the **terminal mask** $(1 - d_i)$: whenever transition $i$ ended the episode ($d_i = 1$), there is no future reward to bootstrap from, so $(1 - d_i) = 0$ cleanly zeroes out the discounted next-state term and forces $y_i = r_i$.
  - **Smooth L1 (Huber) Loss:** Computes `nn.functional.smooth_l1_loss(q_values, target_q)` instead of raw `MSELoss`. Smooth L1 acts quadratically (like MSE) for small TD errors near zero—giving smooth convergence—but switches to linear (like L1) for large errors, preventing massive early TD errors from triggering destabilizing gradient spikes. Standard PyTorch optimization (`zero_grad()`, `backward()`, `step()`) then updates only `self.q_net`.
- **Periodic Hard Sync (`update_target_network`):** Copies the current online weights straight into `self.target_net` via `load_state_dict`, refreshing $\theta^- \leftarrow \theta$ in one step.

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

The training pipeline instantiates `gym.make("CartPole-v1")` and queries the environment's metadata dynamically (`env.observation_space.shape[0]` gives $4$ continuous state dimensions; `env.action_space.n` gives $2$ discrete actions). Inside each of the $250$ episodes, we execute the classic Gymnasium interaction loop:
- `state, _ = env.reset()` resets the cart and pole to a fresh starting configuration (discarding the auxiliary `info` dictionary `_`).
- `next_state, reward, terminated, truncated, _ = env.step(action)` advances the physics by one tick and returns **two distinct stopping flags**:
  - `terminated` is `True` when the agent hits a true physical failure condition (the pole tilts too far or the cart runs off the track).
  - `truncated` is `True` when the episode hits the environment's external step limit ($500$ steps in `CartPole-v1`—actually a *perfect* balancing run!).
  The script merges them via `done = terminated or truncated` to end the `while` loop and pass `done` into the buffer.
- After every environment step, the transition is pushed into the replay buffer and one gradient update (`agent.train_step()`) runs.
- At the end of each episode, $\epsilon$ decays multiplicatively via `max(epsilon_min, epsilon * epsilon_decay)` with factor $0.985$ (floored at $\epsilon_{\min} = 0.01$)—shifting smoothly from pure random exploration ($\epsilon = 1.0$, falling to $1.0 \times 0.985^{25} \approx 0.685$ by Episode 25) toward near-greedy exploitation ($0.023$ by Episode 250). Every $10$ episodes, `agent.update_target_network()` synchronizes the target network with the online Q-network.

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

Look at the dynamics revealed in these numbers: during the first $50$ episodes, high exploration ($\epsilon \ge 0.470$) keeps average rewards around $30\text{--}35$ while populating the replay buffer with diverse experience across tilts and cart velocities. Between Episodes $50$ and $125$, the agent learns strong balancing behavior rapidly, quadrupling its $25$-episode average from $34.9$ to $123.4$. Between Episodes $150$ and $200$, notice a temporary non-stationary dip ($100.7 \to 91.1 \to 93.2$)—a common phenomenon in value-based deep RL as the evolving policy shifts the distribution of states entering the replay buffer—before recovering strongly to its highest $25$-episode average of $141.6$ by Episode $250$.

To separate noisy episode-to-episode variance from the underlying learning trend, the notebook plots raw per-episode returns overlaid with a $10$-episode moving average computed via `np.convolve(rewards, np.ones(10) / 10, mode="valid")`—sliding a uniform $10$-element averaging window across `rewards` so `mode="valid"` outputs values aligned from index `9` (Episode $10$) onward—alongside a dashed reference line marking the `CartPole-v1` maximum benchmark of $500$:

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

Looking ahead to **Week 12 (LLM Fine-Tuning, LoRA, RAG, and AI Agents)**, notice a major practical contrast with the RLHF pipeline we explored in Section 11.5. Full three-stage RLHF aligns frontier foundation models using massive compute clusters and large annotation teams—yet everyday engineering teams still need practical, resource-efficient ways to customize those aligned LLMs on modest GPUs, ground their responses in live private knowledge without hallucination, and connect them to external software tools. Week 12 tackles all three pillars directly: parameter-efficient fine-tuning with **LoRA and QLoRA**, external knowledge grounding via **Retrieval-Augmented Generation (RAG)**, and autonomous tool use and multi-step orchestration through **AI Agents**.

---

# Skeleton Index

## 11.1 Introduction to Reinforcement Learning and Markov Decision Processes

### Introduction to Reinforcement Learning

**Foundations & The Agent–Environment Interaction Loop**
- Contrast the overarching objective of reinforcement learning with that of supervised or generative modeling.
- State the core trial-and-error principle driving reinforcement learning, define an episode (trajectory), and explain the trade-off between exploration and exploitation.
- Sketch and label the complete agent–environment interaction loop, identifying all five foundational components and the signals crossing the boundary at time step $t$.
- State the rule for drawing the agent–environment boundary and explain why it is a modeling decision rather than a physical fact.

**State vs. Observation**
- Contrast what the term "state" means in Reinforcement Learning versus in recurrent neural networks (RNNs).
- Distinguish between a state $s$ and an observation $o$ (fully observable vs. partially observable / POMDP settings), illustrating each with a concrete example.
- Explain why receiving observations rather than full states increases the difficulty of learning.

**Action Spaces and Policies**
- Compare discrete and continuous action spaces with examples, and explain why the distinction impacts algorithm design.
- Define a policy $\pi$ (both stochastic and deterministic forms) and explain its central role relative to every other component in reinforcement learning.

**Reward vs. Return**
- Distinguish between immediate reward $r_t$ and cumulative return $G_t$, define the credit assignment problem, and state which quantity the agent truly optimizes.
- **Example: Immediate Reward vs. Long-Run Return in Chess** — Suppose a chess-playing agent faces a tactical position where sacrificing a valuable piece immediately incurs a negative step reward $r_t < 0$, yet forces a checkmate sequence several moves later that yields a large positive terminal reward. Compare how an agent optimizing immediate reward $r_t$ behaves versus an agent optimizing cumulative return $G_t$.

### Markov Decision Processes (MDPs)

**Formal MDP Formulation**
- State the formal mathematical tuple defining a Markov Decision Process and explain the role of each component.

**The Markov Property**
- State the Markov property formally in probabilistic notation, explain its meaning in plain language, and relate an MDP to a Markov chain.
- Identify three consequences of the Markov property, including its practical implication for state representation design and what happens when key variables are omitted.

**Stochastic Transitions**
- Define the transition function $T(s, a, s')$, give real-world examples of nondeterminism, and explain why stochastic transitions require reactive policies rather than fixed action sequences.

**Discounted Return and the Discount Factor ($\gamma$)**
- Distinguish between episodic and continuing tasks, write the mathematical formula for the discounted return $G_t$, and state the mathematical role of $\gamma$ in continuing tasks.
- Analyze how varying $\gamma$ across its range shapes an agent's planning horizon and decision-making behavior.

**Policies, Optimal Policies, and Planning vs. Reflex Agents**
- Define and distinguish deterministic policies, stochastic policies, and an optimal policy $\pi^*$.
- Explain why stochastic policies can be advantageous in specific settings.
- Compare a reflex agent with a planning agent executing $\pi^*$ offline, identifying the practical advantage of solving an MDP.

## 11.2 Value-Based Reinforcement Learning Methods

### Value Functions and the Bellman Equation

**State-Value and Action-Value Functions**
- Contrast the RL meaning of "value" with its meaning in attention mechanisms and GANs, and order the three-level hierarchy linking reward, return, and value.
- Define the state-value function $V^\pi(s)$ and the action-value function $Q^\pi(s, a)$, contrasting the question each answers and explaining why one is more directly useful for control without a transition model.

**The Bellman Equation and Backup Diagrams**
- Derive and state the Bellman expectation equation recursively from the definition of $G_t$, and summarize its insight in one sentence.
- Sketch a Bellman backup diagram from memory and explain both its top-down structural reading and its bottom-up value propagation reading.

**Optimal Policies and Optimal Value Functions**
- Define the optimal policy $\pi^*$ alongside optimal value functions $V^*(s)$ and $Q^*(s, a)$, emphasizing what "simultaneously across all states" means and how Bellman optimality differs from Bellman expectation.
- Explain how knowing $V^*(s)$ or $Q^*(s, a)$ simplifies action selection at runtime and identify where the true computational difficulty lies.

**Dynamic Programming: Value Iteration and Policy Iteration**
- Define model-based planning in the context of dynamic programming and state its primary requirement/limitation.
- Contrast Value Iteration and Policy Iteration, detailing the alternating phases of Policy Iteration and the typical convergence behavior shared by both methods.

### Q-Learning and Deep Q-Networks (DQN)

**Tabular Q-Learning**
- Describe the structure of a Q-table and explain how model-free Q-learning operates without environment transition probabilities.
- Explain the $\epsilon$-greedy action selection mechanism and the trade-off it manages.
- State the tabular Q-learning update rule, identifying the TD target, the temporal-difference (TD) error, and the roles of $\alpha$ and $\gamma$.
- Distinguish RL bootstrapping from statistical bootstrapping, and explain what makes Q-learning off-policy (contrasting the behavior policy and the target policy).
- Explain the structural limitation that makes tabular Q-learning intractable for high-dimensional or continuous state spaces.

**Deep Q-Networks (DQN) Architecture**
- Describe how a Deep Q-Network replaces a Q-table, detailing the function of its input, hidden, and output layers and how it enables generalization and single-pass action scoring.
- State how DQN training parallels supervised regression.

**Stabilizing DQN Training: Experience Replay and Target Networks**
- Diagnose the two distinct sources of instability that cause naive neural Q-learning to oscillate or diverge.
- Define an experience replay buffer, explain its data structure, sampling procedure, the connection between off-policy learning and replay validity, and two benefits it provides.
- Define a target network, specify the Bellman target formula using online and target parameters, explain how and when its weights are synchronized, and explain how it stabilizes regression.

## 11.3 Policy-Based and Actor-Critic Methods

### Policy Gradient Methods

**Direct Policy Optimization**
- Identify two structural limitations of value-only methods that motivate direct policy optimization.
- Contrast direct policy optimization with value-based methods, stating the parameterized policy, the objective $J(\theta)$, the optimization procedure, and the core intuitive rule guiding updates.

**The REINFORCE Algorithm (Monte Carlo Policy Gradient)**
- Describe the Monte Carlo design of REINFORCE and list three properties resulting from using full episodes.
- Explain the log-derivative trick (score function) and how it handles unknown environment transition dynamics when estimating $\nabla_\theta J(\theta)$.
- State the REINFORCE parameter update rule and interpret each of its three multiplicative components.
- Outline the four-step operational loop of REINFORCE and state the optimality guarantee (local vs. global) of gradient ascent on $J(\theta)$.

**Variance Reduction: Causality Constraints, Baselines, and the Advantage Function**
- Explain why unbiased Monte Carlo gradient estimates still hinder learning in REINFORCE.
- Identify the causality violation in full-episode returns and write the reward-to-go expression used to resolve it.
- Define the advantage function $A(s, a)$, explain how subtracting a state-value baseline transforms the gradient signal, and justify its effect on bias and variance.

### Actor-Critic Methods, A2C, and PPO

**Limitations of Vanilla Policy Gradients**
- Identify the compounding weaknesses of vanilla policy gradients (including the data-efficiency consequence of on-policy updates) and explain how introducing a learned value function addresses them.

**The Actor–Critic Architecture**
- Define the respective responsibilities and parameterizations of the Actor and the Critic, and trace the joint feedback loop connecting them with the environment.

**Advantage Actor-Critic (A2C)**
- Explain the two core algorithmic improvements A2C introduces over vanilla policy gradients, including how its bootstrapped advantage estimate relates to the Critic's TD error.
- Describe the parallel worker and synchronization barrier architecture of A2C and explain its effect on gradient stability.

**Proximal Policy Optimization (PPO)**
- Analyze the risk of taking overly large policy gradient steps in RL.
- Define the policy probability ratio $r_t(\theta)$ (distinguishing it from scalar step reward $r_t$) and state the PPO clipped surrogate objective.
- Analyze how the clipping and minimum operators behave for both positive and negative advantages, and explain why this mechanism simultaneously improves sample efficiency over A2C.
- Compare REINFORCE, A2C, and PPO across return estimation, bootstrapping, sample efficiency/data reuse, and stabilization mechanisms.

## 11.4 Applications of Reinforcement Learning

**The Universal RL Cycle Across Domains**
- Map the four core RL components (agent, environment, reward, policy) across game playing, robotics, and large language models.

**Gaming vs. Robotics: Contrasting Reward Structures**
- Compare game playing and robotics in terms of reward structure (including sparse vs. dense rewards and reward-design pitfalls), simulation/failure cost, and the primary engineering bottleneck.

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
- Assess why SFT alone is insufficient for full alignment and how it prepares for subsequent preference-based stages.

**Stage 2: Reward Modeling and the Bradley–Terry Model**
- Trace the Stage 2 workflow from prompt generation through human evaluation to reward model training.
- Explain why pairwise rankings are preferred over absolute numerical scores when collecting human feedback.
- Write the Bradley–Terry preference model, interpret each symbol, and explain how training a reward model on pairwise comparisons enables scalable optimization.

**Stage 3: Policy Optimization with PPO and KL-Divergence Penalty**
- Map the LLM into the RL formalism for Stage 3, identifying the policy, state, actions, and reward source.
- Define reward hacking (catastrophic drift) when optimizing against a proxy reward model, write the KL-regularized total reward objective, and explain the role of the KL penalty and regularization coefficient $\beta$.
- Summarize the four interacting components of Stage 3 (policy, reward model, KL penalty, and PPO update).

## 11.6 Experiential Learning: Implementing Deep Q-Networks (DQN) on CartPole-v1

**CartPole-v1 DQN Implementation Specification**
- **Example: CartPole-v1 Deep Q-Network Implementation Task** — Implement and evaluate a complete PyTorch Deep Q-Network agent on Gymnasium's `CartPole-v1` environment satisfying four engineering objectives: (1) Construct a `ReplayBuffer` class using a fixed-capacity cyclic queue to store and randomly sample state transitions; (2) Build a Multi-Layer Perceptron `QNetwork` mapping continuous 4-dimensional environment states to 2 discrete action Q-values; (3) Implement a `DQNAgent` and training loop incorporating $\epsilon$-greedy exploration, periodic Target Network synchronization, and bootstrapped Temporal Difference (TD) target computation with Smooth L1 (Huber) loss; (4) Train and evaluate the agent over $250$ episodes on `CartPole-v1`, logging $25$-episode rolling averages and visualizing episode rewards plus a $10$-episode moving average against the maximum benchmark score of $500$.

**Architecture, Updates, and Empirical Observations**
- Describe the data structure, stored transition tuple, batch transposition, and tensor dtype choices in `ReplayBuffer`, explaining how it avoids sampling bottlenecks.
- Specify the MLP architecture of `QNetwork` for `CartPole-v1`, evaluate how its $4$-dimensional state representation relates to the Markov property, and justify the choice of activation functions across its layers.
- Write out the batched TD target equation with terminal masking as implemented in `DQNAgent.train_step` and explain the tensor-shape mechanics of `.gather(...)`, `.max(dim=1)[0]`, and `torch.no_grad()`.
- Distinguish between Gymnasium's `terminated` and `truncated` flags inside the training loop.
- Analyze the practical training-stability impact of each engineering choice in the notebook: target network synchronization interval, Huber (Smooth L1) loss selection, and multiplicative $\epsilon$-greedy decay.
- Describe the empirical learning progression observed across the `CartPole-v1` training run and explain how the visualization separates episode-to-episode variance from the underlying trend.
