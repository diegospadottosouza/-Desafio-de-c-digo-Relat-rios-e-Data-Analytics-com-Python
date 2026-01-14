entrada = input()
registros = entrada.split(",")
producoes = []

for registro in registros:
    regiao, valor = registro.strip().split(":")
    valor = float(valor.strip())
    producoes.append(valor)

total = sum(producoes)
media = total / len(producoes)

print(f"Produção total: {total:.2f} toneladas")
print(f"Média por região: {media:.2f} toneladas")