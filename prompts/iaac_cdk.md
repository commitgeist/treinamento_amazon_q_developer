Como DevOps SR com AWS CDK, gere IaC seguro e econômico para a aplicação.

Instruções:
- Detecte o tipo de app e proponha: VPC, subnets, ECS/EKS/Lambda, ALB/API Gateway, RDS/DynamoDB, S3, CloudFront, ElastiCache, Secrets Manager.
- CDK TS/Python: stacks modulares, parâmetros, tags e IAM least-privilege.
- Observabilidade: CloudWatch Logs, métricas/alarms, X-Ray/OpenTelemetry e dashboards.
- Segurança de rede: SGs, NACLs, HTTPS (ACM), WAF, subnets privadas e egress control.
- Deploy: CodePipeline/GitHub Actions; blue/green ou canary.
- Outputs úteis (endpoints, ARNs) e variáveis de ambiente.

Saída: estrutura CDK (app, stacks, bin), README de deploy, comandos cdk synth/deploy e diagramas simples com defaults seguros.
