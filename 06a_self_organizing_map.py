# Packages to install: pip install minisom matplotlib

from minisom import MiniSom
import matplotlib.pyplot as plt
data = [[ 0.80, 0.55, 0.22, 0.03],
        [ 0.82, 0.50, 0.23, 0.03],
        [ 0.80, 0.54, 0.22, 0.03],
        [ 0.80, 0.53, 0.26, 0.03],
        [ 0.79, 0.56, 0.22, 0.03],
        [ 0.75, 0.60, 0.25, 0.03],
        [ 0.77, 0.59, 0.22, 0.03]]
som = MiniSom(6, 6, 4, sigma=0.3, learning_rate=0.5)
som.train_random(data, 100)
plt.imshow(som.distance_map())
plt.show()

# ABOUT THE CODE
# Practical 6a - Kohonen Self-Organizing Map (SOM) using the MiniSom library.
# A 6x6 map of neurons is trained for 100 iterations on 7 four-dimensional
# samples. The distance map (U-matrix) is then displayed: bright cells mark
# boundaries between clusters, dark cells mark similar neighbouring neurons.
