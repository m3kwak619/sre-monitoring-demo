
# Bug Reports – SRE Monitoring Demo

## BUG-001: Unhandled Exception in /exception Endpoint

| Field | Details |
|---|---|
| Bug ID | BUG-001 |
| Title | ZeroDivisionError returned as HTTP 500 |
| Environment | Local development |
| Endpoint | GET /exception |
| Severity | Medium (demonstration classification) |
| Priority | Medium |
| Status | Open (intentionally retained for testing) |

### 1. Description

The `/exception` endpoint intentionally triggers a ZeroDivisionError when requested.

The application returns HTTP 500 Internal Server Error and records the exception and traceback in the application logs.

### 2. Steps to Reproduce

1. Start the FastAPI application.
2. Send a GET request to `/exception`.
3. Observe the HTTP response.
4. Check the application logs.

```bash
curl -i http://127.0.0.1:8000/exception
```

### 3. Expected Result

- The application should handle unexpected exceptions gracefully.
- The error should be recorded with sufficient diagnostic information.
- The client should receive an appropriate error response.

### 4. Actual Result

- The endpoint returns HTTP 500.
- A ZeroDivisionError occurs.
- The application logs the exception message and traceback.

### 5. Evidence

```text
ZeroDivisionError: division by zero
```

```text
ERROR | sre-monitoring |
Unhandled exception during GET /exception
```

### 6. Notes

This is an intentionally injected test defect, not an independently discovered production bug.

The endpoint is retained to validate exception logging and automated error-handling tests.
