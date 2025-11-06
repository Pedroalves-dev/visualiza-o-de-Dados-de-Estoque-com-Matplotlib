import matplotlib.pyplot as plt

# 4. Preço vs Quantidade
precos = [50, 120, 300, 80, 20]
estoque_itens = [80, 25, 10, 70, 150]

plt.scatter(precos, estoque_itens)
plt.title('Preço vs Quantidade')
plt.xlabel('Preço')
plt.ylabel('Quantidade')
plt.show()
