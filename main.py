"""
Main test framework entry point.
Orchestrates authentication, API client setup, and test execution.
"""
import sys
import yaml
from pathlib import Path
from auth import AuthClient
from api_client import APIClient
from test_engine import TestEngine
from mock_components import MockSSH, MockRDP


def load_config(config_path: str) -> dict:
    """
    Load configuration from YAML file.

    Args:
        config_path: Path to the YAML configuration file

    Returns:
        Configuration dictionary
    """
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        print(f"✓ Configuration loaded from: {config_path}\n")
        return config
    except FileNotFoundError:
        print(f"✗ Configuration file not found: {config_path}")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"✗ Error parsing YAML configuration: {str(e)}")
        sys.exit(1)


def main():
    """Main entry point for the test framework."""

    print("="*70)
    print("VMware Avi Load Balancer - Test Automation Framework")
    print("="*70)

    # Load configuration
    config_path = Path(__file__).parent / "config.yaml"
    config = load_config(str(config_path))

    # Initialize authentication
    print("\n" + "="*70)
    print("STEP 1: AUTHENTICATION")
    print("="*70)

    api_config = config.get("api", {})
    credentials = config.get("credentials", {})

    base_url = api_config.get("base_url")
    timeout = api_config.get("timeout", 30)
    username = credentials.get("username")
    password = credentials.get("password")

    # Create auth client and authenticate
    auth_client = AuthClient(base_url, timeout)

    if not auth_client.authenticate(username, password):
        print("\n✗ Authentication failed. Exiting.")
        sys.exit(1)

    # Initialize API client
    print("\n" + "="*70)
    print("STEP 2: API CLIENT INITIALIZATION")
    print("="*70)

    auth_headers = auth_client.get_auth_headers()
    api_client = APIClient(base_url, auth_headers, timeout)

    print(f"✓ API client initialized with base URL: {base_url}")

    # Initialize mock components (demonstration)
    print("\n" + "="*70)
    print("STEP 3: INITIALIZING MOCK COMPONENTS")
    print("="*70)

    # Demonstrate SSH mock
    ssh = MockSSH("192.168.1.10", "admin")
    ssh.connect()
    ssh.execute_command("ls")
    ssh.disconnect()

    print()

    # Demonstrate RDP mock
    rdp = MockRDP("192.168.1.20", "Administrator")
    rdp.connect()
    rdp.validate_remote_access()
    rdp.execute_command("ipconfig")
    rdp.disconnect()

    # Initialize test engine
    print("\n" + "="*70)
    print("STEP 4: TEST ENGINE INITIALIZATION")
    print("="*70)

    parallel_config = config.get("parallel_execution", {})
    max_workers = parallel_config.get("max_workers", 4)

    test_engine = TestEngine(api_client, config, max_workers)
    print(f"✓ Test engine initialized with max_workers={max_workers}")

    # Execute test cases
    print("\n" + "="*70)
    print("STEP 5: TEST EXECUTION")
    print("="*70)

    test_cases = config.get("test_cases", [])

    if not test_cases:
        print("✗ No test cases found in configuration")
        sys.exit(1)

    # Execute test cases (parallel or sequential)
    parallel_enabled = parallel_config.get("enabled", True)

    if parallel_enabled and len(test_cases) > 1:
        results = test_engine.execute_parallel(test_cases)
    else:
        results = []
        for test_case in test_cases:
            case_results = test_engine.execute_test_case(test_case)
            results.extend(case_results)

    # Print summary
    test_engine.print_summary(results)

    # Determine exit code
    failed_count = sum(1 for r in results if r.status == "FAIL")
    if failed_count > 0:
        print(f"✗ Test execution completed with {failed_count} failure(s)")
        sys.exit(1)
    else:
        print("✓ All tests passed successfully!")
        sys.exit(0)


if __name__ == "__main__":
    main()
