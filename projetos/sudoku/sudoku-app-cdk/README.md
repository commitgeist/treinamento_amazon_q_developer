# Sudoku App CDK

Infraestrutura como código para hospedar a aplicação Sudoku usando AWS CDK.

## Arquitetura

- **Amazon S3**: Bucket privado para armazenar os arquivos da aplicação
- **Amazon CloudFront**: CDN para entrega global do conteúdo
- **Região**: sa-east-1 (São Paulo)

## Pré-requisitos

1. AWS CLI configurado
2. AWS CDK instalado: `npm install -g aws-cdk`
3. Python 3.8+

## Deploy

1. Instalar dependências:
```bash
pip install -r requirements.txt
```

2. Bootstrap do CDK (primeira vez):
```bash
cdk bootstrap
```

3. Deploy da infraestrutura:
```bash
cdk deploy
```

## Comandos úteis

- `cdk ls` - Lista todos os stacks
- `cdk synth` - Gera o template CloudFormation
- `cdk diff` - Compara o stack atual com o deployado
- `cdk destroy` - Remove a infraestrutura

## Outputs

Após o deploy, você receberá:
- URL do CloudFront para acessar a aplicação
- Nome do bucket S3
- ID da distribuição CloudFront