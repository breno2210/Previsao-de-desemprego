# 📈 Projeto: Previsão de Desemprego (Dados Fictícios)

### 🧠 Objetivo
Simular uma previsão da taxa de desemprego com base em PIB, inflação e consumo.

### 🚀 Como rodar
1. Abra o projeto no **VSCode**.
2. No terminal, execute:
   ```bash
   pip install -r requirements.txt
   python scripts/previsao_desemprego.py
   ```

### 📂 Estrutura
- **data/** → contém o arquivo CSV de entrada.
- **scripts/** → contém o código principal.
- **outputs/** → contém o gráfico e o relatório.
- **requirements.txt** → lista de dependências.

### ⚠️ O que pode dar errado
- Se o `pandas` ou `sklearn` não estiverem instalados → instale com `pip install pandas scikit-learn matplotlib`
- Se o gráfico não aparecer → verifique se o VSCode está configurado para exibir janelas interativas.

### 📊 Resultado
O projeto gera um gráfico de tendência e um relatório com métricas simples do modelo.
