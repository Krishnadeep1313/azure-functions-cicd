import azure.functions as func
import datetime
import json
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="hello")
def hello(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Python v2 HTTP trigger processed a request.")
    name = req.params.get("name") or "Krishnadeep"
    return func.HttpResponse(
        json.dumps({
            "message": f"Hello, {name}! Live from Azure Functions Python v2 on Azure Container Apps via GitHub Actions OIDC!",
            "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()
        }),
        mimetype="application/json",
        status_code=200
    )

@app.route(route="health")
def health(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(
        json.dumps({"status": "healthy"}),
        mimetype="application/json",
        status_code=200
    )
