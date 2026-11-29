// Header file for 05a_hopfield_network.cpp (keep both files in the same folder)
// Packages to install: none (needs a C++ compiler such as g++)

#include <stdio.h>
#include <iostream>
#include <math.h>
using namespace std;

class neuron
{
protected:
    int activation;
    friend class network;
public:
    int weightv[4];
    neuron() {};
    neuron(int *j) ;
    int act(int, int*);
};

class network
{
public:
    neuron nrn[4];
    int output[4];
    int threshld(int) ;
    void activation(int j[4]);
    network(int*,int*,int*,int*);
};

// ABOUT THE CODE
// hop.h declares the classes used by the Hopfield program:
// "neuron" (stores 4 weights and computes activation) and
// "network" (4 neurons, threshold function and output array).
