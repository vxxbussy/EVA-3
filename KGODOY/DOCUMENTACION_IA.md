# Documentación de revisión crítica del código asistido por IA

## 1. Qué solicité a la IA

Prompts utilizados:

- "se debe corregir el paso 1"
- “midicador no funciona y lo reemplazaste, recrea esa parte del codigo con el reemplazo”

## 2. Qué propuso la IA

La IA propuso una clase para consultar una API de indicadores económicos, extraer el código, nombre, unidad de medida, valor y fecha, y otra clase para guardar esos datos en Oracle. También propuso autenticación de usuarios con bcrypt.

## 3. Riesgos o problemas revisados

- Una propuesta volvió a usar Mindicador cuando ya se había acordado usar Findic. Se corrigió la dirección de la API.
- Una consulta externa puede fallar o demorar. El código usa un tiempo máximo de espera y revisa la respuesta HTTP antes de procesar el JSON.
- Guardar contraseñas en texto plano expondría las cuentas. El código guarda y verifica hashes con bcrypt.
- Concatenar datos dentro de una consulta SQL permitiría inyección SQL. El código usa variables enlazadas.
- Escribir credenciales Oracle en el código las expondría. La conexión las lee desde variables de entorno.

## 4. Qué modifiqué o descarté

- Reemplacé la URL de Mindicador por la de Findic, manteniendo los cinco indicadores permitidos para la actividad.
- Organicé la consulta a la API, la autenticación, la conexión y el guardado en clases con tareas separadas.
- Mantuve el uso de parámetros SQL, bcrypt, timeout, manejo de errores, rollback y cierre de cursor y conexión.
- No agregué la comprobación manual de que el código de estado sea exactamente 200; se usa `raise_for_status()` como pide la guía.

## 5. Justificación técnica

Estos cambios protegen las contraseñas y las credenciales Oracle, evitan insertar datos mediante SQL concatenado y permiten informar fallas de conexión o de la API sin mostrar detalles internos. El profesor indicó que existen APIs equivalentes, por eso se utiliza Findic. La guía escrita menciona Mindicador; dejo documentado el motivo de la sustitución.

La aplicación fue ejecutada: se creó una cuenta, se inició sesión y se consultaron los cinco indicadores, revisando el valor obtenido para cada uno.