from environment import PricingEnvironment

from q_learning import QLearningAgent

from evaluation import evaluate_agents

from visualization import plot_results


def main():

    print("======================================")

    print(" REINFORCEMENT LEARNING BASED")

    print(" COMPETITIVE PRICING OPTIMIZATION")

    print("======================================")

    # Create Environment

    environment = PricingEnvironment()

    # Create Agents

    agent_a = QLearningAgent(
        environment.n_actions
    )

    agent_b = QLearningAgent(
        environment.n_actions
    )

    episodes = 5000

    rewards_a = []

    rewards_b = []

    profits_a = []

    profits_b = []

    print("\nTraining Started...\n")

    # Training Process

    for episode in range(episodes):

        state_a, state_b = environment.reset()

        episode_reward_a = 0

        episode_reward_b = 0

        episode_profit_a = 0

        episode_profit_b = 0

        for step in range(20):

            action_a = agent_a.choose_action(
                state_a
            )

            action_b = agent_b.choose_action(
                state_b
            )

            (
                next_state_a,
                next_state_b,
                reward_a,
                reward_b,
                results
            ) = environment.step(
                action_a,
                action_b
            )

            agent_a.learn(
                state_a,
                action_a,
                reward_a,
                next_state_a
            )

            agent_b.learn(
                state_b,
                action_b,
                reward_b,
                next_state_b
            )

            state_a = next_state_a

            state_b = next_state_b

            episode_reward_a += reward_a

            episode_reward_b += reward_b

            episode_profit_a += results["profit_a"]

            episode_profit_b += results["profit_b"]

        agent_a.decay_epsilon()

        agent_b.decay_epsilon()

        rewards_a.append(
            episode_reward_a / 20
        )

        rewards_b.append(
            episode_reward_b / 20
        )

        profits_a.append(
            episode_profit_a / 20
        )

        profits_b.append(
            episode_profit_b / 20
        )

        if (episode + 1) % 500 == 0:

            print(
                f"Episode {episode + 1}/{episodes}"
            )

            print(
                f"Platform A Profit: {profits_a[-1]:.2f}"
            )

            print(
                f"Platform B Profit: {profits_b[-1]:.2f}"
            )

            print("------------------------------")

    print("\nTraining Completed Successfully!")

    # Evaluation

    evaluate_agents(
        environment,
        agent_a,
        agent_b,
        episodes=100
    )

    # Visualization

    plot_results(
        rewards_a,
        rewards_b,
        profits_a,
        profits_b
    )


if __name__ == "__main__":

    main()