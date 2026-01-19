# Quick Start Guide

## Step 1: Install Dependencies

```bash
cd /Users/pranavsharma/Desktop/Python/Assignment
pip install -r requirements.txt
```

## Step 2: Update Configuration (IMPORTANT)

Edit `config.yaml` and update your credentials:

```yaml
credentials:
  username: "your_username"  # Change this
  password: "your_password"  # Change this
```

Replace `your_username` and `your_password` with your own credentials for the mock API.

## Step 3: Run the Framework

```bash
python main.py
```

## What the Framework Does

1. **Authenticates** with the mock API server (registers if needed, then logs in)
2. **Demonstrates** mock SSH and RDP components
3. **Fetches** all tenants, virtual services, and service engines
4. **Finds** the target virtual service: `backend-vs-t1r_1000-1`
5. **Validates** that it's currently enabled
6. **Disables** the virtual service using a PUT request
7. **Verifies** that it's now disabled
8. **Reports** the results with a comprehensive summary

## Expected Workflow

The framework executes 4 stages for each test case:

### Pre-Fetcher (Stage 1)
- Fetches all resources from the API
- Logs counts: tenants, virtual services, service engines

### Pre-Validation (Stage 2)
- Finds the virtual service: `backend-vs-t1r_1000-1`
- Verifies it's enabled (enabled: true)
- Extracts its UUID for the next stage

### Task/Trigger (Stage 3)
- Sends PUT request to disable the virtual service
- Payload: `{"enabled": false}`

### Post-Validation (Stage 4)
- Fetches the virtual service again
- Confirms it's disabled (enabled: false)

## Troubleshooting

### "Connection refused" or timeout errors
- Check your internet connection
- Verify the API server is accessible: https://semantic-brandea-banao-dc049ed0.koyeb.app
- Check if firewall is blocking outbound HTTPS connections

### "Virtual Service not found" error
- The target virtual service might not exist in your sandbox
- Run the framework to see what virtual services are available
- Update `config.yaml` with the correct virtual service name

### "Authentication failed" error
- Verify your username and password in `config.yaml`
- Try registering a new account with different credentials
- Ensure special characters in password are properly quoted in YAML

## Project Files Overview

- **main.py** - Entry point, orchestrates the entire workflow
- **auth.py** - Handles registration and login
- **api_client.py** - Makes API requests to fetch/update resources
- **test_engine.py** - Implements the 4-stage test workflow
- **mock_components.py** - Mock SSH/RDP implementations
- **config.yaml** - Configuration (endpoints, credentials, test cases)
- **requirements.txt** - Python package dependencies
- **README.md** - Comprehensive documentation

## Next Steps

Once you've successfully run the framework:
1. Review the test results
2. Try adding more test cases in `config.yaml`
3. Experiment with parallel execution by adding multiple test cases
4. Customize the mock component behavior for your needs

Good luck with your assignment!
