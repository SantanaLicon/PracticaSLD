from base_conocimiento import hechos, reglas

def resolver(query):
    # query tiene la forma ("posible_falla", "v1", "alternador")
    predicado, valor, falla = query
    print(f"\nConsulta: ¿{predicado}({valor}, {falla})?")
    
    for regla in reglas:
        # Verifica si las condiciones de la regla se cumplen
        condiciones_cumplidas = all(
            cond.replace("V", valor) in hechos
            for cond in regla["condiciones"]
        )

        # Si se cumplen todas las condiciones, imprime la conclusión
        if condiciones_cumplidas:
            conclusion = regla["conclusion"].replace("V", valor)
            if conclusion == f"{predicado}({valor}, {falla})":
                print("Resultado:", conclusion)
                print("Derivación lógica (resolución SLD):")
                for c in regla["condiciones"]:
                    print("   ↳", c.replace("V", valor))
                return
    print("No se encontró una respuesta para esa consulta.")

# Consultas de ejemplo
resolver(("posible_falla", "v1", "encendido_o_combustible"))
resolver(("posible_falla", "v2", "alternador"))
resolver(("posible_falla", "v3", "filtro_o_bomba_combustible")) # No debería encontrar nada (prueba de caso negativo)


