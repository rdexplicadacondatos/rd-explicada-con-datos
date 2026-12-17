"""Reproduce y comprueba los indicadores de FI-001 con la biblioteca estándar."""
import argparse
import csv
import hashlib
import io
import math
from pathlib import Path

DATOS = Path(__file__).resolve().parents[1] / "data"
ORIGEN = DATOS / "raw/poblacion_provincial_rd_2010_2022_ONE.csv"
PROCESADO = DATOS / "processed/fi001_indicadores_provinciales_2010_2022.csv"
# Transcripción cotejada el 17-12-2026, sin BOM y con saltos de línea LF.
HUELLA = "a872d5afe8e7703102bc054355053a1454f5f6df0daf88e1c3fb63d782bbe495"
BASE = ("provincia", "poblacion_2010", "poblacion_2022",
        "tasa_crecimiento_media_anual_2010_2022_one_pct")
CAMPOS = BASE + (
    "variacion_absoluta", "variacion_pct", "participacion_2010_pct",
    "participacion_2022_pct", "cambio_participacion_pp",
    "aporte_al_cambio_nacional_pct", "tasa_anual_aprox_12_anios_pct",
    "diferencia_tasa_aprox_vs_one_pp",
)


def leer(ruta, campos):
    texto = ruta.read_text(encoding="utf-8-sig")
    lector = csv.reader(io.StringIO(texto), strict=True)
    if next(lector, []) != list(campos):
        raise ValueError(f"{ruta.name}: encabezado inesperado")
    filas = {}
    for fila in lector:
        if len(fila) != len(campos) or not all(fila):
            raise ValueError(f"{ruta.name}: revisa la línea {lector.line_num}")
        nombre, *valores = fila
        if nombre in filas:
            raise ValueError(f"{ruta.name}: se repite {nombre}")
        filas[nombre] = valores
    if len(filas) != 32:
        raise ValueError(f"{ruta.name}: se esperaban 32 territorios")
    if campos == BASE and hashlib.sha256(texto.encode()).hexdigest() != HUELLA:
        raise ValueError("La transcripción cambió. Revisa el Cuadro 4 y la procedencia.")
    return filas


def calcular(filas):
    total10 = sum(int(v[0]) for v in filas.values())
    total22 = sum(int(v[1]) for v in filas.values())
    if (total10, total22) != (9445281, 10773983):
        raise ValueError("Totales nacionales inesperados")
    indicadores = {}
    for nombre, (inicio, fin, anual) in filas.items():
        a, b, tasa = int(inicio), int(fin), float(anual)
        diferencia = b - a
        p10, p22 = 100 * a / total10, 100 * b / total22
        aprox = 100 * ((b / a) ** (1 / 12) - 1)
        indicadores[nombre] = (
            a, b, tasa, diferencia, 100 * diferencia / a, p10, p22, p22 - p10,
            100 * diferencia / (total22 - total10), aprox, aprox - tasa,
        )
    return indicadores


def comparar(esperado, actual):
    distintos = esperado.keys() ^ actual.keys()
    if distintos:
        raise ValueError(f"Territorios distintos: {sorted(distintos)}")
    for nombre, valores in esperado.items():
        for campo, valor, dato in zip(CAMPOS[1:], valores, actual[nombre], strict=True):
            if isinstance(valor, int):
                coincide = int(dato) == valor
            else:
                coincide = math.isclose(float(dato), valor, rel_tol=0, abs_tol=1e-9)
            if not coincide:
                raise ValueError(f"{nombre}, {campo}: se esperaba {valor} y figura {dato}")


def comprobar_hallazgos(indicadores):
    filas = {n: dict(zip(CAMPOS[1:], v, strict=True)) for n, v in indicadores.items()}
    orden = sorted(filas, key=lambda n: filas[n]["variacion_absoluta"], reverse=True)
    cambios = [fila["cambio_participacion_pp"] for fila in filas.values()]
    if (sum(x > 0 for x in cambios), sum(x < 0 for x in cambios)) != (10, 22):
        raise ValueError("Revisa las participaciones nacionales")
    if min(f["variacion_absoluta"] for f in filas.values()) != 1585:
        raise ValueError("Revisa el crecimiento absoluto mínimo")
    s = filas["Santiago"]
    if (s["variacion_absoluta"], round(s["variacion_pct"], 2),
            round(s["cambio_participacion_pp"], 2)) != (111257, 11.55, -0.23):
        raise ValueError("Revisa los indicadores de Santiago")
    lider = max(filas, key=lambda n: filas[n]["variacion_pct"])
    crecimiento = filas[lider]["variacion_pct"]
    if (lider, round(crecimiento, 2), round(crecimiento / (100 * 1328702 / 9445281), 2)) != (
            "La Altagracia", 63.27, 4.50):
        raise ValueError("Revisa el crecimiento porcentual de La Altagracia")
    if orden[:3] != ["Santo Domingo", "La Altagracia", "San Cristóbal"]:
        raise ValueError("Revisa el orden de los tres mayores aumentos")
    suma = sum(filas[n]["variacion_absoluta"] for n in orden[:3])
    if suma != 686966 or round(100 * suma / 1328702, 2) != 51.70:
        raise ValueError("Revisa la concentración del aumento nacional")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exportar", type=Path, help="Crear un CSV nuevo sin sobrescribir")
    args = parser.parse_args()
    try:
        esperado = calcular(leer(ORIGEN, BASE))
        comprobar_hallazgos(esperado)
        if args.exportar:
            with args.exportar.open("x", encoding="utf-8-sig", newline="") as archivo:
                escritor = csv.writer(archivo, lineterminator="\n")
                escritor.writerow(CAMPOS)
                for nombre in sorted(esperado):
                    escritor.writerow((nombre, *esperado[nombre]))
            print(f"Indicadores recalculados en {args.exportar}")
        comparar(esperado, leer(PROCESADO, CAMPOS))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Error: {error}\n")
    print("Verificados los dos CSV, los 32 territorios y los ocho indicadores derivados.")
    print("2010: 9,445,281 | 2022: 10,773,983 | Aumento: 1,328,702 (14.07 %)")
    print("Santiago: −0.23 p. p. | La Altagracia: +63.27 % | Tres provincias: 51.70 %")
    print("El control local utiliza la transcripción cotejada. No consulta la ONE en línea.")


if __name__ == "__main__":
    main()
