# Calculadora de consumo elétrico inteligente

aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência do aparelho (em Watt): "))
horasDia = float(input("Digite o tempo médio de uso por dia (horas): "))

consumoMensal = (potencia * horasDia * 30) / 1000
custoKwh = 0.75
custoMensal = consumoMensal * custoKwh

print("Resultado")
print("Aparelho:", aparelho)
print(f"Consumo estimado: {consumoMensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custoMensal:.2f}")
