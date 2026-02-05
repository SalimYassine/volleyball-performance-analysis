import numpy as np
import matplotlib.pyplot as plt

def markov_chain(data_matrix):
    # Normalize data to obtain a transition matrix
    transition_matrix = np.array(data_matrix) / np.sum(data_matrix, axis=1, keepdims=True)

    # Define initial distribution (probability of player starting in each position)
    initial_distribution = np.ones(len(data_matrix)) / len(data_matrix)

    # Apply Markov Chain to predict the player's next position
    final_distribution = initial_distribution
    num_steps = 100  # Number of steps for prediction

    for _ in range(num_steps):
        final_distribution = np.dot(final_distribution, transition_matrix)

    # Find the least probable position
    weakest_position = np.argmin(final_distribution)

    return final_distribution, weakest_position

# Example match data (total receptions right, left, front, back)
data_matrix = np.array([
    [0.65, 0, 0.18, 0.17],
    [0.69, 0.12, 0.06, 0.13],
    [0.53, 0.14, 0.21, 0.12],
    [0.3, 0.6, 0.1, 0]
])

# Apply Markov Chain
probabilities, weakest_position = markov_chain(data_matrix)

# Player names
joueurs = ['Joueur L', 'Joueur 5', 'Joueur 14', 'Joueur 8']

# Display results
print("Probabilités de réception pour chaque joueur :")
for i, prob in enumerate(probabilities):
    print(f"{joueurs[i]}: {prob:.2%}")

positions = ['Droite', 'Gauche', 'Avant', 'Arrière']
print(f"\nPosition la moins probable pour le joueur : {positions[weakest_position]}")

# Visualize results (bar chart)
plt.bar(range(len(probabilities)), probabilities, tick_label=joueurs)
plt.title("Probabilités de réception pour chaque joueur")
plt.xlabel("Joueur")
plt.ylabel("Probabilité")
plt.show()
