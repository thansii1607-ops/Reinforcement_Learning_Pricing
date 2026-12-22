import numpy as np


def evaluate_agents(
    environment,
    agent_a,
    agent_b,
    episodes=100
):

    total_profit_a = 0

    total_profit_b = 0

    total_revenue_a = 0

    total_revenue_b = 0

    total_demand_a = 0

    total_demand_b = 0

    print("\n========== MODEL EVALUATION ==========")

    for episode in range(episodes):

        state_a, state_b = environment.reset()

        for step in range(20):

            action_a = agent_a.choose_action(
                state_a,
                training=False
            )

            action_b = agent_b.choose_action(
                state_b,
                training=False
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

            total_profit_a += results["profit_a"]

            total_profit_b += results["profit_b"]

            total_revenue_a += results["revenue_a"]

            total_revenue_b += results["revenue_b"]

            total_demand_a += results["demand_a"]

            total_demand_b += results["demand_b"]

            state_a = next_state_a

            state_b = next_state_b

    total_steps = episodes * 20

    print("\nPlatform A Results")

    print(
        "Average Profit:",
        round(total_profit_a / total_steps, 2)
    )

    print(
        "Average Revenue:",
        round(total_revenue_a / total_steps, 2)
    )

    print(
        "Average Customer Demand:",
        round(total_demand_a / total_steps, 2)
    )

    print("\nPlatform B Results")

    print(
        "Average Profit:",
        round(total_profit_b / total_steps, 2)
    )

    print(
        "Average Revenue:",
        round(total_revenue_b / total_steps, 2)
    )

    print(
        "Average Customer Demand:",
        round(total_demand_b / total_steps, 2)
    )

    print("\n========== FINAL COMPARISON ==========")

    if total_profit_a > total_profit_b:

        print("Platform A achieved higher profit.")

    elif total_profit_b > total_profit_a:

        print("Platform B achieved higher profit.")

    else:

        print("Both platforms achieved equal profit.")