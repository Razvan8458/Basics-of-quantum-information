#%%
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.visualization import plot_histogram, array_to_latex
from qiskit.result import marginal_distribution
from qiskit.circuit.library import UGate
from math import pi
import random
from qiskit_aer import AerSimulator
# %%
def chsh_game(strategy):

    x, y = random.randint(0, 1), random.randint(0, 1)

    a, b = strategy(x, y)

    if (a != b) == (x & y):
        return 1
    return 0
    
# %%
def chsh_circuit(x, y):

    circuit = QuantumCircuit(2, 2)

    #Making the e-bit
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.barrier()

    #Alice's actions
    if x == 0:
        circuit.ry(0, 0)
    else:
        circuit.ry(-pi/2, 0)
    
    #Bob's actions
    if y == 0:
        circuit.ry(-pi/4, 1)
    else:
        circuit.ry(pi/4, 1)

    #Measurement
    circuit.measure(0, 0)
    circuit.measure(1, 1)
    #PR(a==b) : sin^2(alpha-beta)
    #PR(a!=b) : cos^2(alpha-beta)
    # the actual angles are 0, pi/4 for alice and -pi/8 and pi/8 for Bob
    #which gives a possibility of winning of 0.85
    #the ry gates take the angle / 2 and a minus for the sinus in the other poisition 
    #which is why we multiply with (-1)
    return circuit




# %%
#Drawing the four possible circuits

print("(x, y) == (0, 0)")
display(chsh_circuit(0, 0).draw(output = "mpl"))

print("(x, y) == (0, 1)")
display(chsh_circuit(0, 1).draw(output = "mpl"))

print("(x, y) == (1, 0)")
display(chsh_circuit(1, 0).draw(output = "mpl"))

print("(x, y) == (1, 1)")
display(chsh_circuit(1, 1).draw(output = "mpl"))
# %%

def quantum_strategy(x, y):

    #we simulate the quantum circuit once
    result = AerSimulator().run(chsh_circuit(x, y), shots = 1).result()
    statistics = result.get_counts()

    bits = list(statistics.keys())[0]
    a, b = bits[0], bits[1]
    return a, b

# %%

number_of_games = 1000
score = 0

for i in range(number_of_games):
    score += chsh_game(quantum_strategy)

print("Fraction of games won: ", score / number_of_games)
# %%
