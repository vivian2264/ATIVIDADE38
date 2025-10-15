# Classificação de Temperatura de CPU com Risco
# Receba a temperatura da CPU e mostre o status:

# Até 50°C → “Normal”

# De 51°C a 70°C → “Atenção”

# Acima de 70°C → “Crítico”
# E se o valor for negativo ou acima de 150°C, exiba “Erro: leitura inválida.”
temperatura_cpu = float(input("Digite a temperatura da CPU em °C: "))
if temperatura_cpu < 0 or temperatura_cpu > 150:
    status = "Erro: leitura inválida."
elif temperatura_cpu <= 50:
    status = "Normal"
elif temperatura_cpu <= 70:
    status = "Atenção"
else:
    status = "Crítico"
    print(status)
