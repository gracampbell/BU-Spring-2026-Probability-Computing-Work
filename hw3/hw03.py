import random
import matplotlib.pyplot as plt

# --- HELPER FUNCTION FOR PLOTTING ---
def plot_distribution(x_values, pmf, cdf, title):
    """
    Plots the PMF and CDF side-by-side.
    Args:
        x_values (list): The possible outcomes (sorted).
        pmf (list): Probability of each outcome.
        cdf (list): Cumulative probability of each outcome.
        title (str): Title for the charts.
    """
    plt.figure(figsize=(12, 5))
    
    # PMF Plot (Bar Chart)
    plt.subplot(1, 2, 1)
    plt.bar(x_values, pmf, color='skyblue', edgecolor='black')
    plt.title(f"PMF: {title}")
    plt.xlabel("Count")
    plt.ylabel("Probability")
    
    # CDF Plot (Step Function)
    plt.subplot(1, 2, 2)
    plt.step(x_values, cdf, where='post', color='orange', linewidth=2)
    plt.title(f"CDF: {title}")
    plt.xlabel("Count")
    plt.ylabel("Cumulative Probability")
    plt.ylim(0, 1.05)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

# --- EXAMPLE: DICE SIMULATION ---
def simulate_dice_until_six():
    """
    Simulates rolling a die until a 6 is rolled.
    Returns: x_values, pmf, cdf
    """
    n_simulations = 10000
    counts = {}

    # 1. Run Simulation
    for _ in range(n_simulations):
        rolls = 0
        while True:
            rolls += 1
            roll = random.randint(1, 6)
            if roll == 6:
                break
        
        # Record the result
        if rolls in counts:
            counts[rolls] += 1
        else:
            counts[rolls] = 1

    # 2. Process Results into Lists
    x_values = sorted(counts.keys())
    pmf = []
    cdf = []
    cumulative_sum = 0

    for x in x_values:
        # Calculate Probability
        prob = counts[x] / n_simulations
        pmf.append(prob)
        
        # Calculate Cumulative Probability
        cumulative_sum += prob
        cdf.append(cumulative_sum)
        
    return x_values, pmf, cdf

# --- YOUR TASK: CARD SIMULATION ---
def simulate_card_bust():
    """
    Simulates drawing cards until the total > 21.
    Returns: x_values, pmf, cdf
    """
    n_simulations = 10000
    counts = {}

    # 1. Run Simulation
    for _ in range(n_simulations):
        cardsdrawn = 0
        deck = [2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,6,6,6,6,7,7,7,7,8,8,8,8,9,9,9,9,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,11,11,11,11]
        random.shuffle(deck)
        cardsum = 0
        while True:
            cardsdrawn += 1
            currentcard = deck.pop()
            if currentcard == 11 and cardsum > 10 :
                currentcard = 1
            cardsum += currentcard
            if cardsum > 21:
                break
        
        # Record the result
        if cardsdrawn in counts:
            counts[cardsdrawn] += 1
        else:
            counts[cardsdrawn] = 1

    

    # TODO: Convert 'counts' dictionary to x_values, pmf, and cdf lists.
    x_values = sorted(counts.keys())
    pmf = []
    cdf = []
    cumulative_sum = 0

    for x in x_values:
        # Calculate Probability
        prob = counts[x] / n_simulations
        pmf.append(prob)
        
        # Calculate Cumulative Probability
        cumulative_sum += prob
        cdf.append(cumulative_sum)



    return x_values, pmf, cdf

if __name__ == "__main__":
    # 1. Run and Plot Dice Simulation
    print("Running Dice Simulation...")
    d_x, d_pmf, d_cdf = simulate_dice_until_six()
    plot_distribution(d_x, d_pmf, d_cdf, "Rolls until 6")
    
    # 2. Run and Plot Card Simulation
    print("Running Card Simulation (Your Work)...")
    c_x, c_pmf, c_cdf = simulate_card_bust()
    
    # Only plot if it has beeb implemented
    if len(c_x) > 0:
        plot_distribution(c_x, c_pmf, c_cdf, "Cards to Exceed 21")
    else:
        print("... Card simulation not implemented yet.")