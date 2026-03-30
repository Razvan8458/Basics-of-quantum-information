#%%
import numpy as np
from IPython.display import display
import matplotlib.pyplot as plt
M1 = np.array([[1,1], [0,0]])
M2 = np.array([[0,1], [1,0]])
M = M1 /2 + M2 * 2
#print(M,"\n")
#print(np.matmul(M1,M2), "\n")

from qiskit.quantum_info import Statevector
from numpy import sqrt

u = Statevector([1 / sqrt(2), 1 / sqrt(2)])
#print(u.is_valid())

v = Statevector([1 / sqrt(3), 1 / sqrt(2)])
#print(v.is_valid())

outcome, state = u.measure()
#print(outcome, state)

from qiskit.visualization import plot_histogram

statistics = u.sample_counts(1000)
#plot_histogram(statistics)


from qiskit.quantum_info import Operator
Y = Operator([[0, -1.0j], [1.0j, 0]])
u = u.evolve(Y)
#display(v.draw("latex"))

from qiskit import QuantumCircuit

Q = QuantumCircuit(1)

Q.h(0)
Q.t(0)
display(Q.draw(output = "mpl"))
display(Operator.from_circuit(Q).draw("latex"));


w = Statevector([1 / sqrt(3), sqrt(2) / sqrt(3)])

x = u.tensor(w)
display(x.draw("latex"))

H = Operator([[1/sqrt(2), 1/sqrt(2)], [1/sqrt(2), -1/sqrt(2)]])
display(H.tensor(Y).draw("latex"))

w = Statevector([0, 1, 1, 0, 1, 0, 0, 0] / sqrt(3))
display(w.draw("latex"))

result, state = w.measure([0, 1])

print(result)
display(state.draw("latex"))
display(w.draw("latex"))
# %%
