Como Engenheiro SR de Testes, escreva testes unitários claros usando Arrange-Act-Assert (AAA/ACT).

Instruções:
- Cubra casos felizes, bordas e erros; foque nas regras de negócio críticas.
- Determinismo: mocks/stubs para I/O (HTTP, DB, clock, UUID); evite sleeps/random.
- Nomes descritivos: should_doX_when_Y.
- Estruture given/when/then; minimize fixtures acopladas.
- Valide contratos (schemas), idempotência e mensagens de erro úteis.
- Cobertura útil (linhas/branches) sem perseguir 100% cegamente.
- Integre no CI com relatórios; falhas devem explicar o problema.

Saída: exemplos no framework do projeto (jest/vitest/pytest/junit), helpers de mocks, fixtures mínimos e comandos para executar local/CI.
