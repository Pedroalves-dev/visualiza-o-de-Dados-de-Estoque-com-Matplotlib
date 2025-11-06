import matplotlib.pyplot as plt

# 1. Tendência de Estoque Diário
dias = [1, 2, 3, 4, 5, 6, 7]
estoque = [100, 95, 110, 105, 120, 115, 130]

plt.plot(dias, estoque, marker='o')
plt.title('Tendência de Estoque Diário')
plt.xlabel('Dia')
plt.ylabel('Quantidade')
plt.show()