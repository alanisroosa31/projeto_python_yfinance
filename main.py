import yfinance as yf

# Criar o objeto da ação (Ticker)

petro = yf.Ticker("PETR4.SA")

# Pegar o histórico de preços dos últimos 5 dias
dados = petro.history(period="5d")

print(dados)