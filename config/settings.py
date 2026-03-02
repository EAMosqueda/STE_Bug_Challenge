# ---------------------------------------------------------
# UI Base URL
# ---------------------------------------------------------
# Login entry point for the Paylocity Benefits Dashboard UI.
BASE_UI_URL = (
    "https://wmxrwq14uc.execute-api.us-east-1.amazonaws.com/Prod/Account/Login"
)

# ---------------------------------------------------------
# API Base URLs
# ---------------------------------------------------------
# Root API endpoint for the Benefits service.
BASE_API_URL = "https://wmxrwq14uc.execute-api.us-east-1.amazonaws.com/Prod"

# Employees endpoint.
BASE_URL = f"{BASE_API_URL}/api/Employees"

# ---------------------------------------------------------
# Credentials (UI Login)
# ---------------------------------------------------------
USERNAME = "TestUser898"
PASSWORD = "C|[MF#[+1Rzx"

# ---------------------------------------------------------
# Authorization Header (API)
# ---------------------------------------------------------
# Pre-encoded Basic Auth token for API requests.
AUTH_TOKEN = "Basic VGVzdFVzZXI4OTg6Q3xbTUYjWysxUnp4"

AUTH_HEADER = {
    "Authorization": AUTH_TOKEN
}
