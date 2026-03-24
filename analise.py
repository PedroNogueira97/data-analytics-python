import pandas as pd
import matplotlib.pyplot as plt

# Carregar dados
df = pd.read_csv('dados.csv')

# Estatísticas
media_idade = df['idade'].mean()
mediana_idade = df['idade'].median()
moda_idade = df['idade'].mode()[0]

media_salario = df['salario'].mean()
mediana_salario = df['salario'].median()
moda_salario = df['salario'].mode()[0]

print("=== IDADE ===")
print(f"Média: {media_idade}")
print(f"Mediana: {mediana_idade}")
print(f"Moda: {moda_idade}")

print("\n=== SALÁRIO ===")
print(f"Média: {media_salario}")
print(f"Mediana: {mediana_salario}")
print(f"Moda: {moda_salario}")

# Gráficos
plt.figure()
plt.hist(df['salario'])
plt.title("Distribuição de Salários")
plt.xlabel("Salário")
plt.ylabel("Frequência")
plt.show()

plt.figure()
plt.hist(df['idade'])
plt.title("Distribuição de Idades")
plt.xlabel("Idade")
plt.ylabel("Frequência")
plt.show()