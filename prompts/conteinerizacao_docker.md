Como DevOps SR, leia o repositório e gere um Dockerfile otimizado, seguro e reprodutível.

Instruções:
- Detecte a stack e crie multi-stage (deps → build → runtime).
- Imagens leves (alpine/distroless), usuário não-root, cache eficiente.
- .dockerignore, pins de versão e verificação de CVEs (sugira trivy).
- Healthcheck, ENV/ARG, /app, porta e ENTRYPOINT/CMD adequados.
- Opcional: docker-compose (app, db, cache) com volumes e redes.
- Logs, sinais (SIGTERM) e graceful shutdown documentados.

Saída:
- Dockerfile completo para este projeto.
- Opcional: docker-compose.yml de desenvolvimento.
- Passos de build e execução (dev/prod) e dicas de otimização.
