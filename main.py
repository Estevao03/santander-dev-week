import pandas as pd

#
print("Iniciando Extração...")
df = pd.read_csv('dados.csv')


print("Iniciando Transformação...")

def gerar_conteudo(row):
    nome = row['Nome']
    limite = row['Limite']
    if limite > 4000:
        return f"Olá {nome}! Vimos que seu limite é de R${limite}. Já pensou em investir em CDB?"
    else:
        return f"Olá {nome}! Que tal guardar R$50 este mês para sua reserva de emergência?"


df['Mensagem'] = df.apply(gerar_conteudo, axis=1)


print("Iniciando Carregamento...")
df.to_csv('resultado_final.csv', index=False)

print("Sucesso! O arquivo 'resultado_final.csv' foi gerado.")