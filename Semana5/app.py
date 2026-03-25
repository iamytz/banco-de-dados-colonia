import pandas as pd

# Carregando os dados
df = pd.read_json("data.json")

# Listas de referência
modelos = ["Onix", "Corolla", "HB20", "Civic", "Compass", "Polo", "Renegade", "Tracker", "Hilux", "Creta", "Camaro"]
marcas = ["Toyota", "Volkswagen", "Chevrolet", "Fiat", "Honda"]
status_opcoes = ["Perfeito", "Em Manutenção", "Perca Total"]

# Mapeando os números para nomes (Forma mais rápida que .apply)
df['Modelo'] = df['Modelo'].apply(lambda x: modelos[x])
df['Marca'] = df['Marca'].apply(lambda x: marcas[x])
df['Status'] = df['Status'].apply(lambda x: status_opcoes[x])

# Criando a coluna de Preço Ajustado
# Lógica: Se ano < 2020, aumenta 10% (multiplica por 1.1), senão mantém o original
df['Preco_Ajustado'] = df.apply(
    lambda row: row['PrecoDiaria'] * 1.1 if row['Ano'] <= 2020 else row['PrecoDiaria'], 
    axis=1
)

print(df.head())
