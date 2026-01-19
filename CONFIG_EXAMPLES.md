# Example: Multiple Test Cases Configuration
# This file demonstrates how to configure multiple test cases for parallel execution

# Uncomment and use this configuration if you want to run multiple test cases in parallel
# Replace the test_cases section in config.yaml with this

test_cases_example:
  - name: "Test Case 1: Disable Virtual Service A"
    target_vs_name: "backend-vs-t1r_1000-1"
    stages:
      - name: "Pre-Fetcher"
        description: "Fetch all tenants, virtual services, and service engines"
      - name: "Pre-Validation"
        description: "Validate target virtual service is enabled"
      - name: "Task/Trigger"
        description: "Disable the virtual service"
        payload:
          enabled: false
      - name: "Post-Validation"
        description: "Verify virtual service is disabled"

  - name: "Test Case 2: Disable Virtual Service B"
    target_vs_name: "frontend-vs-t1r_2000-1"
    stages:
      - name: "Pre-Fetcher"
        description: "Fetch all tenants, virtual services, and service engines"
      - name: "Pre-Validation"
        description: "Validate target virtual service is enabled"
      - name: "Task/Trigger"
        description: "Disable the virtual service"
        payload:
          enabled: false
      - name: "Post-Validation"
        description: "Verify virtual service is disabled"

  - name: "Test Case 3: Disable Virtual Service C"
    target_vs_name: "api-vs-t1r_3000-1"
    stages:
      - name: "Pre-Fetcher"
        description: "Fetch all tenants, virtual services, and service engines"
      - name: "Pre-Validation"
        description: "Validate target virtual service is enabled"
      - name: "Task/Trigger"
        description: "Disable the virtual service"
        payload:
          enabled: false
      - name: "Post-Validation"
        description: "Verify virtual service is disabled"

# Parallel Execution Configuration
parallel_execution_example:
  enabled: true
  max_workers: 4      # Run up to 4 test cases in parallel
  method: "threading" # Use threading for parallel execution

# Notes on Parallel Execution:
# - With max_workers: 4, up to 4 test cases run simultaneously
# - Thread-safe context management ensures no data conflicts
# - Each test case maintains its own state and UUID context
# - Results are aggregated and printed in the summary
# - Execution time is typically 1/N of sequential time (where N is number of workers)
