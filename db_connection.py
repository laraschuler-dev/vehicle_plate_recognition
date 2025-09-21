import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import pooling, Error

# Carregar variáveis do arquivo .env
load_dotenv()

# Lendo variáveis do .env
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "")
DB_POOL_NAME = os.getenv("DB_POOL_NAME", "default_pool")
DB_POOL_SIZE = int(os.getenv("DB_POOL_SIZE", 5))

# Criando um pool de conexões
connection_pool = pooling.MySQLConnectionPool(
    pool_name=DB_POOL_NAME,
    pool_size=DB_POOL_SIZE,
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

def get_connection():
    try:
        connection = connection_pool.get_connection()
        if connection.is_connected():
            print("Conexão obtida do pool com sucesso!")
        return connection

    except Error as e:
        print(f"Erro ao obter conexão do pool: {e}")
        return None
