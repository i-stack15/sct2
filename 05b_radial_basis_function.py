
import numpy as np
from scipy.linalg import norm, pinv
import matplotlib.pyplot as plt


class RBF:

    def __init__(self, indim, numCenters, outdim):
        self.indim = indim
        self.outdim = outdim
        self.numCenters = numCenters

        self.centers = [
            np.random.uniform(-1, 1, indim)
            for i in range(numCenters)
        ]

        self.beta = 8
        self.W = np.random.random((self.numCenters, self.outdim))

    def _basisfunc(self, c, d):
        assert len(d) == self.indim
        return np.exp(-self.beta * norm(c - d) ** 2)

    def _calcAct(self, X):
        G = np.zeros((X.shape[0], self.numCenters), float)

        for ci, c in enumerate(self.centers):
            for xi, x in enumerate(X):
                G[xi, ci] = self._basisfunc(c, x)

        return G

    def train(self, X, Y):
        rnd_idx = np.random.permutation(X.shape[0])[:self.numCenters]

        self.centers = [X[i, :] for i in rnd_idx]

        print("Centers:")
        print(self.centers)

        G = self._calcAct(X)

        print("Activation Matrix:")
        print(G)

        self.W = np.dot(pinv(G), Y)

    def test(self, X):
        G = self._calcAct(X)
        Y = np.dot(G, self.W)
        return Y


if __name__ == '__main__':

    n = 100

    x = np.mgrid[-1:1:complex(0, n)].reshape(n, 1)

    y = np.sin(3 * (x + 0.5) ** 3 - 1)

    rbf = RBF(1, 10, 1)

    rbf.train(x, y)

    z = rbf.test(x)

    plt.figure(figsize=(12, 8))

    plt.plot(x, y, 'k-', label='Original Function')
    plt.plot(x, z, 'r-', linewidth=2, label='RBF Prediction')

    plt.plot(
        np.array(rbf.centers).flatten(),
        np.zeros(rbf.numCenters),
        'gs',
        label='RBF Centers'
    )

    for c in rbf.centers:

        center = c[0]

        cx = np.arange(center - 0.7, center + 0.7, 0.01)

        cy = [
            rbf._basisfunc(np.array([cx_]), c)
            for cx_ in cx
        ]

        plt.plot(cx, cy, '-', color='gray', linewidth=0.2)

    plt.xlim(-1.2, 1.2)
    plt.xlabel("Input")
    plt.ylabel("Output")
    plt.title("Radial Basis Function Network")
    plt.legend()
    plt.grid(True)
    plt.show()

# ABOUT THE CODE
# Practical 5B - Radial Basis Function Network.
# This program trains an RBF network using Gaussian basis functions.
# It selects centers from training data, calculates output weights
# using the pseudo-inverse, predicts output values, and plots the
# original function, predicted function, centers, and basis functions.
