# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Nombre:** Josue Palma Zambrano **Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

**Link del fork:** https://github.com/josuepalma23/IDSD422-lab4a-bis-barras-pastel

## Resumen ejecutivo

Se compararon dos formas diferentes de comparar una variable categórica, dias de venta registrados y volumen de ventas registrados en dólares en un intervalo de 8 semanas estudiando 5 sucursales.

Se encontró que la región Sierra concentra 168 días, representando el 60% de los registros, esto hace que aparezca como la región con más volumen de ventas en total, sin embargo, la región Costa vende más por día. El reporte nos permite decidir en base al rendimiento por día y no dejarnos engañar por números que representan el total, ayudando a la gerencia a tomar decisiones sobre el personal y el inventario.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
|Sierra |168 |0.600 |
|Costa |112 |0.400 |
| **Total** |280 |1.00 |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
|Cuenca |56 | |
|Guayaquil Centro |56 |0.200 |
|Guayaquil Norte |56 |0.200 |
|Quito Norte |56 |0.200 |
|Quito Sur |56 |0.200 |
| **Total** |280 |1.00 |

En efecto se comprueba que las frecuencias absolutas suman 280 y las relativas 1.00 en ambas tablas. La frecuencia de días mide cuántos días con registro de venta tiene cada categoría, es decir, su representatividad en los datos, NO mide cuánto se vendió. De nuevo se presenta el problema del total, una región podrá tener muchos días y vender poco cada uno, en el total saldrá con una mayor representación simplemente por tener más sucursales.

En este caso ocurre exactamente eso, la diferencia entre las regiones se debe únicamente a que la Sierra tiene más sucursales que la Costa.

## 2. Barras de días

- Días registrados por región

![alt text](barras_dias_region.png)

La Sierra (con 168 días) supera a la Costa (con 112 días) con una diferencia de 56 días, así mismo, se cumple con todo lo solicitado, el gráfico tiene un título descriptivo, se muestran ambos ejes con unidades y títulos descriptivos, así como una escala desde 0.

- Días registrados por sucursal

![alt text](barras_dias_sucursal.png)

Todas las barras miden lo mismo (56 días cada una) y ninguna destaca por encima de otra, a pesar de que es raro, es un resultado esperado dado que nos demuestra que los días no son una medida fiable para determinar el desempeño de una sucursal, se utilizaron barras horizontales dado que los nombres de las sucursales son lárgos, siguiendo los consejos de buenas prácticas al trabajar con gráficas de barras, así mismo, se utilizó una escala desde 0.

## 3. Días vs. volumen

Completa la tabla:

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra |168 |60% |$266792 |51.85% |1588.05 |
| Costa |112 |40% |247784 |48.15 |2212.36 |
| **Total** |280 |100% |514576 |100% |1837.77 |

Si se refiere a días, la Sierra tiene más registros, si hablamos de ventas por día, la Costa vende más. No coincide porque el total de dinero recibido depende de cuántos días hay y cuánto se vende cada día, la Sierra gana en sentido de días dado que tiene más sucursales, sin embargo, por día, la Costa vende más.

## 4. Barras de volumen

- Volumen de ventas por región
![alt text](barras_volumen_region.png)

La Sierra suma USD 266 792 y la Costa USD 247 784, una diferencia de solo USD 19 008 (3.7 puntos porcentuales) pese a que la Sierra tiene 56 días más. Las barras están ordenadas de mayor a menor, el eje Y dice "Ventas (USD)", usa separador de miles y arranca en cero.

- Volumen de ventas por sucursal
![alt text](barras_volumen_sucursal.png)

Guayaquil Centro lidera con USD 130 917 (25.44 %) y Cuenca cierra con USD 72 471 (14.08 %): la primera vende 1.8 veces lo que la última. Las dos sucursales de la Costa ocupan los dos primeros lugares. Las sucursales están ordenadas por magnitud para que el ranking se lea de inmediato sin comparar barra por barra, y son horizontales porque los nombres son largos y se leen sin rotarlos. Como todas tienen los mismos 56 días, aquí el volumen total y la venta media por día producen el mismo orden.

## 5. Pasteles

- **Pastel por región:** 

![alt text](pastel_dias_region.png)

Con solo 2 categorías sí se ve que la Sierra ocupa 60 % y la Costa 40 %, pero no aporta nada que las barras no den: las barras ya mostraban esa diferencia y además con el valor exacto en el eje. Su único mérito es transmitir la idea de "partes de un todo".

- **Pastel por sucursal:** 

![alt text](pastel_volumen_sucursal.png)

Con 5 categorías no permite comparar bien. Las porciones son 25.4 %, 22.7 %, 21.1 %, 16.7 % y 14.1 %; la mayor (Guayaquil Centro) y la segunda (Guayaquil Norte) difieren en solo 2.7 puntos, una diferencia que el ojo no distingue porque compara ángulos y áreas, no longitudes. En su lugar usaría las barras horizontales ordenadas de la sección 4, donde el ranking y las distancias entre sucursales se leen directamente.

## 6. Interpretación para gerencia

La Costa vende más por día (USD 2 212 vs. USD 1 588 de la Sierra, +39 %), aunque la Sierra tiene más días registrados (168 vs. 112) y por eso su volumen total es algo mayor (51.85 % vs. 48.15 %). La diferencia en el total se explica por la cantidad de sucursales, no por mejor desempeño. Gerencia debería evaluar el rendimiento por sucursal y por día y no el volumen bruto por región: las dos sucursales de Guayaquil son las más productivas (USD 2 338 y USD 2 087 por día) y Cuenca la menos (USD 1 294 por día). Con esto se pueden priorizar el refuerzo de inventario y personal en la Costa y revisar qué limita las ventas de Cuenca y Quito Sur.


## Checklist antes de entregar

- [X] Las tablas cierran en 280 y 1.0.
- [X] Los títulos dicen qué se muestra.
- [X] Los ejes tienen unidades.
- [X] Las barras arrancan en cero.
- [X] Las barras de sucursal están ordenadas y son horizontales.
- [X] El pastel de región tiene una frase de evaluación.
- [X] El pastel de sucursal tiene un diagnóstico.
- [X] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [X] El código corre desde la raíz del repositorio.
- [X] Los gráficos están guardados en `figuras/`.
