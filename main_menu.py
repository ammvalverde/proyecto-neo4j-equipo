import crud_usuario
import crud_post
import crud_comentario

def mostrar_submenu_consultas():
    # Submenú para las consultas avanzadas (Punto C)
    while True:
        print("\n--- SUBMENÚ DE CONSULTAS ---")
        print("1. Ver Posts de un Usuario (excluyendo ANONIMO y MANAGER)")
        print("2. Ver Comentarios detallados de un Post")
        print("3. Volver al menú principal")
        opc = input("Elige una opción: ")
        
        if opc == '1':
            crud_usuario.consulta_1()
        elif opc == '2':
            crud_post.consulta_2()
        elif opc == '3':
            break
        else:
            print("Opción inválida.")

def menu_principal():
    # Menú principal del sistema (Punto B)
    while True:
        print("\n==================================")
        print("      RED SOCIAL GESTIÓN BD")
        print("==================================")
        print("1. Gestionar USUARIOS")
        print("2. Gestionar POSTS")
        print("3. Gestionar COMENTARIOS")
        print("4. Módulo de Consultas Avanzadas")
        print("5. Salir")
        print("==================================")
        
        opcion = input("Elige una opción: ")
        
        if opcion == '1':
            crud_usuario.menu_usuario()
        elif opcion == '2':
            crud_post.menu_post()
        elif opcion == '3':
            crud_comentario.menu_comentario()
        elif opcion == '4':
            mostrar_submenu_consultas()
        elif opcion == '5':
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu_principal()
