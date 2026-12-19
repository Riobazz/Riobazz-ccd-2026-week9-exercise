import json


def calculate(a: float, b: float, op: str) -> float:
    op_norm = (op or "").strip().lower()
    if op_norm == "add":
        return a + b
    if op_norm in ("sub", "subtract"):
        return a - b
    if op_norm in ("mul", "multiply"):
        return a * b
    if op_norm in ("div", "divide"):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def _response(status_code: int, payload: dict) -> dict:
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(payload),
    }


def lambda_handler(event, context):
    params = {}
    if event.get("body"):
        try:
            body_data = json.loads(event["body"]) if isinstance(event["body"], str) else event["body"]
            if isinstance(body_data, dict):
                params = body_data
        except json.JSONDecodeError:
            return _response(400, {"error": "Invalid JSON body"})
    elif event.get("queryStringParameters"):
        params = event["queryStringParameters"]
    elif event.get("pathParameters"):
        params = event["pathParameters"]

    if not params or not all(k in params for k in ("a", "b", "op")):
        return _response(400, {"error": "Missing required parameters: a, b, op"})

    try:
        a = float(params["a"])
        b = float(params["b"])
        op = str(params["op"])
        result = calculate(a, b, op)
    except (TypeError, ValueError) as exc:
        return _response(400, {"error": str(exc)})

    return _response(200, {"a": a, "b": b, "op": op, "result": result})
