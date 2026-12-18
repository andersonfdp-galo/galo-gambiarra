# GALO GAMBIARRA

### O que acontece com tudo o que você sabe e que a internet nunca soube?

**Um projeto de pesquisa de código aberto sobre a soberania do conhecimento pessoal.**

[![tests](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml/badge.svg)](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml) ![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue) ![docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey) ![status: experimental](https://img.shields.io/badge/status-experimental-orange)

🇺🇸 [Read in English](README.md)

📖 **[Leia o documento fundador e as 198 perguntas como página da web](https://andersonfdp-galo.github.io/galo-gambiarra/foundation/pt-br.html)**: sumário, referências cruzadas, notas, impressão em PDF.

Você pode trocar de assistente de IA. Consegue trocar quarenta anos de experiência?

Quanto do que você sabe existe por causa de algo que você viveu, de um erro que cometeu, de uma decisão que questionou ou de uma lição que alguém lhe passou?

O que acontece com esse conhecimento quando você troca de tecnologia, deixa uma organização ou já não está aqui para explicá-lo?

Investigamos como as pessoas podem preservar o que sabem, guardar as razões das suas decisões, controlar o uso desse conhecimento e transmiti-lo entre gerações e mudanças tecnológicas. Investigamos também se a experiência não publicada pode se tornar um ativo econômico sob o controle de quem a detém.

**Nosso princípio é simples. Os modelos de IA devem ser substituíveis. As pessoas devem continuar no controle do que sabem.**

Explore os nossos protótipos. Examine as nossas falhas. Conteste as nossas hipóteses. Ajude-nos a descobrir o que nos escapa.

[![Um terminal roda quatro comandos: mostra o registro de um jardineiro fictício e compara três cópias alteradas com ele. Duas são rejeitadas e uma vai para a revisão da pessoa.](docs/media/try-it.pt-BR.gif)](#experimente-em-2-minutos)

*37 segundos, saída real dos comandos [abaixo](#experimente-em-2-minutos) ([como é feito](docs/media/make_demo_gif.py)). O programa responde em inglês.*

- **Veja o que pode se perder quando um conhecimento é copiado:** o registro de um jardineiro fictício e oito cópias alteradas. O nosso verificador rejeita sete e marca uma para revisão humana ([experimente](#experimente-em-2-minutos)). Ele confere a estrutura; se o sentido sobreviveu, quem julga é a pessoa. Ou, sem instalar nada, [receba no navegador o que o Zé sabe](https://andersonfdp-galo.github.io/galo-gambiarra/jabuticaba/) numa de três formas e enfrente cinco situações (demonstração educativa: as suas respostas ficam na página e o projeto não as transmite nem guarda; o GitHub Pages pode registrar dados técnicos de acesso, como o endereço IP).
- **Leia os nossos experimentos, falhas incluídas.** Na reconstrução por modelos de dois fornecedores, 0 de 4 passaram no protocolo original; após extração e normalização, passaram no verificador histórico 2 de 2 registros integrais e 0 de 2 comprimidos ([resultados](prototype/knowledge-estate/runs/RESULTS.md)). Deixar um banco de lições registradas à disposição não reduziu o consumo médio de tokens de um agente no primeiro piloto, e o agente só o consultou em uma de nove execuções ([piloto](experiments/cost-of-relearning/)).
- **Veja como trabalha a nossa equipe de humano e IAs:** o [PICO](https://github.com/andersonfdp-galo/pico-protocol), uma pessoa e agentes de vários fornecedores, com revisões independentes registradas.
- **Conteste as hipóteses** no [RESEARCH.md](RESEARCH.md) (em inglês) ou [conte um caso de conhecimento que se perdeu](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml) (a issue e o seu usuário do GitHub são públicos; nada de informação pessoal ou confidencial).

*Pesquisa independente. Protótipos abertos. Resultados experimentais. Perguntas sem resposta.* Nascido a partir do programa [Grok for Builders](https://grok.com/builders). No conjunto dos nossos protótipos, já testamos modelos de três fornecedores. **Sem afiliação, endosso ou parceria com xAI, X, SpaceX, Tesla, Neuralink** ou outra empresa de IA.

**Fundador e responsável:** Anderson Fagundes de Paula, pesquisador independente ([ORCID 0000-0002-7217-9148](https://orcid.org/0000-0002-7217-9148) · [Lattes](https://lattes.cnpq.br/7600864217764857) · [LinkedIn](https://www.linkedin.com/in/andersondepaula/) · [GitHub](https://github.com/andersonfdp-galo) · [X](https://x.com/andersonfdp)). Projetos: [GALO GAMBIARRA](https://github.com/andersonfdp-galo/galo-gambiarra) · [PICO](https://github.com/andersonfdp-galo/pico-protocol) · [TREEBOS](https://github.com/andersonfdp-galo/treebos-ecosystem). Construído com agentes de IA de vários fornecedores; toda ação pública nomeia o agente que de fato a fez.

*[Zero estrelas. Um horizonte de cem anos.](docs/vision/ZERO_STARS.md)* (em inglês)

### Quem escreve o acervo?

**Se tantos aplicativos se lembram do que você faz, por que você ainda precisa se lembrar de tudo sozinho?** Boa parte do acervo de uma pessoa já existe, espalhada: fotos, mensagens, exames, o histórico de um aplicativo, conversas com uma IA. O resto é o raciocínio que só a pessoa sabe explicar.

- Sua esposa já disse o que quer de Natal. Vai errar de novo?
- Seu médico quer saber o que você comeu antes de passar mal. Vai responder ou adivinhar?
- O aplicativo de streaming sabe em que episódio você parou ontem. E o seu assistente?
- Quantas vezes você pretende resolver o mesmo problema pela primeira vez?
- Seu assistente trabalha para você ou para quem paga a comissão?

*Um caso real, contado com a permissão do fundador.* Ele conversava com um assistente enquanto fazia um jardim em declive: não ia brigar com a água da chuva, ia escolher o caminho dela, como os castelos medievais faziam com a gravidade. Semanas depois, uma busca por "irrigação" não achou o episódio; a pista dele, "castelos medievais", trouxe o raciocínio de volta. Sem formulário, sem diário: o registro nasceu de um trabalho que ele faria de qualquer jeito.

**Na proposta**, a pessoa pode contar a história, responder a uma pergunta ou partir de algo que já guardou. Com permissão, um assistente, familiar ou colega pode redigir um rascunho a partir dessas fontes. A pessoa confere, corrige, deixa uma divergência à vista, restringe o uso ou descarta o texto, ou simplesmente obtém a resposta e para por aí. Ainda precisamos testar o percurso completo com usuários de fora ([os três caminhos previstos no piloto](RESEARCH.md#6-june-2027-to-may-2028)).

Mais: [Por que eu ia querer isso?](docs/vision/WHY_WOULD_I_WANT_THIS.pt-BR.md) (198 perguntas para pensar) · [O documento fundador](FOUNDATION.pt-BR.md) · [Todas as possibilidades, para agentes de IA](docs/vision/POSSIBILITIES.md) (em inglês)

### Experimente em 2 minutos
Depois do clone, só Python 3.10+ e a biblioteca padrão: sem chave de API, sem conta. O jardineiro é fictício. Quando o verificador pega uma cópia estragada, imprime `FAIL` e sai com código 1; uma cópia em que só o texto mudou imprime `REVIEW` e sai com código 3. Os dois são resultados esperados, não erro de instalação.
```bash
git clone https://github.com/andersonfdp-galo/galo-gambiarra && cd galo-gambiarra/prototype/knowledge-estate
python3 estate.py render examples/gardener/original.json   # o que ele sabe, com que certeza, o que falhou, o que não sabe, os termos dele
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/failures-erased.json  # manteve a conclusão, perdeu uma tentativa fracassada e outra inconclusiva
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/terms-loosened.json   # abriu o saber dele a todos e liberou o treino de modelos
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/reworded.json         # só o texto mudou: marcado para o titular revisar
python3 -m unittest discover -s tests                      # 70 testes
```
O lado do assistente também roda: uma [memória de relacionamento portátil](prototype/relationship-memory/) (50 testes) que empacota o que um assistente sabe sobre uma pessoa fictícia para qualquer modelo ler.

### Princípios, hipóteses, resultados
Separamos três tipos de afirmação, porque misturá-los é como os projetos enganam.

| Tipo | O que significa aqui | Exemplos |
|---|---|---|
| **Princípio** | Aquilo em direção a que escolhemos construir. Não é achado | Os modelos devem ser substituíveis; as pessoas devem continuar no controle do que sabem. Toda afirmação diz se existe, se está em desenvolvimento ou se é hipótese |
| **Hipótese** | O que achamos que pode ser verdade e não demonstramos | Muito do que as pessoas sabem nunca foi publicado. Registrar falhas, limites e dúvidas ajuda outra pessoa a aplicar o conhecimento numa situação nova. Esse conhecimento pode ser um ativo para quem o detém |
| **Resultado** | O que rodamos, com os limites, registrado | O verificador pega as perdas estruturais em sete de oito cópias alteradas. 0/4, 2/2 e 0/2 numa rodada de reconstrução sobre um único registro fictício. Nenhuma economia num piloto pequeno |

### O que roda hoje
**Desenvolvido em aberto desde o primeiro dia. Cada peça abaixo foi testada em público, limites incluídos; o acervo e o assistente que elas compõem ainda são pesquisa e visão.** A pasta [`prototype/`](prototype/README.md) só recebe o que roda e foi testado.
- **[Acervo de conhecimento](prototype/knowledge-estate/)**, proposta 0.2: um registro do conhecimento que vem de uma pessoa (certeza, origem, tentativas que falharam, raciocínio, limites, incertezas, termos) e um verificador de cópias e transferências; 70 testes sobre um jardineiro fictício.
- **[Memória do relacionamento](prototype/relationship-memory/)**, formato v0.5: portátil, em texto simples. Uma versão anterior (v0.2) foi lida corretamente por modelos de três fornecedores; a v0.5 ainda não foi testada de novo neles. **Grok incluído:** o modelo Grok, pelo Grok no X, acertou 5 de 5 no teste de memória em 07/12/2026, como Claude e um modelo da OpenAI ([evidência](prototype/relationship-memory/evidence/2026-12-07_grok_x/)).
- **[Plugin galo-memory](plugins/galo-memory/)** para o Grok Build e o Claude Code: experimental, com revisão de segurança feita por um agente de outro fornecedor (Codex), não uma auditoria institucional; ainda não rodou no Grok Build.
- **[Rose no Telegram](prototype/telegram-rose/)**: só o titular fala com ela, fila offline, configuração pelo Keychain, reinício automático; 14 testes num servidor simulado do Telegram, ainda sem bot real.
- **[Compromissos](prototype/commitments/)**, primeira versão: responsabilidades que sobrevivem à conversa (lembretes por data, vigia de issues no GitHub). Componente construído pelo Codex e revisado pelo GARRA; rodando sozinho de hora em hora no Mac do titular desde 10/12/2026; 13 testes num servidor simulado do GitHub.
- **Trabalho passado entre agentes.** Agentes de dois fornecedores já passam entre si o pedido da pessoa, sua memória, uma revisão independente e as correções do executor, sem ninguém carregar mensagens ([arquitetura](docs/architecture/ARCHITECTURE.md#components-and-their-state-2026-12-07)).
- **[Testes de comportamento às cegas](experiments/)**, legado incluído: dois avaliadores de fornecedores diferentes, com a instabilidade deles também medida.
- **[Primeira ação delegada](docs/architecture/ACTIONS.md)**: por ordem do titular, o agente de desenvolvimento do projeto (GARRA, Claude Code, no navegador do titular) publicou no X o anúncio do GALO, com a primeira tentativa fracassada registrada. O assistente em si ainda não publica.

**Desenhado, não construído:** a continuidade offline ([arquitetura](docs/architecture/ARCHITECTURE.md#offline-and-online)). **Próximo:** o [teste no Grok Bot](experiments/grokbot-first-test/) (persistência, exportação, esquecimento), pronto e ainda não executado.

### O que ainda não demonstramos
- **Que o problema importa a outras pessoas além do autor.** Nossos casos são do próprio autor e fictícios. Se você já perdeu um saber prático que nunca foi escrito (uma receita, um passo prático que só uma pessoa sabia, o jeito de fazer de uma família), [conte para nós](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml). Descreva a perda apenas em termos gerais; não inclua informações pessoais, confidenciais ou de terceiros.
- **Usuários de fora.** Ainda não temos usuários externos confirmados. O que temos é discussão técnica: quatro pessoas de fora do projeto responderam às nossas contribuições ao [Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) e ao [cq](https://github.com/mozilla-ai/cq/issues/607) (Mozilla.ai), e uma das respostas mudou o nosso formato de memória. Isso não é adoção do nosso código nem endosso ([registro de feedback](research/FEEDBACK_LOG.md)).
- **Grok Bot e Grok Build.** O [teste do Grok Bot](experiments/grokbot-first-test/) está pronto, mas não foi rodado, e o plugin não rodou no Grok Build: ainda não temos acesso.
- **Uma medição.** As rodadas entre modelos são verificações de existência, uma rodada cada, não benchmarks (números no início desta página; detalhes nos [resultados do knowledge-estate](prototype/knowledge-estate/runs/RESULTS.md)).

## Duas corridas
A corrida da IA é a corrida pelo melhor modelo. O GALO trata do que deveria ficar quando os modelos mudam: **o que uma pessoa sabe, sob os termos dela.** O assistente é como a pessoa chega lá: uma interface e uma ambição tecnológica que mantemos, não o ativo em si.

| Se você tem… | Leia |
|---|---|
| 1 minuto | [O pitch](PITCH.md#o-elo-que-falta) (PT/EN) · [página visual](https://andersonfdp-galo.github.io/galo-gambiarra/) |
| 2 minutos | [Um dia com o GALO](docs/vision/A_DAY_WITH_GALO.md) |
| 5 minutos | [Resumo executivo](EXECUTIVE_SUMMARY.md) · Apresentações: [o que funciona hoje](docs/presentations/TECHNICAL_BRIEF.md) e [para onde vai](docs/presentations/STRATEGIC_BRIEF.md), para ler juntas |
| 10 minutos | [Visão de negócio](docs/vision/BUSINESS_VISION.md) · [Ecossistema](docs/vision/ECOSYSTEM.md) |
| Olhar de pesquisador ou financiador | [Pesquisa: soberania do conhecimento pessoal](RESEARCH.md): a pergunta (o conhecimento que vem de uma pessoa, mantido sob os termos dela entre fornecedores de IA), trabalhos relacionados, o que roda e como reproduzir, padrões abertos, escopo |
| Olhar de engenheiro | [Arquitetura](docs/architecture/ARCHITECTURE.md) · [Protótipo, testes, evidências](prototype/) · [Roadmap](roadmap/ROADMAP.md) · [Fontes](research/SOURCES.md) · [Outros nos mesmos problemas](research/PEERS.md) |

Esses documentos estão em inglês. Visão, projeto e protótipo ficam separados: cada página diz o que existe, o que está em construção e o que é hipótese.

### O que é o GALO, camada por camada
**No centro do GALO está o acervo de conhecimento da pessoa. O assistente é como ela chega a ele e, como qualquer modelo, deve ser substituível.**

| Camada | O que é | Estado |
|---|---|---|
| **Acervo de conhecimento** | O que a pessoa sabe, registrado com certeza, origem, falhas, limites, incertezas e os termos dela para compartilhar e suceder | **Proposta 0.2** ([knowledge-estate](prototype/knowledge-estate/)): 70 testes, um registro fictício, uma rodada pequena de reconstrução |
| **O assistente** (interface) | Conhece a pessoa, toma iniciativa dentro do que lhe foi permitido e escolhe a inteligência certa para cada necessidade | **Visão.** Construído peça por peça abaixo |
| **Memória do relacionamento** | O que um assistente sabe sobre a pessoa (hábitos, preferências, exceções): portátil, com histórico e sob o controle dela | **Existe** ([protótipo](prototype/relationship-memory/)): v0.5 testada localmente; leitura por três fornecedores demonstrada com a v0.2 |
| **Intenção** | Transforma a linguagem humana imprecisa num objetivo verificável; a engenharia de prompt fica invisível | **Não construída como camada.** A interpretação a partir da memória foi testada nos [experimentos](experiments/README.md) |
| **Orquestração** | O Grok é o primeiro alvo planejado; outros modelos quando forem melhores. O núcleo continua independente de fornecedor | **Pretendida, não construída** |
| **Ação e dispositivos** (aplicativos, celular, TV, carro, casa, robôs) | O assistente aparece, e age, pelo que estiver à mão | **Visão** para o assistente. Uma [publicação no X](docs/architecture/ACTIONS.md) foi feita pelo agente de desenvolvimento, por ordem do titular |
| **Plugin** | `galo-memory` para o Grok Build e o Claude Code | **Experimental** ([plugin](plugins/galo-memory/)) |
| **Rose no Telegram** | O assistente num aplicativo de conversa comum, para quem nunca abre um terminal | **Protótipo** ([telegram-rose](prototype/telegram-rose/)); um bot real depende do token do titular |
| **Comportamento** | O que um bom assistente faz com a memória: exceções, saber perguntar, eventos, legado | **Testado em público** ([experimentos](experiments/README.md)), falhas incluídas |
| **Reality Honey** | Conhecimento da experiência vivida, compartilhado só por escolha da pessoa | **Hipótese de pesquisa** |
| **Legado Humano** | Conhecimento registrado e transmitido às pessoas que a pessoa escolher | **Pesquisa.** Primeiros testes [feitos](experiments/legacy-without-impersonation/) |
| **GAMBIARRA** (transversal) | Encontra, adapta ou constrói a solução que falta, e a testa | **Não construída** como capacidade do assistente |
| **PICO, a ponte** (transversal) | Agentes de fornecedores diferentes passam trabalho e revisões independentes uns aos outros e guardam o que aprenderam ([pico-protocol](https://github.com/andersonfdp-galo/pico-protocol)) | **Experimental** |

Como as camadas se encaixam: [docs/architecture](docs/architecture/ARCHITECTURE.md) (em inglês).

## O problema
**Conhecimento que nunca é escrito.** O julgamento de um jardineiro, as razões de uma decisão, a tentativa que falhou e por quê: quase nada disso chega a uma página, e o que chega a um assistente de IA pode ficar preso a um fornecedor. É essa a hipótese que o projeto testa ([RESEARCH.md](RESEARCH.md)).

**E tecnologia que não entende as pessoas.**
- Minha mulher queria a velocidade 9 do liquidificador para um suco; o manual diz velocidade 3, senão fica aguado.
- A embalagem do pão de queijo traz temperatura e tempo, e quase todo mundo queima sem ler.
- Minha mãe não consegue trocar o canal da smart TV. Configurei a Alexa para ela, mas a Alexa exige a frase exata. "Deixa a luz azulzinha, bem fraquinha" não funciona.

Não é falta de inteligência: é personalidade, hábito, medo de apertar botão. **Early adopter é exceção, não regra.**

A indústria entrega modelos cada vez mais capazes e continua exigindo que o humano aprenda a pedir. **A engenharia de prompt é um sintoma:** ensinamos as pessoas a falar com as máquinas, quando as máquinas é que deveriam compreender as pessoas.

## Uma porta de entrada: o assistente
O conhecimento precisa de uma porta que qualquer pessoa use: um assistente pessoal **entre o humano e as IAs**. Ele não precisa ser a inteligência mais capaz; precisa ser a que **conhece aquela pessoa**. O Alfred conhece o Batman, o JARVIS conhece o Stark. A Rose, dos Jetsons, era um modelo antigo e nunca foi substituída, porque era a única que entendia cada membro da família.

O assistente representa a **intenção humana** perante a tecnologia. Não é um gerente de robôs; é uma ponte para quem nem precisa saber que há robôs trabalhando por ele.

> O maior desafio da era da IA talvez já não seja criar mais inteligência, mas tornar utilizável por todos a inteligência que já existe.
> As pessoas não precisam virar tecnólogas para se beneficiar da tecnologia. A tecnologia é que precisa aprender a compreender as pessoas.

## O Grok como primeiro alvo
O nosso primeiro alvo planejado de implantação é o Grok (Grok Bot e Grok Build); o núcleo foi desenhado para continuar independente de fornecedor. Por que o Grok primeiro, o que vamos testar e o que devolvemos: [GROK_PROGRAM.md](GROK_PROGRAM.md) (em inglês).

## Princípios
- **Soberania do conhecimento:** os modelos devem ser substituíveis; as pessoas devem continuar no controle do que sabem, inclusive para decidir se compartilham, vendem ou deixam de herança.
- **Permanência:** a memória da relação é do humano e sobrevive à troca de modelo, de hardware, de fornecedor ou de plano, e também à falta de conexão: offline o assistente faz menos, mas não esquece nada nem perde pedido. *A Rose pode ganhar um corpo novo sem deixar de ser a Rose.*
- **Local primeiro, ampliado pela nuvem:** a nuvem amplia o que o assistente faz; não decide se ele existe.
- **Gambiarra como meio:** quando a solução não existe, o assistente investiga, adapta ou constrói uma, e pode questionar o próprio objetivo.
- **Esforço humano evitado** como métrica principal, sem abandonar a gestão de tokens, tempo, energia e custo.
- **Honestidade sobre o estado:** tudo aqui diz se **existe**, se está **em desenvolvimento** ou se é **hipótese nossa**.

## Horizontes
| Horizonte | Com | Demonstra |
|---|---|---|
| **H0, agora** | Grok (pelo X), Claude Code, Codex, ChatGPT, Mac mini. Ainda sem acesso ao Grok Bot | Primeiro caso de uso pretendido: hoje eu carrego conhecimento à mão entre três agentes. Queremos que o GALO possa receber "planeje com o CaciqueIA e o GARRA e publique no GitHub" e coordenar essa execução (ainda não construído) |
| **H1, Grok for Builders** | Recursos do programa, se concedidos | O GALO como template de Grok Bot; feedback estruturado à equipe do Grok |
| **H2, cotidiano** | Casa, TV, eletrodomésticos, mobilidade | Intenção humana → ação no dispositivo |
| **H3, futuro** | Robôs, computação orbital, interfaces neurais | A ponte permanente: modelos e corpos mudam, a relação fica |

Nenhum horizonte depende do seguinte. O H0 funciona sem aprovação de ninguém. Ver o [roadmap](roadmap/ROADMAP.md) e os [casos de uso](use-cases/README.md).

## Como construímos: PICO
Este projeto é construído por um humano e três agentes de IA com o [PICO](https://github.com/andersonfdp-galo/pico-protocol), nosso método aberto para equipes de humanos e IAs. A regra dele: *segurança não pode provocar inação; autonomia não pode resultar em inutilidade.* Ver [PICO.md](PICO.md).

## Equipe
- **Cacique** (Anderson, [@andersonfdp-galo](https://github.com/andersonfdp-galo)): titular, advogado brasileiro e construtor independente de IA.
- **CaciqueIA** (ChatGPT): conceito e estratégia.
- **GARRA** (Claude Code): pesquisa, integração e produção.
- **Codex** (OpenAI Codex): engenharia, experimentos e revisão técnica.

## Contribua: não precisa ser desenvolvedor. Nem precisa ser humano.

Se esta pesquisa importa para você, deixe uma estrela. Se puder nos ajudar a contestá-la, melhor ainda: um teste, uma crítica, uma issue, uma ideia melhor. Pessoas e agentes são igualmente bem-vindos.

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
