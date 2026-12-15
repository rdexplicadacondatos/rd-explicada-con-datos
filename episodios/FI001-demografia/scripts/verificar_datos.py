"""Controles reproducibles mínimos de FI-001 (solo biblioteca estándar)."""
from pathlib import Path
import csv

CARPETA = Path(__file__).resolve().parents[1]
RUTA = CARPETA / 'data' / 'raw' / 'poblacion_provincial_rd_2010_2022_ONE.csv'
with RUTA.open('r', encoding='utf-8-sig', newline='') as f:
    filas = list(csv.DictReader(f))

assert len(filas) == 32, f'Se esperaban 32 territorios; hay {len(filas)}'
assert len({f['provincia'] for f in filas}) == 32, 'Provincias duplicadas'
p10 = sum(int(f['poblacion_2010']) for f in filas)
p22 = sum(int(f['poblacion_2022']) for f in filas)
assert p10 == 9445281, f'Total 2010 inesperado: {p10}'
assert p22 == 10773983, f'Total 2022 inesperado: {p22}'
assert all(int(f['poblacion_2022']) > int(f['poblacion_2010']) for f in filas), 'Hay territorios sin crecimiento absoluto'

r10 = {f['provincia']: int(f['poblacion_2010']) for f in filas}
r22 = {f['provincia']: int(f['poblacion_2022']) for f in filas}
por_share = [(p, r22[p]/p22 - r10[p]/p10) for p in r10]
ganan = sum(delta>0 for _,delta in por_share)
pierden = sum(delta<0 for _,delta in por_share)
assert (ganan,pierden)==(10,22), f'Participaciones inesperadas: {(ganan,pierden)}'
assert (r10['La Altagracia'],r22['La Altagracia'])==(273210,446060)
claves=['Santo Domingo','La Altagracia','San Cristóbal']
aumento=sum(r22[p]-r10[p] for p in claves)
assert aumento == 686966, f'Concentración inesperada: {aumento}'

print('Control superado: 32 territorios, totales, 10/22 participaciones y tres provincias.')
print(f'2010={p10:,}, 2022={p22:,}, incremento={p22-p10:,}')
print(f'Concentración de tres provincias: {aumento:,} ({100*aumento/(p22-p10):.2f}%)')
print('Advertencia: estos controles NO sustituyen el cotejo con la fuente original.')
