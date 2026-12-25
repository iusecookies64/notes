> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How does an AI learn to make smart multi-step decisions in a live world purely from trial, error, and delayed rewards—and how does that same machinery align ChatGPT-style LLMs with human values?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 11 - Reinforcement Learning.md>)

# The Big Picture: Learning by Trial, Error, and Delayed Rewards

Every model in Weeks 1–10 learned from a **static dataset** sitting quietly on disk. **Reinforcement Learning (RL)** changes the game completely: there is no fixed answer key! Instead, an **agent** steps into a live **environment**, takes actions that change what happens next, and learns purely from delayed numeric **rewards**—like training a dog with treats or mastering chess by playing millions of games.

```mermaid
flowchart LR
    Agent["Agent (Policy pi)"] -->|"Action a_t"| Env["Environment (World / Physics / Opponents)"]
    Env -->|"Next State s_(t+1) + Reward r_t"| Agent
```

Week 11 builds the full RL stack: **RL fundamentals & Markov Decision Processes** (`11.1`) → **Value-based RL: Bellman, Q-Learning & DQN** (`11.2`) → **Policy-based & Actor-Critic: REINFORCE, A2C & PPO** (`11.3`) → **Games vs. Robotics vs. Reasoning LLMs** (`11.4`) → **Aligning LLMs via 3-stage RLHF** (`11.5`) → **PyTorch DQN on `CartPole-v1`** (`11.6`).

---

# 11.1 RL Basics & Markov Decision Processes (MDPs)

All RL builds on five elements—**agent**, **environment**, **state**, **action**, and **reward**—looping across a complete start-to-finish run called an **episode** (or **trajectory**). The **agent–environment boundary** is drawn by *control*: anything the agent cannot directly control (physics, sensor noise, rules, opponents) belongs to the environment.

Every RL agent constantly balances **exploration** (trying unfamiliar actions to learn the world) against **exploitation** (picking the best-known action right now to cash in).

## Four Key Distinctions to Keep Crystal Clear

1. **State ($s$) vs. Observation ($o$):** *(Term check: RL **state** means the external world configuration, NOT an RNN's internal hidden vector $h_t$!)* A **state $s$** is the complete true setup (**fully observable**, e.g., seeing the whole chessboard). An **observation $o$** is a partial or noisy slice (**partially observable**, e.g., a robot's limited camera view $\to$ a **POMDP**, which needs frame stacking or recurrent memory to guess hidden info).
2. **Discrete vs. Continuous Actions:** **Discrete** actions come from a finite menu (*left, right, jump*)—easy to score with $\arg\max_a Q$. **Continuous** actions are real-valued vectors (*robot joint torques*)—infinite choices, motivating direct policy methods in `11.3`.
3. **Policy ($\pi$):** The agent's action rule—either **deterministic** ($a = \pi(s)$) or **stochastic** ($\pi(a \mid s)$, a probability distribution needed for exploration and games like poker/rock–paper–scissors). An **optimal policy $\pi^*$** maximizes expected long-run return from *every* state at once. *(A **reflex agent** reacts with zero lookahead; a **planning agent** solves the MDP offline for $\pi^*$ and runs it at runtime with reflex speed + long-run foresight!)*
4. **Reward ($r_t$) vs. Return ($G_t$):** **Reward $r_t$** is immediate single-step feedback; **Return $G_t$** is total discounted future rewards. **RL maximizes $G_t$, NOT $r_t$!**
   - *Chess example:* Sacrificing a queen gives a painful immediate reward ($r_t < 0$), yet forces checkmate three moves later (huge $G_t$)! Figuring out which earlier moves caused a late payoff is the **credit assignment problem**.

## Formalizing the World: Markov Decision Processes (MDPs)

An **MDP** is a 4-tuple **$(S, A, T, R)$** plus a **discount factor $\gamma \in [0, 1]$**:
- **$S$:** Set of states; **$A$:** Set of actions; **$R$:** Reward function.
- **$T(s, a, s') = P(s' \mid s, a)$:** **Stochastic transition probabilities** ($\sum_{s'} T = 1$). Because the same action can lead to different outcomes, fixed open-loop scripts fail—agents need reactive **closed-loop policies** checking the actual state $s'$.

**The Markov Property:** Extending Week 10's Markov chain to include actions, the future depends **only on the current state and action**, ignoring past history: $P(S_{t+1} = s' \mid S_t, A_t) = P(S_{t+1} = s' \mid S_0, A_0, \dots, S_t, A_t)$.

> [!warning] Practical Pitfall: Violating the Markov Property
> A single still photo of a bouncing ball hides its *velocity*—identical frames move differently! Omitting motion variables breaks the Markov property; fix it by including velocity features or stacking consecutive frames.

**Discounted Return ($G_t$):** Unifies **episodic** tasks (fixed end) and **continuing** tasks (run forever; $\gamma < 1$ guarantees the sum stays finite!):
$$
G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}
$$
Changing $\gamma$ changes how far ahead the agent cares: a $+10$ reward 4 steps away ($k=3$) is worth only **$0.156$** ($10 \times 0.25^3$) to a myopic $\gamma = 0.25$ agent, versus **$8.57$** ($10 \times 0.95^3$) to a far-sighted $\gamma = 0.95$ agent!

---

# 11.2 Value-Based RL: Bellman Equations, Q-Learning & DQN

*(Term check: **Value** meant the Attention projection $V$ in Week 5, minimax payoff $V(D,G)$ in Week 9, and means **expected cumulative future return** here! Keep the ladder clear: immediate **reward** $r_t$ $\to$ trajectory **return** $G_t$ $\to$ expected **value** $V^\pi$ or $Q^\pi$.)*

- **State-Value Function $V^\pi(s) = \mathbb{E}_\pi[G_t \mid S_t = s]$:** How good is being in state $s$? *(To pick an action using $V^\pi$, you still need transition table $T$!)*
- **Action-Value Function (Q-value) $Q^\pi(s, a) = \mathbb{E}_\pi[G_t \mid S_t = s, A_t = a]$:** How good is taking action $a$ in state $s$? Enables **model-free** control directly via $\arg\max_a Q(s, a)$!

## The Bellman Equation & Dynamic Programming

Factoring $\gamma$ out of $G_t = r_{t+1} + \gamma G_{t+1}$ gives the **Bellman Expectation Equation**—a state's value equals its immediate reward plus the discounted value of where it lands:
$$
V(s) = \mathbb{E}\big[R + \gamma V(s')\big]
$$
*(Quick check: if $r = 1$, $V(s') = 10$, and $\gamma = 0.9$, then $V(s) = 1 + 0.9(10) = 10$ without unrolling the whole future!)* Optimal values $V^*(s)$ and $Q^*(s, a)$ obey **Bellman optimality** (replacing average policy moves with $\max_a$). Once $Q^*$ is known, acting optimally is an instant greedy lookup $\arg\max_a Q^*(s, a)$!

When exact $T$ and $R$ are known (**model-based**), **Dynamic Programming (DP)** sweeps every state via **Value Iteration** (repeated optimality updates) or **Policy Iteration** (alternating Policy Evaluation + greedy Policy Improvement). *Bottleneck:* DP fails when $T$ is unknown or states are huge/continuous!

## Tabular Q-Learning $\to$ Deep Q-Networks (DQN)

**Tabular Q-Learning** drops the need for $T$ (**model-free**), keeping a $|S| \times |A|$ score table. It explores via **$\epsilon$-greedy** (random move with prob $\epsilon$, best $Q$ with prob $1-\epsilon$) and updates after each step $(s, a, r, s')$:
$$
Q(s, a) \leftarrow Q(s, a) + \alpha \underbrace{\left[r + \gamma \max_{a'} Q(s', a') - Q(s, a)\right]}_{\text{Temporal-Difference (TD) Error }\delta}
$$
*(Example: $Q=4.0, r=1.0, \max Q'=6.0, \gamma=0.9, \alpha=0.1 \implies$ TD target $= 6.4$, $\delta = +2.4$, updated $Q = 4.24$.)*
- **RL Bootstrapping:** Updating a guess using another learned guess ($\max_{a'} Q(s', a')$) instead of waiting until episode end *(different from statistics resampling!)*.
- **Off-Policy Learning:** The **behavior policy** ($\epsilon$-greedy) differs from the **target policy** (greedy $\max$)—meaning Q-learning can learn optimal $Q^*$ from exploratory or old stored experience!

**Deep Q-Networks (DQN):** Tables explode on pixels or continuous states and can't generalize. DQN replaces the table with a neural network $Q(s, a; \theta)$ taking state $s$ and outputting all $|A|$ Q-values in one forward pass, trained with MSE or Smooth L1 (Huber) loss.

> [!note] Two Breakthroughs That Stop Neural Q-Learning from Exploding
> Naive neural Q-learning diverges because sequential game frames are heavily correlated (causing **catastrophic forgetting**) and targets move on every weight step. DQN fixes both:
> 1. **Experience Replay Buffer:** Fixed-size queue storing past $(s, a, r, s', d)$ transitions; training samples **random mini-batches** to break time correlation and reuse data (valid because Q-learning is **off-policy**!).
> 2. **Frozen Target Network ($Q(s, a; \theta^-)$):** A periodically synced copy ($\theta^- \leftarrow \theta$ every $C$ steps) used solely to compute steady Bellman targets $y = r + \gamma \max_{a'} Q(s', a'; \theta^-)$.

---

# 11.3 Policy-Based & Actor-Critic Methods (REINFORCE, A2C, PPO)

Value-based $\arg\max_a Q$ struggles with **continuous action spaces** and cannot naturally learn **stochastic optimal policies**. **Policy Gradient** methods skip Q-tables and optimize a differentiable policy $\pi_\theta(a \mid s)$ directly via **gradient ascent** ($\theta \leftarrow \theta + \alpha \nabla_\theta J(\theta)$) toward a **local optimum** (since $J(\theta)$ is non-convex).

## REINFORCE & Two Zero-Bias Variance Fixes

**REINFORCE** is a **Monte Carlo** method (waits for a full episode—unbiased, zero bootstrapping, unusable in continuing tasks). Using the **log-derivative trick** ($\nabla_\theta \pi_\theta = \pi_\theta \nabla_\theta \log \pi_\theta$), it updates without needing transition dynamics $T$:
$$
\Delta \theta = \alpha \, \nabla_\theta \log \pi_\theta(a_t \mid s_t)\, G_t
$$
*Plain English:* Push up the probability of actions that produced high return $G_t$, and push down actions with poor $G_t$.

Because full-episode returns swing wildly (**high variance**), we add two **zero-bias** stabilizers:
1. **Causality (Reward-to-Go):** Only multiply step $t$ by rewards *from step $t$ onward* ($G_t = \sum_{t'=t}^{T-1} \gamma^{t'-t} r_{t'+1}$)—an action cannot affect past rewards!
2. **State Baseline & Advantage Function:** Subtract the state's average score $V(s)$ so updates measure *relative* quality (**Advantage**):
   $$
   A(s, a) = Q(s, a) - V(s)
   $$
   Even if all moves yield positive rewards ($+90$ vs. $+100$), only better-than-average moves ($A > 0$) get boosted! Subtracting any action-independent baseline $b(s)$ adds **exact zero bias** in expectation!

## Actor–Critic, A2C & Proximal Policy Optimization (PPO)

REINFORCE still suffers high variance and **on-policy waste** (old episodes become invalid after one weight step). **Actor–Critic** pairs an **Actor** ($\pi_\theta$, chooses actions) with a **Critic** ($V_w(s)$, estimates state value via TD bootstrapping):
- **A2C (Advantage Actor-Critic):** Estimates advantage using 1-step TD error $A_t \approx r_t + \gamma V_w(s_{t+1}) - V_w(s_t)$, fed by **synchronous parallel workers** waiting at a barrier so gradients never go stale.
- **PPO (Proximal Policy Optimization):** Big policy steps cause **policy collapse** (bad moves ruin future data!). PPO tracks the **policy probability ratio** $r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$ *(careful: bare $r_t$ = step reward, $r_t(\theta)$ = probability ratio!)* and clips it inside a safe trust band $[1-\epsilon, 1+\epsilon]$ (typically $\epsilon \approx 0.1\text{--}0.2$):
  $$
  L^{\text{CLIP}}(\theta) = \mathbb{E}_t\!\left[\min\!\Big(r_t(\theta)\,\hat{A}_t,\; \operatorname{clip}\big(r_t(\theta), 1-\epsilon, 1+\epsilon\big)\,\hat{A}_t\Big)\right]
  $$
  With $\epsilon = 0.2$ (band $[0.8, 1.2]$): if $\hat{A}_t > 0$, pushing $r_t(\theta) > 1.2$ hits a flat ceiling (zero gradient, no reckless over-boosting); if $\hat{A}_t < 0$, dropping below $0.8$ hits a flat floor too. Because $\pi_\theta$ stays close to $\pi_{\theta_{\text{old}}}$, PPO safely **reuses each batch across multiple epochs**!

| Algorithm | Signal Used | Bootstrapping? | Data Reuse | Key Stabilizer |
| :--- | :--- | :---: | :--- | :--- |
| **REINFORCE** | Full Monte Carlo return $G_t$ | No | 1 step/rollout (low) | Reward-to-go + state baseline |
| **A2C** | TD Advantage via Critic $V_w(s)$ | Yes | 1 synced step/batch (moderate) | Bootstrapped advantage + parallel workers |
| **PPO** | Clipped ratio $r_t(\theta)$ + $\hat{A}_t$ | Yes | **Multiple epochs/batch (high)** | Clipped trust band $[1-\epsilon, 1+\epsilon]$ |

---

# 11.4 Real-World RL: Games vs. Robotics vs. Reasoning LLMs

| Dimension | Games (Atari, AlphaGo) | Robotics (Physical Control) | LLMs (Reasoning & Alignment) |
| :--- | :--- | :--- | :--- |
| **Environment** | Cheap digital simulator | Physical space / physics sim | Prompt / multi-turn chat |
| **Reward Signal** | Clear discrete score (often **sparse**, e.g., $+1$ win) | Manually crafted **dense continuous** multi-term reward (progress minus energy/instability) | **Verifiable checkers** (math/code tests) or learned **Reward Model** (RLHF) |
| **Failure Cost** | Zero; billions of cheap runs | High (hardware wear & safety) | Expensive inference & human labeling |
| **Main Bottleneck** | Exploration & credit assignment | **Reward engineering** (avoiding loopholes) | Defining alignment & scaling verifiers |

**LLM Post-Training Insight (Week 6 $\to$ Week 11):**
- **SFT (Supervised Fine-Tuning) teaches *imitation*:** Cross-entropy copies surface patterns from reference answers.
- **RL teaches *reasoning capability*:** Rewarding **verifiable outcomes** (exact math answers or passing unit tests) lets models like **DeepSeek-R1** explore and discover **chain-of-thought reasoning** beyond SFT examples! Modern reasoning pipelines pair **automated verifiers** with newer policy optimizers like **GRPO** and **GSPO**.

---

# 11.5 Aligning LLMs with Human Values: The 3-Stage RLHF Pipeline

Pre-trained LLMs only predict probable web text—you cannot write a neat math formula for "helpful, honest, tactful, and safe." **RLHF** (Reinforcement Learning from Human Feedback) teaches human values through **comparative rankings** across three stages:

1. **Stage 1 — Supervised Fine-Tuning (SFT):** Fine-tune the base LLM on curated instruction–answer demos to create reference policy $\pi_{\text{SFT}}$. *Limit:* SFT sets a **behavioral floor, not a ceiling**—cross-entropy treats every demo equally without ranking "great" above "merely okay."
2. **Stage 2 — Reward Modeling (Bradley–Terry Model):** Have $\pi_{\text{SFT}}$ generate pairs of replies and ask human raters which is better (**pairwise rankings** are much easier and more consistent than absolute 1–10 scores!). Train a **Reward Model** $r_\phi(x, y)$ on winning ($y_w$) vs. losing ($y_l$) completions:
   $$
   P(y_w \succ y_l \mid x) = \sigma\!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
   $$
   *(Example: $r_\phi(y_w) = 2.0$ vs. $r_\phi(y_l) = 0.0 \implies \sigma(2.0) \approx 88\%$ predicted win probability!)*
3. **Stage 3 — PPO Optimization + KL-Divergence Penalty:** Now treat the LLM $\pi_\theta(y \mid x)$ as the RL **policy** (prompt + prefix = state, next token = action, frozen $r_\phi$ = reward).
   > [!warning] Preventing Reward Hacking (Catastrophic Drift)
   > Maximizing $r_\phi$ alone lets the LLM cheat by outputting weird, high-scoring gibberish that exploits flaws in the proxy scorer! Adding a **KL-divergence penalty** keeps $\pi_\theta$ tethered near coherent $\pi_{\text{SFT}}$:
   > $$
   > R_{\text{total}}(x, y) = r_\phi(x, y) - \beta \, D_{\text{KL}}\!\left(\pi_\theta(y \mid x) \,\|\, \pi_{\text{SFT}}(y \mid x)\right)
   > $$
   > **PPO** then updates $\pi_\theta$ smoothly with clipped steps against $R_{\text{total}}$.

---

# 11.6 PyTorch Lab Snapshot: DQN on `CartPole-v1`

The Week 11 lab (`Module_11_EL_.ipynb`) trains a DQN from scratch on Gymnasium's `CartPole-v1` ($4$-dim Markovian state: cart pos/vel, pole angle/angular vel; $2$ actions; $+1$/upright step, max benchmark $500$):
- **`ReplayBuffer`:** `collections.deque(maxlen=10000)`, samples $64$ random tuples; casts continuous tensors (`done` included) to `float32` and actions to `torch.long` (required by `.gather(...)`).
- **`QNetwork`:** 3-layer MLP (`4 -> 128 -> 128 -> 2`, ReLU hidden layers, **no final activation** so Q-values stay unbounded!).
- **`DQNAgent` Mechanics:** Adam (`lr=1e-3`), $\gamma = 0.99$, **Smooth L1 (Huber) loss** (prevents huge early TD errors from exploding), terminal-masked target:
  $$
  y_i = r_i + (1 - d_i)\,\gamma \max_{a'} Q_{\text{target}}(s'_i, a'; \theta^-)
  $$
  where `done = terminated or truncated` zeros out future bootstrapping at episode end. $\epsilon$ decays multiplicatively (`1.0 -> 0.01`, $\times 0.985$/ep); target net syncs every $10$ episodes.
- **Executed 250-Episode Curve:** Stays near $30.5\text{--}34.9$ during high exploration (Ep 25–50), jumps to $123.4$ (Ep 125), hits a classic non-stationary dip ($100.7 \to 91.1 \to 93.2$, Ep 150–200) as buffer contents shift, and rebounds to **$141.6$** (Ep 250), plotted with a $10$-episode moving average against the $500$ benchmark.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **MDP $(S, A, T, R)$ & $\gamma$** | Formal map of states, actions, stochastic transition odds, rewards, and future discount weight $\gamma \in [0, 1]$. |
| **State ($s$) vs. Observation ($o$)** | Full world truth vs. partial/noisy view (**POMDP**); missing velocity breaks the **Markov property**! |
| **Reward ($r_t$) vs. Return ($G_t$)** | Immediate 1-step feedback vs. discounted future sum (**RL maximizes $G_t$**, causing credit assignment!). |
| **Bellman Equation & $V^\pi / Q^\pi$** | Recursive identity $V(s) = \mathbb{E}[R + \gamma V(s')]$; $Q(s, a)$ scores actions directly for model-free $\arg\max_a Q$. |
| **Tabular Q-Learning (Off-Policy)** | Model-free TD bootstrapping with $\epsilon$-greedy behavior vs. greedy $\max$ target; fails on huge/continuous states. |
| **DQN Stabilizers** | **Experience Replay** (random batches break correlation) + **Frozen Target Net** (steady Bellman targets). |
| **REINFORCE & Advantage $A(s, a)$** | Full-episode Monte Carlo policy gradient; stabilized without bias by **reward-to-go** and baseline $A = Q - V$. |
| **A2C vs. PPO** | Actor–Critic with TD advantage & parallel workers vs. **clipped probability ratio** $[1-\epsilon, 1+\epsilon]$ allowing multi-epoch reuse. |
| **RLHF (3 Stages)** | SFT floor ($\pi_{\text{SFT}}$) $\to$ Bradley–Terry Reward Model on pairwise human rankings $\to$ **PPO + KL penalty** (stops reward hacking!). |
| **SFT vs. RL (LLMs)** | SFT teaches surface **imitation**; RL on verifiable outcomes teaches **reasoning capability** (e.g., DeepSeek-R1, GRPO/GSPO). |

## How to Answer Typical Subjective Exam Questions

1. **"Define an MDP, the Markov property, and why RL optimizes Return $G_t$ instead of Reward $r_t$."** — State $(S, A, T, R)$ + $\gamma$; explain Markov property + the moving-ball velocity violation pitfall; explain stochastic $T$ requiring closed-loop policies; contrast $r_t$ vs. $G_t$ with the **chess piece-sacrifice** example and show how $\gamma = 0.25$ vs. $0.95$ reshapes a $+10$ reward 4 steps ahead ($0.156$ vs. $8.57$).
2. **"Trace the progression from Dynamic Programming $\to$ Tabular Q-Learning $\to$ DQN."** — DP (Value/Policy Iteration) requires exact $T, R$ and full state sweeps. Tabular Q-learning goes model-free & off-policy via $\epsilon$-greedy + TD update ($\delta = r + \gamma\max Q' - Q$), but fails on pixels/continuous states. **DQN** generalizes with a neural net stabilized by **Experience Replay** (decorrelates transitions, prevents catastrophic forgetting) and **Frozen Target Networks** (prevents moving-target divergence).
3. **"Why do we need Policy Gradients, and how do A2C and PPO improve on REINFORCE?"** — Value-based $\arg\max_a Q$ struggles on continuous actions and stochastic policies. REINFORCE uses the log-derivative trick on full episodes (high variance, 1-step waste); reduce variance without bias via **reward-to-go** and **Advantage $A = Q - V$**. **A2C** adds a TD Critic + parallel workers; **PPO** clips the ratio $r_t(\theta)$ inside $[1-\epsilon, 1+\epsilon]$ to prevent policy collapse and safely reuse batches across epochs.
4. **"Explain the 3-stage RLHF pipeline and why the KL-divergence penalty is essential."** — Walk through Stage 1 (SFT sets floor $\pi_{\text{SFT}}$), Stage 2 (pairwise human rankings $\to$ Bradley–Terry Reward Model $P(y_w \succ y_l) = \sigma(r_\phi(y_w) - r_\phi(y_l))$), and Stage 3 (LLM as RL policy updated via PPO against $r_\phi - \beta D_{\text{KL}}(\pi_\theta \| \pi_{\text{SFT}})$). Emphasize that without the KL penalty, PPO **reward-hacks** proxy flaws into incoherent gibberish.
5. **"Compare RL across Games, Robotics, and LLMs, and summarize the PyTorch CartPole DQN lab."** — Contrast cheap discrete game simulators vs. physical robotics (**reward engineering** dense continuous penalties) vs. LLM post-training (SFT imitation vs. RL verifiable reasoning like DeepSeek-R1). In CartPole DQN: `deque(maxlen=10000)` replay, `4->128->128->2` unbounded MLP, terminal mask $(1-d_i)$, Smooth L1 loss, decaying $\epsilon$ ($1.0 \to 0.01$), target sync every 10 episodes (climbs from $30.5 \to 141.6$ over 250 eps).
