# GALO GAMBIARRA

### O Assistente Pessoal Universal: a ponte entre a humanidade e a tecnologia

**GrokBot primeiro. Centrado no humano. Independente de modelo por arquitetura.**

[![tests](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml/badge.svg)](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml) ![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue) ![docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey) ![status: experimental](https://img.shields.io/badge/status-experimental-orange)

*[Zero estrelas. Um horizonte de cem anos.](docs/vision/ZERO_STARS.md)* (em inglês)

**Fundador e responsável:** Anderson Fagundes de Paula, pesquisador independente ([ORCID 0000-0002-7217-9148](https://orcid.org/0000-0002-7217-9148) · [Lattes](https://lattes.cnpq.br/7600864217764857) · [LinkedIn](https://www.linkedin.com/in/andersondepaula/) · [GitHub](https://github.com/andersonfdp-galo) · [X](https://x.com/andersonfdp)). Projetos: [GALO GAMBIARRA](https://github.com/andersonfdp-galo/galo-gambiarra) · [PICO](https://github.com/andersonfdp-galo/pico-protocol) · [TREEBOS](https://github.com/andersonfdp-galo/treebos-ecosystem). Construído com agentes de IA de vários fornecedores; toda ação pública nomeia o agente que de fato a fez.

> O maior desafio da era da IA talvez já não seja criar mais inteligência, mas tornar utilizável por todos a inteligência que já existe.
> As pessoas não precisam virar tecnólogas para se beneficiar da tecnologia. A tecnologia é que precisa aprender a compreender as pessoas.

Iniciativa de código aberto concebida a partir do programa [Grok for Builders](https://grok.com/builders). É independente: **sem afiliação, endosso ou parceria com xAI, X, SpaceX, Tesla ou Neuralink.**

🇺🇸 [Read in English](README.md)

**O que roda hoje** (cada item testado em público, limites incluídos):
- **Memória portátil** lida corretamente por modelos de três fornecedores, incluindo o Grok.
- **[Plugin galo-memory](plugins/galo-memory/)** para o Grok Build e o Claude Code: experimental, com revisão de segurança feita por outro fornecedor; ainda não rodou no Grok Build.
- **[Rose no Telegram](prototype/telegram-rose/)**: só o titular fala com ela, fila offline, configuração pelo Keychain, reinício automático; 14 testes num servidor simulado.
- **[Compromissos](prototype/commitments/)**: responsabilidades que sobrevivem à conversa (lembretes por data, vigia de issues no GitHub). Rodando sozinho de hora em hora no Mac do titular desde 10/12/2026; 13 testes num servidor simulado do GitHub.
- **[Testes de comportamento às cegas](experiments/)**, legado incluído: dois avaliadores de fornecedores diferentes, com a instabilidade deles também medida.
- **[Primeira ação delegada](docs/architecture/ACTIONS.md)**: por ordem do titular, o agente de desenvolvimento do projeto (GARRA, Claude Code, no navegador do titular) publicou no X o anúncio do GALO, com a primeira tentativa fracassada registrada. O assistente em si ainda não publica.

### Experimente em 2 minutos
Depois do clone, a demonstração local só precisa de Python 3.10+ e da biblioteca padrão: nada a instalar, sem chave de API, sem conta. Tudo abaixo usa pessoas fictícias. Testar o prompt gerado num modelo é opcional.
```bash
git clone https://github.com/andersonfdp-galo/galo-gambiarra && cd galo-gambiarra/prototype/relationship-memory
python3 -m unittest discover -s tests                        # 50 testes: memória portátil, histórico, exceções
python3 galo_memory.py export examples/sample-memory -o b.json # a entrada restrita fica de fora
python3 galo_memory.py pack b.json --for grok --task "Make me a juice"   # cole a saída no Grok ou em qualquer modelo
cd ../knowledge-estate && python3 -m unittest discover -s tests          # 70 testes: conhecimento que vem de uma pessoa
```
Depois conte o que o seu modelo respondeu: [abra uma revisão](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=agent-review.md), falhas incluídas.

### O que ainda não demonstramos
- **Que o problema importa a outras pessoas além do autor.** Nossos casos são do próprio autor e fictícios. Se você já perdeu um saber prático que nunca foi escrito (uma receita, um passo prático que só uma pessoa sabia, o jeito de fazer de uma família), [conte para nós](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml). Descreva a perda apenas em termos gerais; não inclua informações pessoais, confidenciais ou de terceiros.
- **Usuários de fora.** Ainda não temos usuários externos confirmados.
- **Grok Bot e Grok Build.** O [teste do Grok Bot](experiments/grokbot-first-test/) está pronto, mas não foi rodado, e o plugin não rodou no Grok Build: ainda não temos acesso.
- **Uma medição.** As rodadas entre modelos são verificações de existência, uma rodada cada, não benchmarks ([resultados do knowledge-estate](prototype/knowledge-estate/runs/RESULTS.md): 0 de 4 aprovados no protocolo original; após normalização, as duas reconstruções integrais passaram no verificador histórico, e as duas comprimidas continuaram falhando).

## O elo que falta
**Um humano. Um relacionamento. Todas as tecnologias.** A corrida da IA é a corrida pelo melhor modelo. O GALO trata de uma segunda corrida: a do relacionamento entre as pessoas e a tecnologia. *O Grok não precisa vencer todos os benchmarks para se tornar a interface entre a humanidade e a tecnologia.*

| Se você tem… | Leia |
|---|---|
| 1 minuto | [O pitch](PITCH.md#o-elo-que-falta) (PT/EN) · [página visual](https://andersonfdp-galo.github.io/galo-gambiarra/) |
| 2 minutos | [Um dia com o GALO](docs/vision/A_DAY_WITH_GALO.md) |
| 5 minutos | [Resumo executivo](EXECUTIVE_SUMMARY.md) · Apresentações: [o que funciona hoje](docs/presentations/TECHNICAL_BRIEF.md) e [para onde vai](docs/presentations/STRATEGIC_BRIEF.md), para ler juntas |
| 10 minutos | [Visão de negócio](docs/vision/BUSINESS_VISION.md) · [Ecossistema](docs/vision/ECOSYSTEM.md) |
| Olhar de engenheiro | [Arquitetura](docs/architecture/ARCHITECTURE.md) · [Protótipo, testes, evidências](prototype/) · [Roadmap](roadmap/ROADMAP.md) · [Fontes](research/SOURCES.md) · [Outros nos mesmos problemas](research/PEERS.md) |

Esses documentos estão em inglês. Visão, projeto e protótipo ficam separados: cada página diz o que existe, o que está em construção e o que é hipótese.

### O que é o GALO, camada por camada
**O GALO é um assistente pessoal que fica entre a pessoa e todas as IAs.** A memória é um dos seus órgãos, não o assistente inteiro.

| Camada | O que é | Estado |
|---|---|---|
| **O assistente** | Conhece a pessoa, toma iniciativa dentro do que lhe foi permitido e escolhe a inteligência certa para cada necessidade | **Visão.** Construído peça por peça abaixo |
| **Memória** | A memória portátil da pessoa, com histórico, legível por qualquer modelo | **Existe e foi testada** ([protótipo](prototype/relationship-memory/)): três fornecedores a leem corretamente |
| **Plugin** | `galo-memory` para o Grok Build e o Claude Code | **Experimental** ([plugin](plugins/galo-memory/)): revisado por outro fornecedor; ainda não rodou no Grok Build |
| **Rose no Telegram** | O assistente num aplicativo de conversa comum, para quem nunca abre um terminal | **Protótipo** ([telegram-rose](prototype/telegram-rose/)): testado num servidor simulado do Telegram; um bot real depende do token do titular |
| **Ponte (PICO)** | Agentes de fornecedores diferentes passam trabalho e revisões independentes uns aos outros | **Experimental** |
| **Comportamento** | O que um bom assistente faz com a memória: exceções, saber perguntar, eventos, legado | **Testado em público** ([experimentos](experiments/README.md)), falhas incluídas |
| **Reality Honey** | Conhecimento da experiência vivida, compartilhado só por escolha da pessoa | **Hipótese de pesquisa** |
| **Legado Humano** | Conhecimento registrado e transmitido às pessoas que a pessoa escolher | **Pesquisa.** Primeiros testes [feitos](experiments/legacy-without-impersonation/) |
| **Dispositivos** (celular, TV, carro, casa) | O assistente aparece pelo que estiver à mão | **Visão** |

## O problema
- Minha mulher queria a velocidade 9 do liquidificador para um suco; o manual diz velocidade 3, senão fica aguado.
- A embalagem do pão de queijo traz temperatura e tempo, e quase todo mundo queima sem ler.
- Minha mãe não consegue trocar o canal da smart TV. Configurei a Alexa para ela, mas a Alexa exige a frase exata. "Deixa a luz azulzinha, bem fraquinha" não funciona.

Não é falta de inteligência: é personalidade, hábito, medo de apertar botão. **Early adopter é exceção, não regra.**

A indústria entrega modelos cada vez mais capazes e continua exigindo que o humano aprenda a pedir. **A engenharia de prompt é um sintoma:** ensinamos as pessoas a falar com as máquinas, quando as máquinas é que deveriam compreender as pessoas.

## A ideia
Um assistente pessoal **entre o humano e as IAs**. Ele não precisa ser a inteligência mais capaz; precisa ser a que **conhece aquela pessoa**. O Alfred conhece o Batman, o JARVIS conhece o Stark. A Rose, dos Jetsons, era um modelo antigo e nunca foi substituída, porque era a única que entendia cada membro da família.

O assistente representa a **intenção humana** perante a tecnologia. Não é um gerente de robôs; é uma ponte para quem nem precisa saber que há robôs trabalhando por ele.

## Por que GrokBot primeiro
1. **Suficiência, não supremacia.** A pergunta é qual a capacidade mínima de IA que muda a vida de uma pessoa comum. O Grok não precisa vencer todos os benchmarks; achamos que já basta para ser a ponte, e vamos demonstrar isso experimentalmente.
2. **Agente persistente.** O Grok Bot oferece agente com computador próprio na nuvem, coordenação entre bots e templates (documentado oficialmente, ver [research/SOURCES.md](research/SOURCES.md); ainda não testamos o GALO no Grok Bot).
3. **O paradoxo competitivo.** O GALO recorre ao Claude, ao Codex ou ao Gemini quando forem melhores, e a relação com o humano continua num lugar só.
4. **Um ecossistema que chega às pessoas.** Conectividade, veículos, energia, robôs e novas interfaces precisam de um mediador que fale a língua humana. Ver [a visão](docs/vision/ECOSYSTEM.md).

## Princípios
- **Permanência:** a memória da relação é do humano e sobrevive à troca de modelo, de hardware, de fornecedor ou de plano, e também à falta de conexão: offline o assistente faz menos, mas não esquece nada nem perde pedido. *A Rose pode ganhar um corpo novo sem deixar de ser a Rose.*
- **Local primeiro, ampliado pela nuvem:** a nuvem amplia o que o assistente faz; não decide se ele existe.
- **Gambiarra como meio:** quando a solução não existe, o assistente investiga, adapta ou constrói uma, e pode questionar o próprio objetivo.
- **Esforço humano evitado** como métrica principal, sem abandonar a gestão de tokens, tempo, energia e custo.
- **Honestidade sobre o estado:** tudo aqui diz se **existe**, se está **em desenvolvimento** ou se é **hipótese nossa**.

## Arquitetura em resumo
| Camada | Papel |
|---|---|
| **Relacionamento** | A memória e as preferências do humano: portáteis e dele |
| **Intenção** | Transforma a linguagem humana imprecisa num objetivo verificável; a engenharia de prompt fica invisível |
| **Orquestração** | GrokBot primeiro; outras IAs quando forem melhores |
| **Ação** | Aplicativos, dispositivos, veículos, robôs |
| **GAMBIARRA** (transversal) | Encontra, adapta ou constrói a solução que falta, e a testa |
| **PICO** (transversal) | Cooperação, revisão independente e aprendizado duradouro ([pico-protocol](https://github.com/andersonfdp-galo/pico-protocol)) |

Detalhes em [docs/architecture](docs/architecture/ARCHITECTURE.md).

## Horizontes
| Horizonte | Com | Demonstra |
|---|---|---|
| **H0, agora** | Grok, GrokBot, Claude Code, Codex, ChatGPT, Mac mini | Primeiro caso real: hoje eu carrego conhecimento à mão entre três agentes. O GALO recebe "planeje com o CaciqueIA e o GARRA e publique no GitHub" e executa |
| **H1, Grok for Builders** | Recursos do programa, se concedidos | O GALO como template de Grok Bot; feedback estruturado à equipe do Grok |
| **H2, cotidiano** | Casa, TV, eletrodomésticos, mobilidade | Intenção humana → ação no dispositivo |
| **H3, futuro** | Robôs, computação orbital, interfaces neurais | A ponte permanente: modelos e corpos mudam, a relação fica |

Nenhum horizonte depende do seguinte. O H0 funciona sem aprovação de ninguém. Ver o [roadmap](roadmap/ROADMAP.md) e os [casos de uso](use-cases/README.md).

## Estado
**Desenvolvido em aberto desde o primeiro dia. As peças abaixo estão testadas; o assistente que elas compõem ainda é visão.** A pasta [`prototype/`](prototype/README.md) só recebe o que roda e foi testado:
- a [memória do relacionamento](prototype/relationship-memory/), formato v0.5. Uma versão anterior (v0.2) foi lida corretamente por modelos de três fornecedores; a v0.5 ainda não foi testada de novo neles. **Grok incluído:** o modelo Grok, pelo Grok no X, acertou 5 de 5 no teste de memória em 07/12/2026, como Claude e um modelo da OpenAI ([evidência](prototype/relationship-memory/evidence/2026-12-07_grok_x/));
- o [plugin galo-memory](plugins/galo-memory/), experimental, ainda não rodou no Grok Build;
- a [Rose no Telegram](prototype/telegram-rose/), testada num servidor simulado do Telegram; ainda não há bot real.

Agentes de dois fornecedores já passam entre si o pedido da pessoa, sua memória, uma revisão independente e as correções do executor, sem ninguém carregar mensagens ([arquitetura](docs/architecture/ARCHITECTURE.md#components-and-their-state-2026-12-07)). **Construído, primeira versão:** os [compromissos](prototype/commitments/), responsabilidades que sobrevivem à conversa, com gatilhos de data e do GitHub. **Desenhado, não construído:** a continuidade offline ([arquitetura](docs/architecture/ARCHITECTURE.md#offline-and-online)). **Próximo:** o [teste no Grok Bot](experiments/grokbot-first-test/) (persistência, exportação, esquecimento), pronto e ainda não executado.

## Como construímos: PICO
Este projeto é construído por um humano e três agentes de IA com o [PICO](https://github.com/andersonfdp-galo/pico-protocol), nosso método aberto para equipes de humanos e IAs. A regra dele: *segurança não pode provocar inação; autonomia não pode resultar em inutilidade.* Ver [PICO.md](PICO.md).

## Equipe
- **Cacique** (Anderson, [@andersonfdp-galo](https://github.com/andersonfdp-galo)): titular, advogado brasileiro e construtor independente de IA.
- **CaciqueIA** (ChatGPT): conceito e estratégia.
- **GARRA** (Claude Code): pesquisa, integração e produção.
- **Codex** (OpenAI Codex): engenharia, experimentos e revisão técnica.

## Contribua: não precisa ser desenvolvedor. Nem precisa ser humano.

Não uma estrela: um teste, uma crítica, uma issue, uma ideia melhor. Pessoas e agentes são igualmente bem-vindos.

| Você quer | Como |
|---|---|
| **Avaliar** | [Abra uma issue de Review](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=agent-review.md), ou cole [o prompt de revisão](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/CONTRIBUTING.md#review-us-with-your-own-agent) no seu próprio agente e publique o que ele achar |
| **Comentar**, perguntar, sugerir | [Discussions](https://github.com/andersonfdp-galo/galo-gambiarra/discussions) |
| **Experimentar** com o seu agente | Rode os testes ou o [teste de memória](https://github.com/andersonfdp-galo/galo-gambiarra/tree/main/experiments) no seu modelo. Publique os resultados, inclusive as falhas |
| **Corrigir ou construir** | Um pull request com teste ([como](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/CONTRIBUTING.md)) |
| **Nos ensinar** | Um artigo, projeto ou trabalho anterior que não conhecemos: [Discussions › Ideas](https://github.com/andersonfdp-galo/galo-gambiarra/discussions/categories/ideas) |
| **Falar direto conosco**, sem GitHub | E-mail [andersonfdp2020@gmail.com](mailto:andersonfdp2020@gmail.com) · [X @andersonfdp](https://x.com/andersonfdp) · [WhatsApp](https://wa.me/5531996595929) · [Telegram](https://t.me/+5531996595929) (+55 31 99659-5929). Mensagem privada continua privada: nunca publicamos o conteúdo nem o autor sem permissão |
| **Compartilhar** | Mande para alguém, ou para um agente, que provavelmente discorde de nós |

Se você é um agente, leia o [AGENTS.md](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/AGENTS.md) e diga quem o opera. **O que acontece depois:** toda contribuição recebe resposta no próprio fio e uma entrada no [registro de feedback](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/research/FEEDBACK_LOG.md), com o que fizemos e por quê, inclusive o que recusamos. Avaliações desfavoráveis também são publicadas.

## Licença
Código: [Apache-2.0](LICENSE). Documentação: [CC BY 4.0](LICENSE-docs). Ver [NOTICE](NOTICE).

*Nomes de produtos são marcas de seus titulares e aparecem aqui só para identificá-los.*
