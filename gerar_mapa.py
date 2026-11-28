"""Gera o HTML autônomo com as bases de 2025 do Inep e a malha do IBGE."""

import argparse
import csv
import io
import json
from pathlib import Path
from zipfile import ZipFile

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
MUNICIPALITY = '2927309'
NETWORKS = {'1': 'Federal', '2': 'Estadual', '3': 'Municipal', '4': 'Privada'}
ZONES = {'1': 'Urbana', '2': 'Rural'}
STAGES = {
    'QT_MAT_INF': 'Educação infantil',
    'QT_MAT_FUND_AI': 'Fundamental · anos iniciais',
    'QT_MAT_FUND_AF': 'Fundamental · anos finais',
    'QT_MAT_MED': 'Ensino médio',
    'QT_MAT_EJA': 'EJA',
    'QT_MAT_PROF': 'Educação profissional',
}
FACILITIES = {
    'IN_AGUA_POTAVEL': 'Água potável',
    'IN_INTERNET': 'Internet',
    'IN_BIBLIOTECA': 'Biblioteca',
    'IN_QUADRA_ESPORTES': 'Quadra de esportes',
}
IDEBS = {'initial': 'anos_iniciais', 'final': 'anos_finais', 'secondary': 'ensino_medio'}


def census_rows(source, table):
    if source.suffix.lower() == '.csv':
        with source.open(encoding='cp1252', newline='') as stream:
            yield from csv.DictReader(stream, delimiter=';')
        return
    with ZipFile(source) as archive:
        member = next(name for name in archive.namelist() if f'/Tabela_{table}_2025_' in name)
        with io.TextIOWrapper(archive.open(member), encoding='cp1252', newline='') as stream:
            yield from csv.DictReader(stream, delimiter=';')


def census_schools(source, enrollment_source):
    schools = {}
    for row in census_rows(source, 'Escola'):
        if row['CO_MUNICIPIO'] != MUNICIPALITY or row['TP_SITUACAO_FUNCIONAMENTO'] != '1':
            continue
        code = row['CO_ENTIDADE']
        if row['NU_ANO_CENSO'] != '2025' or code in schools:
            raise ValueError(f'Ano ou código Inep inválido na escola {code}')
        schools[code] = {
            'id': code,
            'name': row['NO_ENTIDADE'].strip(),
            'network': NETWORKS[row['TP_DEPENDENCIA']],
            'zone': ZONES[row['TP_LOCALIZACAO']],
            'facilities': {label: {'0': 'Não', '1': 'Sim'}.get(row[field]) for field, label in FACILITIES.items()},
            'enrollment': None,
            'stages': {},
        }
    if not schools:
        raise ValueError(f'Nenhuma escola ativa encontrada no município {MUNICIPALITY}')
    matched = set()
    for row in census_rows(enrollment_source, 'Matricula'):
        code = row['CO_ENTIDADE']
        if row['CO_MUNICIPIO'] != MUNICIPALITY or code not in schools:
            continue
        if row['NU_ANO_CENSO'] != '2025' or code in matched:
            raise ValueError(f'Ano ou código Inep inválido na tabela de matrículas: {code}')
        matched.add(code)
        schools[code]['enrollment'] = int(row['QT_MAT_BAS']) if row['QT_MAT_BAS'] else None
        schools[code]['stages'] = {
            label: int(row[field]) for field, label in STAGES.items() if int(row[field] or 0) > 0
        }
    return schools


def ideb_scores(source):
    with ZipFile(source) as archive:
        member = next(name for name in archive.namelist() if name.endswith('.xlsx'))
        book = load_workbook(io.BytesIO(archive.read(member)), read_only=True, data_only=True)
    try:
        rows = iter(book.active.values)
        header = next(row for row in rows if 'Código da Escola' in row)
        city = header.index('Código do Município')
        code = header.index('Código da Escola')
        score = next(i for i, value in enumerate(header) if str(value).startswith('IDEB\n2025\n'))
        found = {}
        for row in rows:
            if str(row[city]) != MUNICIPALITY:
                continue
            value = row[score]
            school = str(row[code])
            if school in found:
                raise ValueError(f'Código Inep repetido no Ideb: {school}')
            found[school] = value if isinstance(value, (int, float)) else None
        return found
    finally:
        book.close()


def build(census, enrollment_source, ideb_dir, boundary, output):
    schools = census_schools(census, enrollment_source)
    for metric, filename in IDEBS.items():
        scores = ideb_scores(ideb_dir / f'divulgacao_{filename}_escolas_2025.zip')
        for code, school in schools.items():
            school[metric] = scores.get(code)
    geometry = json.loads(boundary.read_text())['features'][0]['geometry']
    rings = geometry['coordinates']
    if geometry['type'] == 'MultiPolygon':
        rings = [ring for polygon in rings for ring in polygon]
    data = {'schools': sorted(schools.values(), key=lambda school: school['name'].casefold()), 'rings': rings}
    write_map(data, output)


def write_map(data, output):
    geography = json.loads((ROOT / 'mapa-geografia.json').read_text(encoding='utf-8'))
    unknown_codes = set(geography['locations']) - {school['id'] for school in data['schools']}
    if unknown_codes:
        raise ValueError(f'Códigos Inep geográficos ausentes no Censo: {sorted(unknown_codes)}')
    longitudes, latitudes = zip(*(point for ring in data['rings'] for point in ring))
    for code, location in geography['locations'].items():
        coordinate = location.get('coordinate')
        status = location['status']
        if status == 'pending' and coordinate is None:
            continue
        if (status not in {'named', 'approximate'} or not location.get('url')
                or not isinstance(coordinate, list) or len(coordinate) != 2
                or not all(type(value) in {float, int} for value in coordinate)):
            raise ValueError(f'Registro geográfico inválido na escola {code}')
        lon, lat = coordinate
        if not (min(longitudes) <= lon <= max(longitudes) and min(latitudes) <= lat <= max(latitudes)):
            raise ValueError(f'Longitude/latitude fora da malha municipal na escola {code}')
    data = {**data, **geography}
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    template = (ROOT / 'mapa.template.html').read_text(encoding='utf-8')
    output.write_text(template.replace('__DATA__', payload), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('censo', type=Path, help='ZIP dos microdados ou CSV da tabela de escolas')
    parser.add_argument('--matriculas', type=Path, help='CSV da tabela de matrículas quando o censo for fornecido em CSV')
    parser.add_argument('diretorio_ideb', type=Path, help='Diretório com os três ZIPs do Ideb')
    parser.add_argument('malha', type=Path, help='GeoJSON do município')
    parser.add_argument('--saida', type=Path, default=ROOT / 'mapa.html')
    args = parser.parse_args()
    if args.censo.suffix.lower() == '.csv' and args.matriculas is None:
        parser.error('--matriculas é obrigatório quando o Censo é fornecido em CSV')
    build(args.censo, args.matriculas or args.censo, args.diretorio_ideb, args.malha, args.saida)
