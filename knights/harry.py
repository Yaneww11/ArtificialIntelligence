from logic import *

rain = Symbol("rain")
hagrid = Symbol("Hagrid")
dumbledore = Symbol("Dumbledore")

sentence = And(rain, hagrid, Not(dumbledore))

print(sentence.formula())
print(sentence.evaluate({"rain": True, "Hagrid": True, "Dumbledore": True}))
print(sentence.symbols())