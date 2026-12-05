# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_diarias.csv en `ventas`
#         Pista: read.csv("data/ventas_diarias.csv")
# ---------------------------------------------------------------------------
library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)

guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}

ventas <- read.csv("data/ventas_diarias.csv")


# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
#         Pista: count(region) |> mutate(prop = n / sum(n))
#         Verifica que las absolutas suman 280 y las relativas 1.0.
# ---------------------------------------------------------------------------
dias_region <- ventas |> count(region) |> mutate(prop = n / sum(n))
dias_suc <- ventas |> count(sucursal) |> mutate(prop = n / sum(n))

print(dias_region)
print(dias_suc)
cat("Suma absolutas región:", sum(dias_region$n), " relativas:", sum(dias_region$prop), "\n")
cat("Suma absolutas sucursal:", sum(dias_suc$n), " relativas:", sum(dias_suc$prop), "\n")


# ---------------------------------------------------------------------------
# TODO 3: barras de días por región
#         - geom_col() con reorder(region, -n)
#         - labs(title, x = "Región", y = "Días registrados")
#         - escala desde cero: scale_y_continuous(limits = c(0, 200))
#         - guardar con guardar(p, "barras_dias_region")
# ---------------------------------------------------------------------------
p3 <- ggplot(dias_region, aes(x = reorder(region, -n), y = n)) +
  geom_col(fill = AZUL) +
  scale_y_continuous(limits = c(0, 200)) +
  labs(title = "Días registrados por región",
       x = "Región", y = "Días registrados")
guardar(p3, "barras_dias_region")


# ---------------------------------------------------------------------------
# TODO 4: barras de días por sucursal
#         - horizontales: aes(x = n, y = reorder(sucursal, n)) + geom_col()
#         - x = "Días registrados", y = NULL
#         - scale_x_continuous(limits = c(0, 60))
#         - guardar "barras_dias_sucursal"
# ---------------------------------------------------------------------------
p4 <- ggplot(dias_suc, aes(x = n, y = reorder(sucursal, n))) +
  geom_col(fill = AZUL) +
  scale_x_continuous(limits = c(0, 60)) +
  labs(title = "Días registrados por sucursal",
       x = "Días registrados", y = NULL)
guardar(p4, "barras_dias_sucursal")


# ---------------------------------------------------------------------------
# TODO 5: volumen por región y por sucursal
#         Pista: group_by(region) |> summarise(ventas = sum(ventas))
#                group_by(sucursal) |> summarise(ventas = sum(ventas))
#         Calcula también la venta media por día (volumen / días).
# ---------------------------------------------------------------------------
vol_region <- ventas |>
  group_by(region) |>
  summarise(ventas = sum(ventas), dias = n()) |>
  mutate(media = ventas / dias, prop = ventas / sum(ventas))

vol_suc <- ventas |>
  group_by(sucursal) |>
  summarise(ventas = sum(ventas), dias = n()) |>
  mutate(media = ventas / dias, prop = ventas / sum(ventas))


# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
#         - por región: geom_col(), eje Y "Ventas (USD)",
#           escala desde cero y labels = label_comma().
#         - por sucursal: horizontales y ordenadas por magnitud,
#           eje X "Ventas (USD)".
#         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
# ---------------------------------------------------------------------------
p6a <- ggplot(vol_region, aes(x = reorder(region, -ventas), y = ventas)) +
  geom_col(fill = AZUL) +
  scale_y_continuous(limits = c(0, NA), labels = label_comma()) +
  labs(title = "Volumen de ventas por región",
       x = "Región", y = "Ventas (USD)")
guardar(p6a, "barras_volumen_region")

p6b <- ggplot(vol_suc, aes(x = ventas, y = reorder(sucursal, ventas))) +
  geom_col(fill = AZUL) +
  scale_x_continuous(limits = c(0, NA), labels = label_comma()) +
  labs(title = "Volumen de ventas por sucursal",
       x = "Ventas (USD)", y = NULL)
guardar(p6b, "barras_volumen_sucursal")


# ---------------------------------------------------------------------------
# TODO 7: pastel de región (2 categorías)
#         - geom_col(width = 1) + coord_polar("y") + theme_void()
#         - etiquetas con percent(prop, accuracy = 0.1) y geom_text()
#         - guardar "pastel_dias_region"
#         - En el informe: ¿aporta algo frente a las barras?
# ---------------------------------------------------------------------------
p7 <- ggplot(dias_region, aes(x = "", y = prop, fill = region)) +
  geom_col(width = 1, color = "white") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white") +
  coord_polar("y") +
  scale_fill_manual(values = c(AZUL, ORO)) +
  labs(title = "Proporción de días registrados por región", fill = "Región") +
  theme_void()
guardar(p7, "pastel_dias_region")


# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (5 categorías)
#         - mismo esquema, con la participación por volumen
#         - guardar "pastel_volumen_sucursal"
#         - En el informe: ¿se distingue la porción mayor de la segunda?
# ---------------------------------------------------------------------------
p8 <- ggplot(vol_suc, aes(x = "", y = prop, fill = sucursal)) +
  geom_col(width = 1, color = "white") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5)) +
  coord_polar("y") +
  labs(title = "Participación en el volumen de ventas por sucursal",
       fill = "Sucursal") +
  theme_void()
guardar(p8, "pastel_volumen_sucursal")


# ---------------------------------------------------------------------------
# TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
#         Pista: print(...) y cat("Listo: revisa los gráficos en figuras/\n")
# ---------------------------------------------------------------------------
print(dias_region)
print(dias_suc)
print(vol_region)
print(vol_suc)

cat("Listo: revisa los gráficos en figuras/\n")