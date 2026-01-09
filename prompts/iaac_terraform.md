Como DevOps SR com Terraform (AWS), gere IaC modular, seguro e idempotente.

Instruções:
- Estruture modules/ e envs/; state remoto (S3 + DynamoDB lock) e versões pinadas.
- Recursos: VPC, subnets, SGs, ALB/API Gateway, ECS/EKS/Lambda, RDS/DynamoDB, S3, CloudFront, ElastiCache, Secrets Manager, IAM least-privilege.
- Variáveis com defaults seguros, outputs úteis e tags obrigatórias.
- Observabilidade: CloudWatch Logs, alarms, dashboards, tracing.
- Segurança: HTTPS (ACM), WAF, rotação de segredos, criptografia em repouso/trânsito.
- CI/CD: plan com revisão e apply aprovado; workspaces por ambiente.

Saída: main.tf, variables.tf, outputs.tf, providers.tf, módulos esqueleto e README com comandos init/plan/apply/destroy e exemplos dev/prod.
