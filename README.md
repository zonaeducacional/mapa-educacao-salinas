# Mapa da educação de Salinas da Margarida

Abra `mapa.html` no navegador para explorar as 29 escolas de Salinas da Margarida, Bahia. O HTML inclui os dados e funciona offline. O botão **Região** amplia a vista para a Baía de Todos-os-Santos.

As matrículas, a infraestrutura e o Ideb são do Inep, com referência a 2025. A lista inclui escolas com posição identificada, provável ou pendente. A ficha informa a fonte de localização. O QEdu permanece como referência de consulta.

Para regenerar o HTML, instale `openpyxl` no ambiente Python, obtenha o ZIP do Censo Escolar 2025, os três ZIPs de Ideb por escola com os nomes originais e o GeoJSON do município 2927309 nas fontes abaixo. O arquivo `mapa-geografia.json` inclui as demais camadas cartográficas.

```sh
python3 gerar_mapa.py CENSO.zip DIRETORIO_IDEB MALHA.geojson
```

[Censo Escolar](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar) · [Ideb por escola](https://www.gov.br/inep/pt-br/areas-de-atuacao/pesquisas-estatisticas-e-indicadores/ideb/resultados/2005-2025) · [Malhas do IBGE](https://servicodados.ibge.gov.br/api/docs/malhas?versao=3) · [Especificação e fontes](specs/001-mapa-educacao/spec.md)

As camadas derivadas do OpenStreetMap são © colaboradores do OpenStreetMap, sob a [Open Database License](https://www.openstreetmap.org/copyright).
