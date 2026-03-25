import pyodbc

def connect_database():
    db_path = r"C:\Users\GabrielDoCarmoPereir\OneDrive - Academico - Secretaria do Estado da Educação de São Paulo\3A\BancoDados\Semana5\veiculos.accdb"
    conn_str = (
    r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
    f'DBQ={db_path};'
    )
    conn = pyodbc.connect(conn_str)
    return conn
        
#tenta conectar com o banco
try:
    conn = connect_database()
    print("Conexão realizda")
except Exception as e:
    print(e)
    



try:
    conn = connect_database()
    cursor = conn.cursor()
    
    # Adicionamos colchetes nos nomes dos campos para evitar conflito com palavras reservadas
    query = """
    CREATE TABLE veiculos_alugados (
        [VeiculoID] INTEGER NOT NULL,
        [Modelo] TEXT(30) NOT NULL,
        [Ano] DATETIME NOT NULL,
        [Status] TEXT(40) NOT NULL,
        [Preco_Ajustado] DECIMAL(18,2)
    );
    """
    
    cursor.execute(query)
    conn.commit() 
    print("Tabela criada com sucesso!")

except Exception as e:
    # Se cair aqui e o erro for '42S01', é porque a tabela já existe
    print(f"Erro ao processar: {e}")
finally:
    if 'conn' in locals():
        conn.close()