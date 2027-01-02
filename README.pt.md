# Text Anchor Review — Uma biblioteca leve de correspondência exata que complementa a busca aproximada

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Versão MIT 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [Site oficial](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**Complementar a busca aproximada. Verificar com exatidão. Em caso de dúvida, manter em espera.**

Encontre candidatos promissores com as ferramentas de busca ou IA que você já usa. Antes de confirmar e salvar, verifique o texto literal e a posição na fonte preservada, inclusive após revisões do documento. Mantenha candidatos incertos sem confirmação, em vez de adivinhar ou descartá-los.

Text Anchor Review é uma biblioteca Python leve para essa verificação final. Com os snapshots original e alvo e um registro de emissão confiável preservado de forma independente, ela verifica o texto literal, a posição, a unicidade e a consistência do registro de acordo com seu contrato definido.

- **Preservar a flexibilidade da busca:** RapidFuzz, `difflib` do Python, extração por IA (como LangExtract) ou RAG podem localizar candidatos. A biblioteca complementa essas ferramentas, não as substitui.
- **Confirmar ou manter em espera (HOLD):** confirmar posições locais somente quando as condições exatas forem atendidas; candidatos ambíguos, alterados ou não verificados ficam para avaliação posterior. HOLD não é um julgamento sobre a veracidade da informação.
- **Leve:** wheel MIT alpha de 11.398 bytes, zero dependências externas em tempo de execução, sem serviço externo de IA nem chave de API. (0.1.0a4)

Modelos matemáticos e verificação formal condicional dão suporte a regras selecionadas de confirmação e propriedades de terminação de algoritmos internos. Não é uma prova completa da implementação Python verificada por máquina. Consulte o contrato e as limitações abaixo e decida se atende à sua aplicação. As ferramentas citadas são exemplos, não alegações de integração oficial ou recomendação. O fluxo sugerido preserva a amplitude da descoberta e aplica verificações rigorosas onde necessário; não implica que verificações exatas sejam sempre inadequadas em etapas anteriores. Não verifica a verdade semântica nem autentica fontes.

## Manter a ambiguidade em espera e delegar a decisão

HOLD é um resultado legítimo de revisão, não uma falha. Não confirmar uma afirmação ainda não resolvida; encaminhar o motivo e as evidências disponíveis. Uma pessoa, IA ou outro sistema pode decidir, obter informações adicionais e revisar novamente. A aplicação chamadora controla esse processo; não há garantia de execução automática nem de resposta correta. Limites de recursos podem impedir evidências parciais.

Sem posição exata confirmada, preservar o estado e não inventar um deslocamento. Divergência, incerteza ou limite não determinam a verdade.

## Pontos fortes e limites

| Ponto forte | Limitação ou fora do escopo |
| --- | --- |
| Igualdade literal caractere por caractere | Busca difusa, variações ortográficas, paráfrases |
| Posições locais exatas de caracteres | Compreensão semântica |
| Relocalização condicional entre snapshots revisados | Rastrear âncora cujo contexto exato original mudou |
| Contagem completa de ocorrências sobrepostas | Adivinhar o candidato pretendido entre ambiguidades |
| Comparar identificadores de fonte, hash de snapshot e registro de emissão confiável | Autenticar fontes, provar afirmações ou estabelecer a verdade |

## Etapas do processo

1. **Descoberta:** busca aproximada, extração por IA ou RAG encontra candidatos com amplitude e flexibilidade.
2. **Após a descoberta:** o chamador verifica a seleção pretendida no original e mantém o registro confiável de emissão de forma independente.
3. **Verificação final:** antes de confirmar e salvar, comparar o registro enviado com o snapshot alvo de acordo com o contrato exato.
4. **Confirmar ou HOLD:** confirmar posições locais que atendam ao contrato; manter candidatos ambíguos, alterados, desconhecidos ou além do orçamento sem confirmação para julgamento posterior.

## Quando usar

- Deep research e RAG: conferir posições locais de citações em texto preservado.
- Gestão de citações e fontes: comparar campos de identidade e hashes locais.
- Revisão documental e auditoria: relocalizar contexto único e inalterado ou deixar em espera.

Não é motor de busca difusa, modelo de similaridade semântica, verificador de fatos, serviço de autenticação de fontes ou busca universal de substrings de alta velocidade. Para correspondência simples em um documento, a biblioteca padrão do Python pode bastar.

## Instalação

Requer Python 3.12 ou 3.13. 0.1.0a4 é uma prévia alpha MIT, sem mudanças de comportamento em execução desde 0.1.0a3. Use o wheel ou arquivo de fontes fornecido em ambiente isolado. Distribuição: `yuji-text-anchor-review`; importação: `text_anchor_review`. Baixe wheel ou distribuição de fontes completa na [versão 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4). 

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## Exemplo: descoberta ampla, confirmação rigorosa

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

Saída esperada:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

O chamador deve garantir que identidade da fonte, texto simples extraído e registro de emissão confiável sejam adequados e independentemente confiáveis. Nunca derive o registro confiável do candidato enviado. A biblioteca não busca URLs, autentica autores ou fornece repositório de confiança.

## Contrato e limites

`Source` identifica URL/identificador solicitado, URL/identificador real e escopo de extração. `Snapshot` contém texto simples não vazio e imutável e seu SHA-256 local. `Session.issue(lo, hi, pad=32)` emite um registro de prova versionado. Intervalos são semiabertos em índices de strings Python (pontos de código Unicode, não bytes ou grafemas).

Use `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)` para comparação da emissão independente e limites de recursos. O nível inferior `locate(proof)` verifica prova local canônica, mas não se intervalo/pad são a seleção emitida independentemente, nem impõe esses limites.

Corpo inalterado da mesma fonte mantém a seleção original. Caso contrário, o contexto exato original precisa ser único no original e alvo, e o termo selecionado deve corresponder exatamente. Não há normalização, correção de espaços ou busca difusa.

| Resultado | Significado |
| --- | --- |
| SAME_BODY | Mesmo corpo original e seleção |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | Contexto exato único; posição local confirmada |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | Contexto insuficiente ou ambíguo |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | Contexto exato original não encontrado |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | Identidade da fonte ou alvo não verificados |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | Registro de emissão independente divergente ou limites excedidos |

Tipos/intervalos fora do contrato podem lançar exceções. Limites de caracteres não são limites gerais de tempo CPU/RSS e não abrangem aquisição anterior ou criação de snapshots. Exceções, estados não confirmatórios e entradas ausentes devem ser considerados não confirmados, não evidências de falsidade.

**Correspondência exata não é verdade semântica nem prova de procedência.** Se um contexto idêntico foi copiado para outro lugar enquanto o referente pretendido mudou, a relocalização local ainda pode funcionar. Não há garantia de checagem de assinatura, autenticidade de fonte, apoio a afirmação, segurança para todas as entradas ou identidade semântica.

## Filosofia: segurança e terminação são distintas

Text Anchor Review surgiu da pesquisa de um motor de deep research desenvolvido de forma independente para descoberta musical e geração de playlists.

- **Segurança (evitar confirmações incorretas):** definir quais condições justificam confirmar; quando não for possível estabelecê-las, HOLD.
- **Terminação:** o motor de origem usa dois critérios alternativos de convergência: natural, avaliada pelo progresso da exploração e novas descobertas, e matemática, baseada em condições de encerramento matematicamente definidas.

A política do motor é uma regra OU: **STOP quando a convergência natural ou matemática for estabelecida.** Uma única rodada sem novas descobertas, uma fonte indisponível ou um HOLD individual não constituem, isoladamente, evidência de convergência.

**Manter em espera quando houver dúvida; encerrar quando a convergência for estabelecida.**

Esse é o contexto de desenvolvimento, não uma funcionalidade deste pacote. Text Anchor Review verifica localmente com exatidão e produz resultados HOLD; não decide se a pesquisa inteira convergiu. As propriedades de terminação de correspondência interna sobre texto finito constituem um tema separado de verificação matemática condicional, descrito a seguir. Outras bibliotecas independentes estão em pesquisa e desenvolvimento.

## Verificação formal — o que foi estabelecido

Modelos matemáticos, condições verificadas por máquina e testes de regressão independentes fundamentam a verificação exata. É **verificação formal parcial e condicional**, não prova completa verificada por máquina da biblioteca Python. A implementação central do MIT 0.1.0a4 é idêntica byte a byte à examinada.

| Área | Evidência e escopo |
| --- | --- |
| Correção, completude e unicidade | Condições de modelo para correspondência local exata, relocalização única de contexto e estados mutuamente exclusivos de confirmação/HOLD, sob o contrato |
| Terminação interna e contagem de ocorrências | Lemas locais KMP de comprimento finito arbitrário, invariantes de prefixo/retrocesso, partição de janelas e controle abstrato verificados com Z3; composição por indução matemática. Limites de complexidade condicionais; sem limite linear incondicional para busca mista |
| Correspondência com código Python | Caminhos reais selecionados derivados da AST e transições de laços, refinamento limitado com primitivas explicitamente assumidas e inicialização válida |
| Contraexemplos e regressão | Mutações deliberadas e saídas independentes; 4.227.552 execuções normais em Python 3.12/3.13 sem divergências observadas. Teste finito não prova todas as entradas |

Verificação inicial: 117 obrigações, condição negada 92 UNSAT, 23 SAT (alcançabilidade ou controles de contraexemplos), 2 UNKNOWN. Para comprimento geral, 54 obrigações locais UNSAT, quatro adicionais de controle abstrato verificadas por cláusulas de Horn restritas. Caminhos de saída AST selecionados: 20 UNSAT, 40 SAT (incluindo alcançabilidade e mutações), 1 UNKNOWN. Refinamento de busca/controle no código: 51 UNSAT (46 não vacuosas, cinco caminhos inalcançáveis), 17 SAT (16 mutações detectadas, uma hipótese abstrata ausente). Esses grupos não são números de provas somáveis. UNSAT significa que a condição negada é insatisfatível no modelo e hipóteses; SAT e UNKNOWN não são sucessos de prova. Testemunhas concretas validaram algumas hipóteses; solucionador e modelo fazem parte da base confiável.

**Limitações:** texto válido imutável, Source/Snapshot/Session inicializados corretamente, registros confiáveis mantidos independentemente, semântica assumida de funções internas Python, Unicode, arrays, expressões regulares, hashing e caches; recursos finitos disponíveis. Não estabelecidas equivalência completa implementação/VM, correção geral da tradução AST, verificação independente de núcleo de cada objeto de prova, nem limites incondicionais de pior caso. Não prova ausência de colisões SHA-256, autenticidade, identidade semântica ou verdade. Não afirma que bibliotecas concorrentes careçam de verificação formal.

## Medições e ressalvas

Wheel MIT alpha 0.1.0a4: 11.398 bytes (cerca de 11 KB); distribuição completa de fontes 22.413 bytes. Zero dependências externas de execução, sem serviço IA externo nem chave API. Pré-lançamento; licença a3 permanece inalterada.

Regressão anterior de mesmo contrato: 4.227.552 execuções normais CPython 3.12/3.13 sem discrepâncias observadas (2.113.776 por interpretador, não 4,2 milhões de documentos reais distintos). Entradas sintéticas, referências independentes, adulteração de emissão e contraexemplos. Verificações sob hipóteses explícitas; implementação completa e primitivas não provadas universalmente.

Carga sintética de repetição densa: 65.536 caracteres repetidos, 64.513 ocorrências alvo sobrepostas, **contagem integral** e mesma saída completa de laço sobreposto simples de `str.find` da biblioteca padrão:

| Ambiente | Biblioteca / padrão, medianas |
| --- | --- |
| Python 3.12 (anterior) | 16,90 / 217,69 ms |
| Python 3.13 (anterior) | 15,93 / 165,82 ms |
| MIT a4 Python 3.12.16 | 16,42 / 206,49 ms (12,57x) |
| MIT a4 Python 3.13.5 | 14,44 / 147,75 ms (10,23x) |

a4: snapshots pré-construídos, cinco lotes alternados com três consultas cada. Instalação limpa do release baixado externamente aprovou 40/40 testes por interpretador. A alegação de desempenho limita-se a esse cenário denso de saída completa; não são taxas garantidas. Se bastam estado e posição, Python simples pode ser mais rápido. Não reivindicamos novidade, superioridade universal de velocidade ou adoção de mercado. O script `benchmarks/compare_full.py` incluído nas fontes permite reproduzir após instalação e informa tempo, checagens de mesmo contrato, versão Python e tamanho. Resultados variam. Corpus privado de pesquisa não distribuído.

## Opcional: combinar com LangExtract (exemplo independente)

[LangExtract](https://github.com/google/langextract) identifica candidatos de extração e os alinha ao texto fonte. Mesmo desativando correspondência difusa e parcial, igualdade por tokens pode divergir de igualdade literal de caracteres (maiúsculas/espaços). Diferença de contrato, não defeito.

Para um documento, conferir limites e comparar fatias Python muitas vezes basta. Para documentos revisados e registros de emissão independentes, Text Anchor Review adiciona etapa de verificação exata. Candidato não é recibo confiável: validar limites, texto e seleção pretendida; depois manter o registro independentemente. Múltiplas ocorrências sem seleção autorizada devem ficar não confirmadas.

Fontes completas incluem `examples/langextract_example.py`, com Resolver real de LangExtract 1.7.3 e JSON fixo (sem chamada LLM). Instale separadamente `python -m pip install langextract==1.7.3`, instale o wheel, extraia fontes e execute `python examples/langextract_example.py` na raiz. LangExtract não é dependência de execução. Saída:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

Teste controlado Python 3.12.16: filtro separado concordou com oráculo independente baseado em fatias de texto em 212/212 casos sintéticos para cada uma das duas políticas Resolver (65 posições literais únicas confirmadas, 139 em espera, oito não recuperadas da saída candidata). Não são 212 extrações aceitas. De 150 revisões, quatro ficaram em espera antes da emissão; nas outras 146 ambas implementações, biblioteca e Python padrão de contrato completo, concordaram com oráculo em 146/146 (71 confirmações, 75 não confirmações). Oito mutações deliberadas de intervalo/corpo inválidos rejeitadas. API pública `lx.extract` exercitada com modelo local de saída fixa. Precisão real de LLM e adoção independente em produção não estabelecidas. Python padrão pode substituir o contrato; a vantagem é uma interface pequena, testada e empacotada.

Exemplo independente não oficial, não integração, parceria ou recomendação oficial do Google. LangExtract tem sua própria [licença Apache-2.0](https://github.com/google/langextract/blob/main/LICENSE); seu código não é redistribuído nem sua licença modificada.

## Licença e feedback

A partir de **0.1.0a4**, [Licença MIT](https://opensource.org/license/mit) (SPDX: MIT). Uso comercial e não comercial, alteração, redistribuição, sublicenciamento e venda permitidos sob os termos, incluindo manutenção de avisos de direitos autorais e permissão. Consulte LICENSE e NOTICE. Somente software publicado e documentação associada; não outros projetos ou ativos. 0.1.0a3 permanece sob PolyForm Noncommercial 1.0.0; para distribuição MIT use 0.1.0a4.

Direção e lançamento: Yuji Library Project, desenvolvido e validado com assistência de IA. Não implica endosso ou afiliação de terceiros. Para relatar bugs, inclua exemplo sintético mínimo, versão Python, estado esperado/real e passos de reprodução. Não publique documentos confidenciais, credenciais ou dados pessoais.

**Yuji Library Project**

*Leve. Exata. Projetada para complementar, não substituir.*
