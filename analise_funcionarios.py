def classificar(pontuacao):
    if pontuacao > 90:
        return "Excelente"
    elif 75 <= pontuacao <= 90:
        return "Bom"
    else:
        return "Regular"

entrada = input()
registros = entrada.split(",")

for registro in registros:
    nome, pontuacao = registro.strip().split(":")
    pontuacao = int(pontuacao.strip())
    categoria = classificar(pontuacao)
    print(f"{nome.strip()}: {categoria}")