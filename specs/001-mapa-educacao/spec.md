# Mapa da educação de Salinas da Margarida

## Cenários de uso

1. Abrir o HTML no navegador e explorar as escolas por marcador ou na lista.
2. Buscar uma escola pelo nome ou código Inep e combinar a busca com o filtro de rede.
3. Alternar entre matrículas e Ideb por etapa e consultar a ficha de cada escola.

## Critérios de aceitação

- O HTML funciona offline e contém um marcador por escola ativa no Censo Escolar 2025 do município 2927309.
- O contorno municipal vem do IBGE. O mapa distingue posições identificadas, prováveis e pendentes.
- A ficha mostra nome, código Inep, rede, zona, matrículas, etapas e Ideb 2025 por etapa. A junção usa o código Inep.
- Uma nota ausente tem representação distinta de um número. A legenda acompanha a camada selecionada.
- A busca aceita grafia sem acentos, os filtros sincronizam mapa e lista, e a ficha representa a seleção atual ou o estado de busca vazia.
- Os indicadores exibidos têm fonte e ano identificáveis. Valores do QEdu só entram com origem verificável. A ficha oferece acesso à consulta no portal.

## Fontes e recorte

- Censo Escolar 2025, versão 2. As tabelas Escola e Matrícula foram cruzadas pelo código da escola, com o recorte de unidades em atividade. O total vem de `QT_MAT_BAS`. Algumas contagens por etapa ou modalidade podem se sobrepor. [Microdados do Inep](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar)
- Ideb 2025. As três planilhas por escola foram cruzadas pelo código Inep. A edição do mapa possui 8 notas nos anos iniciais, 4 nos anos finais e 1 no ensino médio. [Resultados do Inep](https://www.gov.br/inep/pt-br/areas-de-atuacao/pesquisas-estatisticas-e-indicadores/ideb/resultados/2005-2025)
- O contorno municipal é a geometria de Salinas da Margarida na API de malhas do IBGE. As posições são descritas na revisão geográfica. [Malha municipal em GeoJSON](https://servicodados.ibge.gov.br/api/v3/malhas/municipios/2927309?formato=application/vnd.geo+json)
- A consulta ao portal do QEdu retornou HTTP 403 e a API exigiu autenticação. Os indicadores exibidos nesta edição vêm do Inep. [API do QEdu](https://api.qedu.org.br/)

## Revisão visual do atlas

- O território é o elemento principal. A malha hexagonal de fundo usa a geometria do IBGE e uma paleta de paisagem ilustrativa.
- Cada escola com coordenada disponível tem um marcador interativo dentro do contorno.
- O mapa aceita zoom, deslocamento e recentralização. Em telas amplas, o minimapa indica a área em vista.
- A camada ativa recolore os marcadores e atualiza a legenda. A busca e o filtro de rede preservam as fichas e o conjunto original de dados.

## Revisão geográfica

- O arquivo `mapa-geografia.json` reúne a malha regional do IBGE, o recorte de costa do OpenStreetMap e 29 situações de localização associadas ao código Inep. As cores de terreno continuam ilustrativas.
- São 16 pontos vinculados a registros nomeados do CNEFE 2022 e 6 vinculados a objetos nomeados do OpenStreetMap. A ficha informa a fonte. As datas e a cobertura das bases limitam a verificação de mudanças de sede.
- Três pontos do CNEFE são prováveis por correspondência de tipo e endereço. Usam borda tracejada. As quatro escolas pendentes têm ficha e endereço na busca, com o motivo da pendência.
- O agrupamento visual em escalas amplas abre a lista das escolas próximas. A ficha de uma escola com coordenada pode centralizar a câmera no ponto registrado.
- O mapa abre na vista municipal de Salinas. O botão Região mostra a Baía de Todos-os-Santos e os municípios vizinhos como contexto. As escolas listadas e os marcadores nas duas vistas pertencem ao recorte de Salinas.
- A costa foi compilada de objetos `natural=coastline` no recorte −38,97 a −38,57 e −13,02 a −12,73. [© colaboradores do OpenStreetMap · ODbL](https://www.openstreetmap.org/copyright)

## Rótulos escolares

- As bandeiras identificam escola e unidade do indicador quando há espaço. Ao aproximar, mais nomes podem aparecer.
- A escola selecionada e a que recebe foco têm prioridade. Rótulos comuns cedem espaço quando interceptam outros marcadores ou grupos.
- A legenda identifica a unidade de medida e o ano. Os dados escolares e a posição dos marcadores continuam vinculados ao mesmo código Inep.

## Vias, localidades e infraestrutura

- A malha viária usa OSM. Estradas principais aparecem na visão regional e ruas locais de Salinas entram ao aproximar 1,7 vezes a escala municipal. O mapa incorpora 787 trechos após recorte e simplificação.
- Sete localidades vêm da camada Localidades do Brasil 2022 do IBGE e de pontos nomeados no OpenStreetMap. Os rótulos cedem espaço quando se sobrepõem.
- Biblioteca, internet e quadra declaradas como presentes no Censo entram nas bandeiras com espaço disponível a partir de três vezes a escala municipal. A legenda explica os símbolos e as fichas retêm todos os dados.

## Experimento visual Papercraft

- O mapa apresenta água fosca em azul-petróleo suave, relevo de papel na silhueta municipal e marcadores com bordas recortadas. Limites, vias, topônimos e marcadores continuam legíveis.
- Os painéis abrem com uma rotação curta pela borda direita. Com movimento reduzido, abrem imediatamente.
- A versão mantém os mesmos dados embutidos das 29 escolas e funciona a partir do HTML local, sem dependência de rede.
- Busca, ficha, seleção de camada, zoom e vista regional funcionam em tela de computador e de celular. O mapa continua aceitando teclado e arraste.
