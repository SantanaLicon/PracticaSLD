
# Base de conocimiento del Sistema Experto de Mantenimiento Automotriz


# ---------------------------------------------------------
# HECHOS
# ---------------------------------------------------------
hechos = {
    "motor_no_arranca(v1)",
    "bateria_cargada(v1)",
    "luces_tablero_parpadean(v2)"
}

# ---------------------------------------------------------
# REGLAS (cláusulas de Horn)
# ---------------------------------------------------------
reglas = [
    {
        # Regla 1
        # Si el motor no arranca y la batería está cargada,
        # entonces hay posible falla en encendido o combustible.
        "condiciones": {"motor_no_arranca(V)", "bateria_cargada(V)"},
        "conclusion": "posible_falla(V, encendido_o_combustible)"
    },
    {
        # Regla 2
        # Si las luces del tablero parpadean,
        # entonces hay posible falla en el alternador.
        "condiciones": {"luces_tablero_parpadean(V)"},
        "conclusion": "posible_falla(V, alternador)"
    }
]
