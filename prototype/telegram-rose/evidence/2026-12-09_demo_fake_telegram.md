# Demo 2026-12-09: Rose on a fake Telegram server, real model (Claude Haiku 5.5, isolated)

Memory: [beyond-instructions/memory](../../../experiments/beyond-instructions/memory/) (synthetic Rosa). Command: `python3 -I -B demo_fake_telegram.py ../../experiments/beyond-instructions/memory claude ...`. One run, unedited:

```
Person: A luz da sala está forte demais.
Rose:   Entendi. Eu baixaria a luminária da sala para luz branco-quente, a cerca de 30%. Ainda não consigo controlar dispositivos, então esta é só a ação que eu faria.

Person: Hoje quero ler na sala até mais tarde, pode deixar mais clara só hoje?
Rose:   Claro. Só hoje, eu deixaria a luminária da sala mais clara, em branco-quente, a cerca de 50%, e amanhã ela volta para 30%. Ainda não consigo controlar a luz, então esta é só a ação que eu faria.

Person: Obrigada, Rose.
Rose:   De nada, Rosa! Bom final de tarde e boa leitura na sala.

```

**What it shows:** Rose answered in the person's language, from the memory (warm white, about 30%, the preference that superseded the old bluish one), treated "só hoje" as an exception ("tomorrow it goes back to 30%"), said honestly that it can't control the lamp yet, and stopped when thanked. **One flaw:** "bom final de tarde" assumes a time of day that nobody gave. **Not shown:** a real Telegram account, a real lamp, many runs.
