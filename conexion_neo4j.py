"""
Conexión a Neo4j Aura usando credenciales de un archivo .env
"""

import os
import sys
from dotenv import load_dotenv
from neo4j import GraphDatabase
from neo4j.exceptions import AuthError, ServiceUnavailable


def conectar_neo4j():
    # Cargar variables desde el archivo .env
    load_dotenv()

    uri = os.getenv("NEO4J_URI")
    username = os.getenv("NEO4J_USERNAME")
    password = os.getenv("NEO4J_PASSWORD")

    if not uri or not username or not password:
        print("Error: faltan variables de entorno.")
        print("Asegúrate de tener un archivo .env con NEO4J_URI, NEO4J_USERNAME y NEO4J_PASSWORD.")
        print("Puedes usar .env.example como plantilla.")
        sys.exit(1)

    driver = None
    try:
        driver = GraphDatabase.driver(uri, auth=(username, password))
        driver.verify_connectivity()
        print("✅ Conexión exitosa a Neo4j Aura")
    except AuthError:
        print("❌ Error de autenticación: usuario o contraseña incorrectos.")
        sys.exit(1)
    except ServiceUnavailable:
        print("❌ No se pudo conectar al servidor. Verifica la URI y tu conexión a internet.")
        sys.exit(1)
    finally:
        if driver:
            driver.close()


if __name__ == "__main__":
    conectar_neo4j()
