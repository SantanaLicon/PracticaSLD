# Sistema Experto de Mantenimiento Automotriz  
## Proyecto de Lógica — Ingeniería en Sistemas Computacionales (7SE)

**Instituto Tecnológico de Ensenada**  
**Materia:** Programación Lógica
**Profesora:** Mtra. María de Lourdes Aguillón Ruiz  

---

Equipo Automotriz
- García Romero Ángel — al22760920@ite.edu.mx  
- Pardo Rubalcaba Andrés — al22760571@ite.edu.mx  
- Martínez Monge Saúl Guillermo — al22760566@ite.edu.mx  
- Navarro González Óscar Eduardo — al22760560@ite.edu.mx  
- Licón González Santana — alc20760763@ite.edu.mx  (autor)

---

Propósito
Este programa simula un **motor de resolución SLD** sencillo que utiliza **cláusulas de Horn** para diagnosticar posibles fallas automotrices.  
El sistema revisa **hechos** conocidos y aplica **reglas lógicas tipo IF–THEN** para inferir conclusiones.

---

Estructura del proyecto

| Archivo | Descripción |
|----------|--------------|
| `sld_simple.py` | Programa principal. Realiza la resolución SLD básica y muestra las derivaciones. |
| `base_conocimiento.py` | Contiene los hechos y reglas del dominio automotriz. |
| `README.md` | Documento con información del proyecto, equipo y base utilizada. |

---

Base de conocimiento utilizada

Hechos

```prolog
motor_no_arranca(v1)
bateria_cargada(v1)
luces_tablero_parpadean(v2)

---

Reglas

Regla del sistema del motor

Si el motor no arranca y la batería está cargada, entonces el problema probable es falla en el encendido o en el sistema de combustible.
(Fuente: Proyecto_Logica.pdf, sección Sistema del Motor)

posible_falla(V, encendido_o_combustible) :-
    motor_no_arranca(V),
    bateria_cargada(V).

Regla del sistema eléctrico

Si las luces del tablero parpadean, entonces el alternador puede estar fallando.
(Fuente: Proyecto_Logica.pdf, sección Sistema Eléctrico)

posible_falla(V, alternador) :-
    luces_tablero_parpadean(V).

Regla del sistema de combustible

Si el motor tarda en arrancar, entonces puede haber un filtro de combustible sucio o una bomba defectuosa.
(Fuente: Proyecto_Logica.pdf, sección Sistema de Combustible)

posible_falla(V, filtro_o_bomba_combustible) :-
    motor_tarda_en_arrancar(V).

---

Ejecución del programa

Abrir la terminal o consola y ejecutar:

python sld_practice.py

Lo que se espera...

Consulta: ¿posible_falla(v1, encendido_o_combustible)?
Resultado: posible_falla(v1, encendido_o_combustible)
Derivación lógica (resolución SLD):
   ↳ motor_no_arranca(v1)
   ↳ bateria_cargada(v1)

Consulta: ¿posible_falla(v2, alternador)?
Resultado: posible_falla(v2, alternador)
Derivación lógica (resolución SLD):
   ↳ luces_tablero_parpadean(v2)

Consulta: ¿posible_falla(v3, filtro_o_bomba_combustible)?
Resultado: posible_falla(v3, filtro_o_bomba_combustible)
Derivación lógica (resolución SLD):
   ↳ motor_tarda_en_arrancar(v3)

La función resolver() se encarga de realizar el proceso lógico de inferencia.
Recibe como parámetro una tupla que representa la consulta que el usuario quiere verificar.

Su estructura general es:

resolver(("predicado", "valor", "resultado_esperado"))

Donde:

predicado → es el tipo de conocimiento que se desea consultar (por ejemplo: "posible_falla").

valor → es el identificador del vehículo o caso (por ejemplo: "v1").

resultado_esperado → es la posible conclusión o falla que se busca comprobar (por ejemplo: "alternador").
