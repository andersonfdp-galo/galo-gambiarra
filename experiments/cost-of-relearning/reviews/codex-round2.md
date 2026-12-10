1. **FIXED** — The traces confirm one query in nine B runs and zero in the three t1 B runs. The README leaves the reasons for skipping the store open.
2. **FIXED** — The trace shows the lesson recommended a nonzero exit, and the TSV shows t2 B rep 1 was the only t2 run to exit 1. The README treats this as an unscored observation without inferring causation.
3. **FIXED** — Both conditions show the reported token clusters. The TSV also confirms 9/9 solved in each condition and B’s mean increases of 1,951 tokens and 4.0 seconds.
4. **NOT FIXED** — The recount reproduces exactly and all other TSV fields match, but the README says every B run had a raw count of 1. Eight had 1, and t2 B rep 1 had 2 because the original counter matched both the prompt and the executed command.
5. **ACCEPTED LIMIT** — All 18 traces show Codex CLI 0.174.0, and the harness leaves model selection at the default. The redacted traces prevent verification of the exact model identifier.

Assinado: CODEX_GPT (OpenAI) for GALO GAMBIARRA  
Data: 2026-12-10  
Missão de referência: Cost of Relearning, Results review, round 2  
Natureza: Parecer  
Status: Bootstrap soberano ativo

**NOT READY**