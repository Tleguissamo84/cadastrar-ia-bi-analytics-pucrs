# Cadastrar.IA BI e Analytics

## Resultados consolidados da Fase 2

Esta é a edição editorial de 10/12/2026. A consolidação dos resultados permanece datada de 09/12/2026; nenhum indicador, previsão ou estado documental foi alterado nesta edição.

O painel reúne a avaliação documental das dez peças e dois estudos externos de previsão. A seção **Resultados consolidados**, aberta por padrão, apresenta os cenários aprovados. As outras seis seções são identificadas como **Histórico de 26/11/2026**.

A completude global no cenário conservador é 8,33% em A e 89,08% em B, com limites hipotéticos de 10,00% e 91,67%. Os quatro blocos mantêm pesos iguais. A consistência utiliza o catálogo original de 1.040 testes e deve ser interpretada junto com a cobertura. O catálogo adicional não foi somado ao original. Os resultados conservadores não encerram o protocolo estrito nem transformam informação desconhecida em informação confirmada.

O estudo principal preserva o alvo de unidades, as 13 semanas de teste e as três previsões da entrega original. O complemento acrescenta sazonal de 52 semanas, WAPE e intervalos. A média de quatro semanas tem WAPE de 15,12%; as bandas de 80% e 95% cobrem ambas 10/13 observações. A cobertura nominal não é garantida. A seleção retrospectiva adicional usa oito origens avaliáveis antes das 26 semanas de calibração; o alpha reobtido permanece 1.

O estudo complementar usa códigos distintos em 24 semanas como proxy externa da amplitude de manutenção de catálogo. Não mede cadastros ou revisões realizados no Cadastrar.IA. Seus erros não são diretamente comparáveis aos de unidades.

## Registros documentais e limites

As 39 entradas permanecem preservadas: 19 limitações documentais aceitas; nove registros de aplicabilidade do forro; oito registros específicos de conferência documental em B; dois registros de identificação de marcas em A; uma condição metodológica futura.

Os 19 registros marcados como dependência do estudante incluem uma confirmação humana já fornecida, relativa à passadoria de uma peça. As outras 18 questões são possibilidades de aprofundamento documental e não condições administrativas para submeter o cenário conservador aprovado. As marcações originais foram preservadas.

Ausência, ilegibilidade, conflito, declaração humana e não aplicabilidade mantêm seus significados. A etiqueta desgastada de uma das peças continua sendo um caso de informação incompleta. O forro é complementar e não altera o indicador global. Nenhuma leitura incerta foi encerrada por suposição.

## Arquitetura e ferramentas utilizadas

O processamento utiliza Python, pandas e NumPy, com CSV e JSON como formatos de intercâmbio. O pipeline preditivo original utiliza scikit-learn; o complemento de 13 semanas emprega álgebra linear NumPy equivalente às previsões originais. Há figuras produzidas em Matplotlib e figuras SVG/PNG preparadas com Node.js e sharp. O dashboard utiliza HTML, CSS e JavaScript e é hospedado no GitHub Pages. O notebook distribuído exibe o mesmo HTML por IPython.

GitHub Pages com HTML, CSS e JavaScript é apresentado na Aula 8, página 19 dos slides; bibliotecas Python para exploração e modelagem são discutidas na Aula 7. Não há registro de execução deste projeto no Google Colab ou no Power BI. A documentação identifica os ambientes efetivamente utilizados.

## Examinar e reproduzir

Abra `docs/index.html` em navegador com JavaScript. O HTML funciona offline, incorpora somente agregados e não faz requisições externas. O notebook `Painel_Publico.ipynb` utiliza o mesmo HTML. Sem JavaScript, a identificação da edição continua visível e a página informa a necessidade de habilitá-lo para navegar pelos resultados.

```powershell
python -B painel/gerar.py
python -B testes/auditar.py
```

Esses comandos regeneram a apresentação dos agregados distribuídos e conferem seu manifesto. Não treinam modelos. O script `codigo/uci/complementar_13.py` é a rotina preservada de reprodução do experimento de unidades; sua execução não é necessária para consultar os resultados desta edição. As entradas e saídas agregadas estão em `dados/uci` e `dados/refacao/experimento_unidades_13`.

A reprodução documental integral depende do acervo privado autorizado. Fotografias, etiquetas, localizadores por peça, faturas, identificadores de clientes e a base transacional bruta não fazem parte deste repositório. As instruções de reprodução privada e o histórico de integração acompanham o pacote acadêmico.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| docs/index.html | Dashboard publicado e versão autônoma offline. |
| painel | Gerador, modelo HTML, CSS e JavaScript. |
| dados/documental.json | Agregados históricos de 26/11, com os estados originais. |
| dados/refacao.json | Cenários documentais aprovados e resultados dos dois experimentos externos. |
| dados/uci | Proveniência e agregados do experimento original de unidades. |
| dados/refacao/experimento_unidades_13 | Previsões, métricas, calibração e intervalos do complemento de 13 semanas. |
| codigo/documental e codigo/uci | Rotinas de preparação, análise e reprodução. |
| testes | Auditoria da lista fechada, segurança, integridade e navegação. |
| MANIFESTO_SHA256.json | Hashes dos arquivos desta edição, sem incluir o próprio manifesto. |

## Registro histórico

A edição de 26/11/2026 permanece no histórico Git. Nela, o protocolo estrito não apresentava percentual global consolidado; os valores nulos e os rótulos dessa execução continuam preservados em `dados/documental.json`. As seções históricas do painel mostram esse recorte e não substituem o cenário conservador adicional da seção atual.

A publicação acadêmica foi autorizada pelo titular e concluída em 09/12/2026, no commit `5a308aa44d028bc31cf4710f6af85ab771846fe6`. Esta edição modifica exclusivamente a redação e a apresentação dos materiais, preservando essa versão e seus resultados.

## Publicação e atribuição

Repositório: https://github.com/Tleguissamo84/cadastrar-ia-bi-analytics-pucrs

Dashboard: https://tleguissamo84.github.io/cadastrar-ia-bi-analytics-pucrs/

A autorização de publicação acadêmica não concede licença aberta ao código autoral nem amplia direitos de uso ou redistribuição. A atribuição dos dados UCI, as licenças das dependências e as restrições do acervo documental estão em [DIREITOS_E_ATRIBUICAO.md](DIREITOS_E_ATRIBUICAO.md). Os controles e o histórico de publicação estão em [AUDITORIA_PUBLICACAO.md](AUDITORIA_PUBLICACAO.md).
