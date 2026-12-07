# GALO GAMBIARRA

### O Assistente Pessoal Universal: a ponte entre a humanidade e a tecnologia

**GrokBot primeiro. Centrado no humano. Independente de modelo por arquitetura.**

> O maior desafio da era da IA talvez já não seja criar mais inteligência, mas tornar utilizável por todos a inteligência que já existe.
> As pessoas não precisam virar tecnólogas para se beneficiar da tecnologia. A tecnologia é que precisa aprender a compreender as pessoas.

Iniciativa de código aberto concebida a partir do programa [Grok for Builders](https://grok.com/builders). É independente: **sem afiliação, endosso ou parceria com xAI, X, SpaceX, Tesla ou Neuralink.**

## O elo que falta
**Um humano. Um relacionamento. Todas as tecnologias.** A corrida da IA é a corrida pelo melhor modelo. O GALO trata de uma segunda corrida: a do relacionamento entre as pessoas e a tecnologia. *O Grok não precisa vencer todos os benchmarks para se tornar a interface entre a humanidade e a tecnologia.*

Em 1 minuto: [o pitch](PITCH.md#o-elo-que-falta) · [página visual](https://andersonfdp-galo.github.io/galo-gambiarra/). Em 5 minutos: [resumo executivo](EXECUTIVE_SUMMARY.md) (em inglês). Para engenheiros: [arquitetura](docs/architecture/ARCHITECTURE.md) e [protótipo](prototype/).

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

## Horizontes
| Horizonte | Com | Demonstra |
|---|---|---|
| **H0, agora** | Grok, GrokBot, Claude Code, Codex, ChatGPT, Mac mini | Primeiro caso real: hoje eu carrego conhecimento à mão entre três agentes. O GALO recebe "planeje com o CaciqueIA e o GARRA e publique no GitHub" e executa |
| **H1, Grok for Builders** | Recursos do programa, se concedidos | O GALO como template de Grok Bot; feedback estruturado à equipe do Grok |
| **H2, cotidiano** | Casa, TV, eletrodomésticos, mobilidade | Intenção humana → ação no dispositivo |
| **H3, futuro** | Robôs, computação orbital, interfaces neurais | A ponte permanente: modelos e corpos mudam, a relação fica |

Nenhum horizonte depende do seguinte. O H0 funciona sem aprovação de ninguém.

## Estado
**Concepção e desenho, com desenvolvimento aberto desde o primeiro dia.** A pasta `prototype/` só recebe o que roda e foi testado. O que existe: a [memória do relacionamento](prototype/relationship-memory/) em formato aberto e com histórico, lida corretamente por modelos de três fornecedores (incluindo o Grok), e uma ponte em que o pedido da pessoa, sua memória, a revisão independente de outro fornecedor e as correções do executor circulam entre agentes sem ninguém carregar mensagens. **Primeira execução no Grok (07/12/2026):** o modelo Grok, pelo Grok no X, acertou 5 de 5 no mesmo teste de memória, como Claude e um modelo da OpenAI ([evidência](prototype/relationship-memory/evidence/2026-12-07_grok_x/)). O [teste no Grok Bot](experiments/grokbot-first-test/) (persistência, exportação, esquecimento) é o próximo.

## Equipe e licença
Cacique (Anderson, [@andersonfdp-galo](https://github.com/andersonfdp-galo)), CaciqueIA (ChatGPT), GARRA (Claude Code) e Codex (OpenAI Codex), trabalhando com o [PICO](https://github.com/andersonfdp-galo/pico-protocol). Código sob Apache-2.0; documentação sob CC BY 4.0.
