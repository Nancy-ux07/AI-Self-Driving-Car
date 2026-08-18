inputs = [150, 120, 20, 130, 150]

weights = [0.2, 0.5, 2.0, 0.5, 0.2]

bias = -50

output = 0

for i in range(len(inputs)):
    output += inputs[i] * weights[i]

output += bias

print("Neuron Output:", output)