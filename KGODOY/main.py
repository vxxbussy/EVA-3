from getpass import getpass
from services.autenticacion import Autenticacion
from services.indicador_api import IndicadorAPI
from repositories.indicador_repositorio import IndicadorRepositorio


def main():
    autenticacion = Autenticacion()

    while True:
        print("1. Crear cuenta")
        print("2. Iniciar sesión")
        print("0. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            username = input("Nombre de usuario: ").strip().lower()
            password = getpass("Contraseña: ")

            if autenticacion.registrar_usuario(username, password):
                print("Cuenta creada.")
            else:
                print("No se pudo crear la cuenta.")

        elif opcion == "2":
            username = input("Nombre de usuario: ").strip().lower()
            password = getpass("Contraseña: ")

            if autenticacion.iniciar_sesion(username, password):
                print("Inicio de sesión correcto.")

                api = IndicadorAPI()
                repositorio = IndicadorRepositorio()

                indicadores = {
                    "1": "dolar",
                    "2": "euro",
                    "3": "uf",
                    "4": "utm",
                    "5": "ipc"
                }

                while True:
                    print("1. Dólar")
                    print("2. Euro")
                    print("3. UF")
                    print("4. UTM")
                    print("5. IPC")
                    print("0. Salir de consultas")

                    opcion_indicador = input("Elige un indicador: ").strip()

                    if opcion_indicador == "0":
                        break

                    if opcion_indicador not in indicadores:
                        print("Opción no válida.")
                        continue

                    codigo = indicadores[opcion_indicador]

                    try:
                        resultado = api.consultar(codigo)

                        if repositorio.guardar(resultado, username):
                            print(
                                f"{resultado['nombre_indicador']}: "
                                f"{resultado['valor']} "
                                f"{resultado['unidad_medida']} "
                                f"({resultado['fecha_indicador']})"
                            )
                        else:
                            print("No se pudo guardar el resultado en Oracle.")

                    except ValueError as error:
                        print(error)

                break

            else:
                print("Usuario o contraseña incorrectos.")

        elif opcion == "0":
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()