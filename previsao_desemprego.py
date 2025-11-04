gitimport pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Ler os dados
dados = pd.read_csv("data/dados_economicos.csv")

# 2. Preparar dados
X = dados[["PIB", "Inflação", "Consumo"]]
y = dados["Desemprego"]

# 3. Separar treino e teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Treinar modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# 5. Fazer previsões
y_pred = modelo.predict(X_test)

# 6. Avaliar desempenho
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Erro médio absoluto: {mae:.2f}")
print(f"R²: {r2:.2f}")

# 7. Visualizar tendência
plt.figure(figsize=(8,5))
plt.plot(dados["Ano"], dados["Desemprego"], marker="o", label="Histórico")
plt.title("Tendência de Desemprego (2010–2025)")
plt.xlabel("Ano")
plt.ylabel("Taxa de Desemprego (%)")
plt.grid(True)
plt.legend()
plt.show()
l