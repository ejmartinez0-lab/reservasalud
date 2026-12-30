# ADR-0003: Eliminar python-multipart, dependencia sin uso con CVE altas

- **Estado:** aceptada
- **Fecha:** 2026-12-30
- **Decisores:** responsable de calidad de citas-api

## Contexto
Trivy (job G1 SCA del PR #34, evidencia E13a, código de salida 1; detalle del log en E13c y alertas de Dependabot en E13d) detectó 4 hallazgos HIGH, todos en python-multipart 0.0.17: CVE-2024-53981 (corregido en 0.0.18, DoS por boundary mal formado), CVE-2026-24486 (corregido en 0.0.22, escritura arbitraria de archivos), CVE-2026-42561 (corregido en 0.0.27, DoS por demasiadas cabeceras de parte) y CVE-2026-53539 (corregido en 0.0.30, DoS). Dependabot muestra 8 alertas, todas del mismo paquete: 4 altas (0.0.18, 0.0.22, 0.0.27, 0.0.30), 1 media (0.0.26) y 3 bajas (0.0.30, 0.0.30 y 0.0.31). La diferencia es el filtro: Trivy está configurado con severity HIGH,CRITICAL e ignore-unfixed true, así que solo muestra las 4 altas; Dependabot lista todas las severidades, incluidas la media y las tres bajas, y cada alerta corresponde a un rango de versiones vulnerable distinto.

El requisito RC-1 del plan exige 0 vulnerabilidades altas o críticas abiertas más allá del plazo del §8.

## Opciones consideradas
1. **Actualizar.** Para cerrar todas las alertas habría que subir a 0.0.31, que es la versión que corrige hasta la última baja (#7). El coste es mantener viva una dependencia que nadie usa: cada CVE nueva de python-multipart obligará a otro bump, con su PR, su revisión y su riesgo de romper algo, y todo eso por una funcionalidad que está aplazada. Además, actualizar no elimina el paquete de la superficie de ataque; solo lo pone al día hasta la próxima CVE.
2. **Eliminar.** Si nadie la usa, quitarla reduce la superficie de ataque (desaparecen las 4 HIGH y las 8 alertas de golpe), elimina el mantenimiento de una dependencia muerta y evita que vuelva a fallar el gate por un paquete que no aporta nada. Lo que se pierde es la funcionalidad de subir justificantes médicos, que ya estaba aplazada según el comentario de requirements.in; si vuelve, habrá que reañadir la dependencia (o usar otro parser) con una versión corregida y revisarla.
3. **No hacer nada / ignorar con .trivyignore.** No es aceptable porque el job SCA es un gate duro de G1 y está fallando con código de salida 1 (E13a); ignorarlo sería silenciar un HIGH real (DoS y escritura arbitraria) para que el pipeline pase, y choca con RC-1. Un gate que se ignora deja de ser un gate.

## Decisión
Elimino python-multipart de requirements.in y regenero el lockfile. Antes comprobé que no hay usos en src/ ni en tests/ (grep sin coincidencias), que en requirements.txt solo aparece vía -r requirements.in, sin ningún otro paquete que la requiera (pip show ni siquiera la encuentra en mi entorno local), que las 26 pruebas unitarias siguen en verde y que lint-imports sigue en "3 kept, 0 broken". El paquete solo estaba en requirements.in con el comentario de que se añadió para justificantes médicos, funcionalidad aplazada (entró con el commit "wip justificantes").

## Consecuencias
- Positivas: se cierran de golpe los 4 hallazgos HIGH de Trivy y las 8 alertas de Dependabot, el job SCA pasa a verde y el pipeline deja de fallar por un paquete que no se usa. Además baja la superficie de ataque y desaparece el mantenimiento de una dependencia muerta.
- Negativas (lo que aceptamos pagar): si la funcionalidad de justificantes médicos vuelve a ser necesaria, habrá que reañadir python-multipart (o un parser equivalente) con una versión corregida, justificar la dependencia en requirements.in y pasar de nuevo el SCA. No se pierde nada hoy porque la funcionalidad estaba aplazada y no hay código que la use.
- Cómo sabremos si nos equivocamos (indicador y umbral): aparición de python-multipart en requirements.in o requirements.txt, o de un import multipart en src/ o tests/, y alertas HIGH o CRITICAL abiertas en Trivy o Dependabot para ese paquete en main. Umbral: mayor que 0. Si se dispara, se revisa: o vuelve la funcionalidad y se añade con versión corregida y ADR, o es un error y se quita.
