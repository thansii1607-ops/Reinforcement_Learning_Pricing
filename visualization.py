import matplotlib.pyplot as plt


def plot_results(
    rewards_a,
    rewards_b,
    profits_a,
    profits_b
):

    # Reward Comparison

    plt.figure(figsize=(10, 5))

    plt.plot(
        rewards_a,
        label="Platform A Reward"
    )

    plt.plot(
        rewards_b,
        label="Platform B Reward"
    )

    plt.xlabel("Training Episodes")

    plt.ylabel("Reward")

    plt.title("Reinforcement Learning Reward Comparison")

    plt.legend()

    plt.grid()

    plt.show()

    # Profit Comparison

    plt.figure(figsize=(10, 5))

    plt.plot(
        profits_a,
        label="Platform A Profit"
    )

    plt.plot(
        profits_b,
        label="Platform B Profit"
    )

    plt.xlabel("Training Episodes")

    plt.ylabel("Profit")

    plt.title("Competitive Pricing Profit Comparison")

    plt.legend()

    plt.grid()

    plt.show()

    # Average Profit Comparison

    plt.figure(figsize=(8, 5))

    platforms = [
        "Platform A",
        "Platform B"
    ]

    average_profits = [
        sum(profits_a) / len(profits_a),
        sum(profits_b) / len(profits_b)
    ]

    plt.bar(
        platforms,
        average_profits
    )

    plt.xlabel("Food Delivery Platforms")

    plt.ylabel("Average Profit")

    plt.title("Average Profit Comparison")

    plt.grid(axis="y")

    plt.show()