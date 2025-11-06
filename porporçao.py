import matplotlib.pyplot as plt

# 3. Proporção de Categorias
categorias = ['Eletrônicos', 'Vestuário', 'Alimentos']
valores = [15000, 8000, 5000]

plt.pie(valores, labels=categorias, autopct='%1.1f%%')
plt.title('Proporção de Categorias')
plt.show()