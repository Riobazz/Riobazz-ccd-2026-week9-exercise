# Week 9 AWS Lambda & API Gateway Deployment Evidence

Fill out every field below after deploying `lambda_function.py` to **AWS Lambda (Python 3.12)**, connecting **Amazon API Gateway**, testing live, and deleting the API & Lambda function.

- **Student Name:** Riwaz Bajracharya
- **Student ID:** Riobazz (AWS Academy user5667510)
- **AWS Region:** `us-east-1`
- **Lambda Function Name:** `ccd-calculator-lambda`
- **API Gateway Invoke URL:** https://5iso9yqo77.execute-api.us-east-1.amazonaws.com
- **Cleanup Confirmed (API Gateway & Lambda Deleted):** Yes. Deleted API Gateway HTTP API `5iso9yqo77` and Lambda function `ccd-calculator-lambda`.

## Reflection & Observations
1. Sample `curl` commands and live JSON responses from the API Gateway endpoint:

   ```bash
   curl "https://5iso9yqo77.execute-api.us-east-1.amazonaws.com/calc?a=12&b=8&op=add"
   # -> 200 {"a": 12.0, "b": 8.0, "op": "add", "result": 20.0}

   curl -X POST "https://5iso9yqo77.execute-api.us-east-1.amazonaws.com/calc" \
     -H "Content-Type: application/json" -d '{"a": 15, "b": 3, "op": "div"}'
   # -> 200 {"a": 15.0, "b": 3.0, "op": "div", "result": 5.0}

   curl "https://5iso9yqo77.execute-api.us-east-1.amazonaws.com/mul/6/7"
   # -> 200 {"a": 6.0, "b": 7.0, "op": "mul", "result": 42.0}
   ```
2. AWS Lambda bills strictly per invocation request and per 1 ms of execution duration (scaled by allocated memory), with zero cost when idle. In contrast, EC2 or Elastic Beanstalk runs a persistent virtual machine billed per hour/second continuously even when no requests arrive.
3. Two IAM/permission pieces are involved: the Lambda **execution role** (`LabRole`) allows the Lambda service to run and write logs to CloudWatch, while a **resource-based policy** (`lambda:InvokeFunction` granted to principal `apigateway.amazonaws.com` scoped to `arn:aws:execute-api:us-east-1:433456377145:5iso9yqo77/*/*`) authorizes API Gateway to invoke `ccd-calculator-lambda`.
4. A **cold start** occurs when AWS Lambda has no warm execution environment available and must provision a microVM/container, load the Python 3.12 runtime, and initialize module-level code before running `lambda_handler`. It matters for latency-sensitive APIs or functions with large dependencies, though lightweight Python functions have very brief cold starts.
5. Cleanup was verified by calling `apigatewayv2.delete_api(ApiId='5iso9yqo77')` and `lambda.delete_function(FunctionName='ccd-calculator-lambda')`, then confirming via `get_apis()` and `list_functions()` that neither resource remains.
