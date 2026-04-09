from db import db
import datetime

def menu_comentario():
    # Ciclo de control para el submenú de comentarios
    while True:
        print("\n--- MENÚ COMENTARIO ---")
        print("1. Crear Comentario")
        print("2. Ver todos los Comentarios")
        print("3. Actualizar Comentario")
        print("4. Borrar Comentario")
        print("5. Volver")
        opcion = input("Elige una opción: ")
        
        if opcion == '1':
            crear_comentario()
        elif opcion == '2':
            ver_comentarios()
        elif opcion == '3':
            actualizar_comentario()
        elif opcion == '4':
            borrar_comentario()
        elif opcion == '5':
            break
        else:
            print("Opción inválida.")

def crear_comentario():
    # Operación CREATE: Inserta un comentario y establece sus relaciones estructurales
    print("\n[NUEVO COMENTARIO]")
    try:
        id_post = int(input("ID del Post a comentar: "))
        id_user = int(input("ID del Usuario autor: "))
        consec = int(input("Consecutivo del comentario: "))
        contenido = input("Contenido del comentario: ")
        like = int(input("Reacción (1 = Me gusta, 0 = No me gusta): "))
        
        # Fecha en formato texto unificado para inserción en Cypher
        fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        
        query = """
        MATCH (u:USUARIO {idu: $id_user})
        MATCH (p:POST {idp: $id_post})
        MATCH (mgr:USUARIO {nombre: 'MANAGER'})
        CREATE (c:COMENTARIO {consec: $consec, contenidoCom: $contenido, fechorCom: $fecha_actual, fechorAut: $fecha_actual, likeNotLike: $like})
        CREATE (u)-[:HACE]->(c)
        CREATE (p)-[:TIENE]->(c)
        CREATE (mgr)-[:AUTORIZA]->(c)
        RETURN c
        """
        parametros = {
            "id_user": id_user, "id_post": id_post, "consec": consec,
            "contenido": contenido, "fecha_actual": fecha_actual, "like": like
        }
        
        db.execute_query(query, parametros)
        print("Comentario y relaciones registrados exitosamente.")
    except ValueError:
        print("Error de tipo de dato: Se esperaba un valor numérico.")

def ver_comentarios():
    # Operación READ: Consulta y muestra todos los nodos de tipo COMENTARIO
    print("\n[LISTADO DE COMENTARIOS]")
    query = "MATCH (c:COMENTARIO) RETURN c.consec AS ID, c.contenidoCom AS Texto, c.fechorCom AS Fecha, c.likeNotLike AS Like"
    resultados = db.execute_query(query)
    for res in resultados:
        gusto_texto = "Me gusta" if res['Like'] == 1 else "No me gusta" if res['Like'] == 0 else "N/A"
        print(f"ID: {res['ID']} | Fecha: {res['Fecha']} | Reacción: {gusto_texto} | Contenido: {res['Texto']}")

def actualizar_comentario():
    # Operación UPDATE: Modifica el atributo 'contenidoCom' de un comentario específico
    print("\n[ACTUALIZAR COMENTARIO]")
    try:
        consec = int(input("ID del comentario a modificar: "))
        nuevo_texto = input("Nuevo texto del comentario: ")
        
        query = """
        MATCH (c:COMENTARIO {consec: $consec})
        SET c.contenidoCom = $nuevo_texto
        RETURN c
        """
        db.execute_query(query, {"consec": consec, "nuevo_texto": nuevo_texto})
        print("Actualización completada.")
    except Exception as e:
        print("Se produjo un error durante la actualización:", e)

def borrar_comentario():
    # Operación DELETE: Elimina de forma segura un comentario y sus relaciones (DETACH)
    print("\n[BORRAR COMENTARIO]")
    try:
        consec = int(input("ID del comentario a eliminar: "))
        query = """
        MATCH (c:COMENTARIO {consec: $consec})
        DETACH DELETE c
        """
        db.execute_query(query, {"consec": consec})
        print("Registro eliminado pertinentemente.")
    except Exception as e:
        print("Error en proceso de eliminación:", e)
