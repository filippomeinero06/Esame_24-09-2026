from model.model import Model

model = Model()
model.crea_grafo(30)
model.get_compagnie_concorrenti(12)
print(model.G)