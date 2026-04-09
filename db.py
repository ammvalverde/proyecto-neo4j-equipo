from neo4j import GraphDatabase

class Neo4jConnection:
    def __init__(self, uri, user, pwd):
        """Inicializa la conexión con el driver de Neo4j"""
        self.__uri = uri
        self.__user = user
        self.__pwd = pwd
        self.__driver = None
        try:
            self.__driver = GraphDatabase.driver(self.__uri, auth=(self.__user, self.__pwd))
            print("[INFO] Conexión a Neo4j establecida exitosamente.")
        except Exception as e:
            print("[ERROR] Fallo al conectar a Neo4j:", e)
        
    def close(self):
        """Cierra la conexión activa con la base de datos"""
        if self.__driver is not None:
            self.__driver.close()
            print("[INFO] Conexión a Neo4j cerrada.")
        
    def execute_query(self, query, parameters=None):
        """Ejecuta una consulta Cypher y devuelve los datos como diccionario"""
        with self.__driver.session() as session:
            result = session.run(query, parameters)
            return [record.data() for record in result]

# Instancia global de conexión
db = Neo4jConnection("bolt://localhost:7687", "neo4j", "admin1234")
