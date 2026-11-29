# Packages to install: pip install numpy scipy networkx matplotlib scikit-fuzzy

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

quality = ctrl.Antecedent(np.arange(0, 11, 1), 'quality')
service = ctrl.Antecedent(np.arange(0, 11, 1), 'service')
tip = ctrl.Consequent(np.arange(0, 26, 1), 'tip')

quality.automf(3)
service.automf(3)

tip['low'] = fuzz.trimf(tip.universe, [0, 0, 13])
tip['medium'] = fuzz.trimf(tip.universe, [0, 13, 25])
tip['high'] = fuzz.trimf(tip.universe, [13, 25, 25])

quality['average'].view()
service.view()
tip.view()

rule1 = ctrl.Rule(quality['poor'] | service['poor'], tip['low'])
rule2 = ctrl.Rule(service['average'], tip['medium'])
rule3 = ctrl.Rule(service['good'] | quality['good'], tip['high'])

rule1.view()

tipping_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
tipping = ctrl.ControlSystemSimulation(tipping_ctrl)

tipping.input['quality'] = 6.5
tipping.input['service'] = 9.8

tipping.compute()

print(tipping.output['tip'])
tip.view(sim=tipping)
plt.show()

# ABOUT THE CODE
# Practical 9b - Tipping problem using a fuzzy control system (scikit-fuzzy).
# Inputs: food quality and service (0-10). Output: tip (0-25%).
# Rules: poor quality OR poor service -> low tip; average service -> medium tip;
# good service OR good quality -> high tip.
# For quality = 6.5 and service = 9.8 the suggested tip is about 19.85%.
# Note: "print tipping.output['tip']" was changed to Python 3 print(...) and
# plt.show() added so the plots are displayed when run as a script.
