# Portfólio de geoprocessamento — Joel Feitosa

Engenheiro florestal com atuação em geoprocessamento, cadastro territorial, QGIS, QField e automação GIS.

Este repositório reúne uma demonstração técnica de validação de registros cadastrais. Os dados e identificadores são inteiramente fictícios. O exemplo não reproduz dados ou código de clientes, projetos profissionais ou de instituições.

## Validação de vínculos cadastrais

Em um cadastro territorial, cada unidade deve estar associada a uma edificação existente e ao lote correspondente. O script `validar_vinculos.py` recebe duas tabelas CSV, verifica a consistência dos vínculos e gera um relatório das unidades analisadas.

Verificações:
- Identificadores de unidade ou edificação ausentes;
- Edificação inexistente;
- Identificadores de edificação duplicados (vínculo ambíguo);
- Identificador de unidade duplicado;
- Divergência de lote entre a unidade e a edificação.

### Executar

Requer Python 3.10 ou superior, sem dependências externas.

```bash
python validar_vinculos.py --unidades dados/unidades.csv --edificacoes dados/edificacoes.csv --saida relatorios/validacao.csv
python -m unittest discover -s tests -v
```

A execução dos dados demonstrativos gera um relatório CSV e exibe uma contagem de registros consistentes e pendentes. A validação aborda integridade referencial; não avalia geometria, precisão posicional ou conformidade legal.

### Estrutura dos dados

| Arquivo | Campos |
|---|---|
| edificacoes.csv | id_edificacao, id_lote |
| unidades.csv | id_unidade, id_edificacao, id_lote |
| validacao.csv | id_unidade, id_edificacao, id_lote, status, motivos |

O mesmo raciocínio pode apoiar conferências em um projeto QGIS com tabelas exportadas de um GeoPackage. O relatório permite localizar os registros a revisar antes de qualquer alteração na base.

## Contato profissional

[Joel Feitosa no LinkedIn](https://www.linkedin.com/in/joel-feitosa/)
