import matplotlib.pyplot as plt
from numpy import *

def calculer_trajectoire(angle_deg, vitesse_initiale, temps_total, increment):
    # Convert angle to radians
    angle_rad = radians(angle_deg)
    
    # Initial velocity components
    vitesse_initiale_x = vitesse_initiale * cos(angle_rad)
    vitesse_initiale_y = vitesse_initiale * sin(angle_rad)
    
    # Acceleration due to gravity
    g = 9.8
    k = 3.26*(10**(-2))
    m = 0.27
    h = 2.65
    
    # Initialize lists to store data
    temps = [i * increment for i in range(int(temps_total/increment) )]
    positions_x = []
    positions_y = []
    
    # Trajectory calculation
    for t in temps:
        # Horizontal movement
        position_x = (m/k)*log(((k*vitesse_initiale_x*t)/m)+1)
        positions_x.append(position_x)
        
        # Vertical movement
        position_y = vitesse_initiale_y * t - 0.5 * g * t**2 + h
        positions_y.append(position_y)
    
    return positions_x, positions_y

def afficher_trajectoire(positions_x, positions_y):
    # Filter only positive height values
    positions_x_positives = [x for x, y in zip(positions_x, positions_y) if y >= 0 ]
    positions_y_positives = [y for y in positions_y if y >= 0]

    plt.plot(positions_x_positives, positions_y_positives)
    plt.title("Trajectoire d'un projectile ")
    plt.xlabel("Distance (m)")
    plt.ylabel("Hauteur (m)") 
    plt.show()

# Projectile parameters
angle_deg = 3.45 # Firing angle in degrees
vitesse_initiale = 33.33  # Initial velocity in m/s
temps_total = 0  # Total simulation time in seconds
increment = 0.01  # Time increment

# Calculate trajectory
positions_x, positions_y = calculer_trajectoire(angle_deg, vitesse_initiale, temps_total, increment)

# Display trajectory
afficher_trajectoire(positions_x, positions_y)
