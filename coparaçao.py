import matplotlib.pyplot as plt

# 2. Comparação de Produtos
produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam']
quantidades = [50, 75, 30, 60]

plt.bar(produtos, quantidades)
plt.title('Comparação de Produtos')
plt.xlabel('Produto')
plt.ylabel('Quantidade')
plt.show()