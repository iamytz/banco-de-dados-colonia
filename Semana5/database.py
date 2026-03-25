import pyodbc

def connect_database():
    # Caminho do banco de dados
    db_path = r"C:\Users\GabrielDoCarmoPereir\OneDrive - Academico - Secretaria do Estado da Educação de São Paulo\3A\banco-de-dados-colonia\Semana5\Veiculos.accdb"
    
    conn_str = (
        r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
        f'DBQ={db_path};'
    )
    
    try:
        conn = pyodbc.connect(conn_str)
        return conn
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return None

