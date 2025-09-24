from aws_cdk import (
    Stack, Duration,
    aws_lambda as _lambda,
    aws_apigateway as apigw,
    aws_dynamodb as dynamodb,          # ➜ NEW
    # aws_iam as iam,                  # (optional) if you want inline policy instead
)
from constructs import Construct
from pathlib import Path

class EWasteLambdaApiStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        fn = _lambda.Function(
            self, "GetItem",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="handler.handler",
            code=_lambda.Code.from_asset(str(Path(__file__).parent.parent / "lambda")),
            memory_size=256,
            timeout=Duration.seconds(5),
            environment={
                "TABLE_NAME": "e-waste-database",   # ➜ pass table name to the function
            },
        )

        # Import the EXISTING table (created in console) and grant read perms
        table = dynamodb.Table.from_table_name(self, "EWasteTable", "e-waste-database")
        table.grant_read_data(fn)  # GetItem/Query/Scan/BatchGet

        # (Optional) Narrow to just GetItem with an inline policy:
        # iam.PolicyStatement(
        #     actions=["dynamodb:GetItem"],
        #     resources=["arn:aws:dynamodb:ap-southeast-2:<ACCOUNT_ID>:table/e-waste-database"]
        # )

        api = apigw.RestApi(
            self, "e-waste-api",
            deploy_options=apigw.StageOptions(stage_name="prod"),
            default_cors_preflight_options=apigw.CorsOptions(
                allow_origins=apigw.Cors.ALL_ORIGINS,
                allow_methods=apigw.Cors.ALL_METHODS,
            ),
        )

        item_search = api.root.add_resource("item-search")
        item_search.add_method("GET", apigw.LambdaIntegration(fn))   # GET /item-search -> Lambda
