# VMware Avi Load Balancer - Test Automation Framework

A comprehensive Python-based test automation framework for interacting with VMware Avi Load Balancer APIs. This framework demonstrates configuration-driven automation, parallel task execution, and modular test structure.

## Features

- **Configuration-Driven**: All configurations stored in YAML files
- **Modular Architecture**: Separate modules for authentication, API interaction, and test execution
- **Parallel Execution**: Support for executing multiple test cases in parallel using threading
- **4-Stage Workflow**: Pre-Fetcher, Pre-Validation, Task/Trigger, and Post-Validation stages
- **Mock Components**: Stubbed SSH and RDP implementations for testing without real connections
- **Comprehensive Logging**: Detailed output and results summary

## Project Structure

```
Assignment/
├── main.py                 # Main entry point
├── auth.py                 # Authentication client for API access
├── api_client.py          # API client for load balancer interactions
├── test_engine.py         # Test execution engine with 4-stage workflow
├── mock_components.py     # Mock SSH and RDP components
├── config.yaml            # Configuration file (API endpoints, credentials, test cases)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Access to the mock API server: `https://semantic-brandea-banao-dc049ed0.koyeb.app/`

## Installation

### 1. Clone or navigate to the project directory

```bash
cd /Users/pranavsharma/Desktop/Python/Assignment
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### config.yaml

The framework is configured through the `config.yaml` file. Key sections:

#### API Configuration
```yaml
api:
  base_url: "https://semantic-brandea-banao-dc049ed0.koyeb.app"
  register_endpoint: "/register"
  login_endpoint: "/login1"
  timeout: 30
```

#### Credentials
```yaml
credentials:
  username: "your_username"
  password: "your_password"
```

**Important**: Update the username and password in `config.yaml` with your credentials.

#### Test Cases
```yaml
test_cases:
  - name: "Test Case Name"
    target_vs_name: "virtual-service-name"
    stages:
      - name: "Pre-Fetcher"
      - name: "Pre-Validation"
      - name: "Task/Trigger"
        payload:
          enabled: false
      - name: "Post-Validation"
```

#### Parallel Execution
```yaml
parallel_execution:
  enabled: true
  max_workers: 4
  method: "threading"  # Options: threading, multiprocessing, asyncio
```

## API Workflow

### Step 1: Registration (Automatic)
- **Method**: POST
- **Endpoint**: `/register`
- **Body**: `{"username": "your_username", "password": "your_password"}`

### Step 2: Login (Automatic)
- **Method**: POST
- **Endpoint**: `/login1`
- **Auth**: Basic Auth (username:password)
- **Response**: Session token

### Step 3: API Interactions
All subsequent API calls use the token as Bearer token in the Authorization header:
```
Authorization: Bearer <your_token>
```

## Test Execution Stages

### Stage 1: Pre-Fetcher
- Fetches all tenants from the API
- Fetches all virtual services from the API
- Fetches all service engines from the API
- Logs resource counts and names

### Stage 2: Pre-Validation
- Identifies the specific Virtual Service by name (e.g., `backend-vs-t1r_1000-1`)
- Validates that `"enabled": true` before proceeding
- Stores the UUID for subsequent stages

### Stage 3: Task/Trigger
- Uses the Virtual Service UUID from pre-validation
- Sends a PUT request with payload `{"enabled": false}`
- Disables the Virtual Service

### Stage 4: Post-Validation (Optional)
- Retrieves the Virtual Service using its UUID
- Verifies that `"enabled": false` to confirm successful disabling

## Running the Framework

### Execute All Test Cases

```bash
python main.py
```

### Expected Output

```
======================================================================
VMware Avi Load Balancer - Test Automation Framework
======================================================================

======================================================================
STEP 1: AUTHENTICATION
======================================================================
✓ Registration successful for user: testuser
✓ Login successful. Token acquired: a1b2c3d4-e5f6-7...

======================================================================
STEP 2: API CLIENT INITIALIZATION
======================================================================
✓ API client initialized with base URL: https://semantic-brandea-banao-dc049ed0.koyeb.app

======================================================================
STEP 3: INITIALIZING MOCK COMPONENTS
======================================================================
MOCK_SSH: Connecting to host 192.168.1.10 as admin...
✓ MOCK_SSH: Connection established to 192.168.1.10
...

======================================================================
STEP 5: TEST EXECUTION
======================================================================
[Test case execution with 4 stages...]

======================================================================
TEST EXECUTION SUMMARY
======================================================================
...
```

## Module Documentation

### auth.py - Authentication Client
Handles user registration and login with the mock API server.

**Key Classes:**
- `AuthClient`: Manages authentication flow and token handling

**Key Methods:**
- `register(username, password)`: Register a new user
- `login(username, password)`: Login and retrieve session token
- `authenticate(username, password)`: Complete auth flow (register + login)
- `get_auth_headers()`: Get authorization headers for API requests

### api_client.py - API Client
Provides methods for interacting with the load balancer API.

**Key Classes:**
- `APIClient`: Handles all HTTP requests to the API

**Key Methods:**
- `get_tenants()`: Fetch all tenants
- `get_virtual_services()`: Fetch all virtual services
- `get_service_engines()`: Fetch all service engines
- `get_virtual_service(uuid)`: Fetch a specific virtual service
- `update_virtual_service(uuid, payload)`: Update a virtual service using PUT
- `find_virtual_service_by_name(name)`: Find a virtual service by name

### test_engine.py - Test Execution Engine
Orchestrates the 4-stage test workflow and handles parallel execution.

**Key Classes:**
- `TestStage`: Enum for test stages
- `TestResult`: Data class for storing test results
- `TestEngine`: Main test execution engine

**Key Methods:**
- `execute_pre_fetcher(test_case)`: Execute stage 1
- `execute_pre_validation(test_case)`: Execute stage 2
- `execute_task_trigger(test_case)`: Execute stage 3
- `execute_post_validation(test_case)`: Execute stage 4
- `execute_test_case(test_case)`: Execute complete workflow
- `execute_parallel(test_cases)`: Execute multiple test cases in parallel
- `print_summary(results)`: Print execution summary

### mock_components.py - Mock Components
Provides stubbed implementations of SSH and RDP without requiring real connections.

**Key Classes:**
- `MockSSH`: Mock SSH client with simulated commands
- `MockRDP`: Mock RDP client with simulated commands

**Key Methods:**
- `connect()`: Simulate connection
- `execute_command(command)`: Simulate command execution
- `disconnect()`: Simulate disconnection
- `validate_remote_access()`: Validate access capabilities

## Troubleshooting

### Authentication Failures
- Verify credentials in `config.yaml`
- Check that the mock API server is accessible
- Ensure the username and password are correctly formatted

### API Request Failures
- Check network connectivity to `https://semantic-brandea-banao-dc049ed0.koyeb.app`
- Verify the authorization token is valid
- Ensure the virtual service name matches exactly in the API

### Virtual Service Not Found
- Use the Pre-Fetcher output to see available virtual service names
- Verify the target virtual service name in `config.yaml`
- Confirm the virtual service exists in the load balancer

## Advanced Usage

### Adding Custom Test Cases

Edit `config.yaml` to add new test cases:

```yaml
test_cases:
  - name: "My Custom Test"
    target_vs_name: "another-virtual-service"
    stages:
      - name: "Pre-Fetcher"
      - name: "Pre-Validation"
      - name: "Task/Trigger"
        payload:
          enabled: false
      - name: "Post-Validation"
```

### Adjusting Parallel Workers

Modify the `max_workers` setting in `config.yaml`:

```yaml
parallel_execution:
  max_workers: 8  # Increase from default 4
```

### Using Different Execution Methods

Change the execution method in `config.yaml`:

```yaml
parallel_execution:
  method: "asyncio"  # Switch to asyncio instead of threading
```

## API Reference

### Mock API Endpoints Used

- `POST /register` - User registration
- `POST /login1` - User login
- `GET /api/tenant` - List all tenants
- `GET /api/virtualservice` - List all virtual services
- `GET /api/serviceengine` - List all service engines
- `GET /api/virtualservice/<uuid>` - Get specific virtual service
- `PUT /api/virtualservice/<uuid>` - Update virtual service

## Error Handling

The framework includes comprehensive error handling:
- Network errors are caught and logged
- Failed stages prevent progression to subsequent stages
- All errors are reported in the final summary
- Exit codes indicate success (0) or failure (1)

## Performance Considerations

- **Threading**: Best for I/O-bound operations (API calls). Uses Python threading module.
- **Multiprocessing**: Best for CPU-bound operations. Requires explicit serialization.
- **Asyncio**: Most efficient for many concurrent I/O operations.

Current configuration uses threading, which is optimal for API-heavy workloads.

## Future Enhancements

- [ ] Support for more complex test workflows
- [ ] Database logging and reporting
- [ ] Test result caching and comparison
- [ ] Integration with CI/CD pipelines
- [ ] Performance metrics collection
- [ ] Support for multiple load balancer environments

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the mock API server documentation
3. Verify configuration files match the expected format
4. Check network connectivity to the API server

## License

This framework is provided for assignment purposes.

## Author

Candidate Submission - January 2026
