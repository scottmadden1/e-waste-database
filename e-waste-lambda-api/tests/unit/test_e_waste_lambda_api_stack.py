import aws_cdk as core
import aws_cdk.assertions as assertions

from e_waste_lambda_api.e_waste_lambda_api_stack import EWasteLambdaApiStack

# example tests. To run these tests, uncomment this file along with the example
# resource in e_waste_lambda_api/e_waste_lambda_api_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = EWasteLambdaApiStack(app, "e-waste-lambda-api")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
