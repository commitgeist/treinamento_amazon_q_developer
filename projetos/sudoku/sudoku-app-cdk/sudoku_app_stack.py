from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_cloudfront as cloudfront,
    aws_cloudfront_origins as origins,
    aws_s3_deployment as s3deploy,
    RemovalPolicy,
    CfnOutput
)
from constructs import Construct

class SudokuAppStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Bucket S3 privado para hospedar os arquivos
        bucket = s3.Bucket(
            self, "SudokuAppBucket",
            bucket_name=f"s-sudoku-app-{self.account}-{self.region}",
            public_read_access=False,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True
        )

        # Origin Access Identity para CloudFront
        oai = cloudfront.OriginAccessIdentity(
            self, "SudokuAppOAI",
            comment="OAI for Sudoku App"
        )

        # Permitir acesso do CloudFront ao bucket
        bucket.grant_read(oai)

        # Distribuição CloudFront
        distribution = cloudfront.Distribution(
            self, "SudokuAppDistribution",
            default_behavior=cloudfront.BehaviorOptions(
                origin=origins.S3BucketOrigin.with_origin_access_identity(
                    bucket=bucket,
                    origin_access_identity=oai
                ),
                viewer_protocol_policy=cloudfront.ViewerProtocolPolicy.REDIRECT_TO_HTTPS,
                cache_policy=cloudfront.CachePolicy.CACHING_OPTIMIZED
            ),
            default_root_object="index.html",
            price_class=cloudfront.PriceClass.PRICE_CLASS_100
        )

        # Deploy dos arquivos da aplicação
        s3deploy.BucketDeployment(
            self, "SudokuAppDeployment",
            sources=[
                s3deploy.Source.asset("../", exclude=[
                    "sudoku-app-cdk/**",
                    "**/__pycache__/**", 
                    "**/.git/**",
                    "**/.venv/**",
                    "**/node_modules/**",
                    "**/*.pyc",
                    "**/.DS_Store"
                ])
            ],
            destination_bucket=bucket,
            distribution=distribution,
            distribution_paths=["/*"],
            retain_on_delete=False
        )

        # Outputs
        CfnOutput(
            self, "BucketName",
            value=bucket.bucket_name,
            description="Nome do bucket S3"
        )

        CfnOutput(
            self, "DistributionDomainName",
            value=distribution.distribution_domain_name,
            description="URL do CloudFront"
        )

        CfnOutput(
            self, "DistributionId",
            value=distribution.distribution_id,
            description="ID da distribuição CloudFront"
        )