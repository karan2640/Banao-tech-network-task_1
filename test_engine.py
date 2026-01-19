"""
Test execution engine module.
Implements the 4-stage test workflow with parallel execution support.
"""
import threading
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum


class TestStage(Enum):
    """Enumeration of test execution stages."""
    PRE_FETCHER = "Pre-Fetcher"
    PRE_VALIDATION = "Pre-Validation"
    TASK_TRIGGER = "Task/Trigger"
    POST_VALIDATION = "Post-Validation"


@dataclass
class TestResult:
    """Data class to store test execution results."""
    test_case_name: str
    stage: TestStage
    status: str  # "PASS", "FAIL", "SKIP"
    message: str
    details: Optional[Dict] = None


class TestEngine:
    """Main test execution engine with parallel execution support."""

    def __init__(self, api_client, config: Dict, max_workers: int = 4):
        """
        Initialize the test engine.

        Args:
            api_client: Configured API client instance
            config: Configuration dictionary from YAML
            max_workers: Maximum number of parallel workers
        """
        self.api_client = api_client
        self.config = config
        self.max_workers = max_workers
        self.results: List[TestResult] = []
        self.lock = threading.Lock()

    def execute_pre_fetcher(self, test_case: Dict) -> TestResult:
        """
        Execute Pre-Fetcher stage.
        Fetch all tenants, virtual services, and service engines.

        Args:
            test_case: Test case configuration

        Returns:
            TestResult object
        """
        print("\n" + "="*70)
        print(f"STAGE 1: PRE-FETCHER")
        print("="*70)

        try:
            # Fetch tenants
            tenants = self.api_client.get_tenants()

            # Fetch virtual services
            services = self.api_client.get_virtual_services()

            # Fetch service engines
            engines = self.api_client.get_service_engines()

            if tenants is not None and services is not None and engines is not None:
                result = TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.PRE_FETCHER,
                    status="PASS",
                    message="Successfully fetched all resources",
                    details={
                        "tenants_count": len(tenants),
                        "virtual_services_count": len(services),
                        "service_engines_count": len(engines)
                    }
                )
                return result
            else:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.PRE_FETCHER,
                    status="FAIL",
                    message="Failed to fetch one or more resource types"
                )
        except Exception as e:
            return TestResult(
                test_case_name=test_case["name"],
                stage=TestStage.PRE_FETCHER,
                status="FAIL",
                message=f"Exception during pre-fetcher: {str(e)}"
            )

    def execute_pre_validation(self, test_case: Dict) -> TestResult:
        """
        Execute Pre-Validation stage.
        Identify and validate the target Virtual Service.

        Args:
            test_case: Test case configuration

        Returns:
            TestResult object
        """
        print("\n" + "="*70)
        print(f"STAGE 2: PRE-VALIDATION")
        print("="*70)

        try:
            target_vs_name = test_case.get("target_vs_name")
            print(f"Searching for Virtual Service: {target_vs_name}")

            # Find the target virtual service
            vs = self.api_client.find_virtual_service_by_name(target_vs_name)

            if not vs:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.PRE_VALIDATION,
                    status="FAIL",
                    message=f"Virtual Service '{target_vs_name}' not found"
                )

            # Validate that it's enabled
            vs_uuid = vs.get("uuid")
            vs_data = self.api_client.get_virtual_service(vs_uuid)

            if not vs_data:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.PRE_VALIDATION,
                    status="FAIL",
                    message=f"Failed to retrieve Virtual Service details for {target_vs_name}"
                )

            is_enabled = vs_data.get("enabled", False)
            print(f"✓ Found Virtual Service: {target_vs_name}")
            print(f"  UUID: {vs_uuid}")
            print(f"  Enabled: {is_enabled}")

            if is_enabled:
                result = TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.PRE_VALIDATION,
                    status="PASS",
                    message=f"Virtual Service '{target_vs_name}' is enabled",
                    details={
                        "vs_name": target_vs_name,
                        "vs_uuid": vs_uuid,
                        "enabled": is_enabled
                    }
                )
                # Store UUID for next stage
                self._store_context(test_case["name"], {"vs_uuid": vs_uuid})
                return result
            else:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.PRE_VALIDATION,
                    status="FAIL",
                    message=f"Virtual Service '{target_vs_name}' is not enabled (enabled={is_enabled})"
                )

        except Exception as e:
            return TestResult(
                test_case_name=test_case["name"],
                stage=TestStage.PRE_VALIDATION,
                status="FAIL",
                message=f"Exception during pre-validation: {str(e)}"
            )

    def execute_task_trigger(self, test_case: Dict) -> TestResult:
        """
        Execute Task/Trigger stage.
        Send PUT request to disable the Virtual Service.

        Args:
            test_case: Test case configuration

        Returns:
            TestResult object
        """
        print("\n" + "="*70)
        print(f"STAGE 3: TASK/TRIGGER")
        print("="*70)

        try:
            context = self._get_context(test_case["name"])
            vs_uuid = context.get("vs_uuid")

            if not vs_uuid:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.TASK_TRIGGER,
                    status="FAIL",
                    message="UUID not available from pre-validation stage"
                )

            # Get the payload from config
            payload = test_case.get("stages", [{}])[2].get(
                "payload", {"enabled": False})

            print(f"Disabling Virtual Service (UUID: {vs_uuid})")
            print(f"Payload: {json.dumps(payload)}")

            # Send PUT request
            response = self.api_client.update_virtual_service(vs_uuid, payload)

            if not response:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.TASK_TRIGGER,
                    status="FAIL",
                    message="Failed to update Virtual Service"
                )

            is_enabled = response.get("enabled", True)
            print(f"✓ Virtual Service updated successfully")
            print(f"  New enabled status: {is_enabled}")

            if not is_enabled:
                result = TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.TASK_TRIGGER,
                    status="PASS",
                    message="Virtual Service disabled successfully",
                    details={
                        "vs_uuid": vs_uuid,
                        "enabled": is_enabled,
                        "payload_sent": payload
                    }
                )
                return result
            else:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.TASK_TRIGGER,
                    status="FAIL",
                    message=f"Virtual Service still enabled after update (enabled={is_enabled})"
                )

        except Exception as e:
            return TestResult(
                test_case_name=test_case["name"],
                stage=TestStage.TASK_TRIGGER,
                status="FAIL",
                message=f"Exception during task trigger: {str(e)}"
            )

    def execute_post_validation(self, test_case: Dict) -> TestResult:
        """
        Execute Post-Validation stage.
        Verify that the Virtual Service is now disabled.

        Args:
            test_case: Test case configuration

        Returns:
            TestResult object
        """
        print("\n" + "="*70)
        print(f"STAGE 4: POST-VALIDATION")
        print("="*70)

        try:
            context = self._get_context(test_case["name"])
            vs_uuid = context.get("vs_uuid")
            target_vs_name = test_case.get("target_vs_name")

            if not vs_uuid:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.POST_VALIDATION,
                    status="FAIL",
                    message="UUID not available from pre-validation stage"
                )

            print(f"Verifying Virtual Service '{target_vs_name}' is disabled")
            print(f"UUID: {vs_uuid}")

            # Fetch the virtual service to verify
            vs_data = self.api_client.get_virtual_service(vs_uuid)

            if not vs_data:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.POST_VALIDATION,
                    status="FAIL",
                    message="Failed to retrieve Virtual Service for verification"
                )

            is_enabled = vs_data.get("enabled", True)
            print(f"✓ Virtual Service status verified")
            print(f"  Enabled: {is_enabled}")

            if not is_enabled:
                result = TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.POST_VALIDATION,
                    status="PASS",
                    message=f"Virtual Service '{target_vs_name}' is confirmed disabled",
                    details={
                        "vs_name": target_vs_name,
                        "vs_uuid": vs_uuid,
                        "enabled": is_enabled
                    }
                )
                return result
            else:
                return TestResult(
                    test_case_name=test_case["name"],
                    stage=TestStage.POST_VALIDATION,
                    status="FAIL",
                    message=f"Virtual Service is still enabled (enabled={is_enabled})"
                )

        except Exception as e:
            return TestResult(
                test_case_name=test_case["name"],
                stage=TestStage.POST_VALIDATION,
                status="FAIL",
                message=f"Exception during post-validation: {str(e)}"
            )

    def execute_test_case(self, test_case: Dict) -> List[TestResult]:
        """
        Execute a complete test case through all 4 stages.

        Args:
            test_case: Test case configuration

        Returns:
            List of TestResult objects from all stages
        """
        print(f"\n{'#'*70}")
        print(f"EXECUTING TEST CASE: {test_case['name']}")
        print(f"{'#'*70}")

        test_results = []

        # Stage 1: Pre-Fetcher
        result = self.execute_pre_fetcher(test_case)
        test_results.append(result)

        if result.status != "PASS":
            print(f"⚠ Skipping remaining stages due to pre-fetcher failure")
            return test_results

        # Stage 2: Pre-Validation
        result = self.execute_pre_validation(test_case)
        test_results.append(result)

        if result.status != "PASS":
            print(f"⚠ Skipping remaining stages due to pre-validation failure")
            return test_results

        # Stage 3: Task/Trigger
        result = self.execute_task_trigger(test_case)
        test_results.append(result)

        if result.status != "PASS":
            print(
                f"⚠ Task trigger failed, proceeding to post-validation for verification")

        # Stage 4: Post-Validation
        result = self.execute_post_validation(test_case)
        test_results.append(result)

        return test_results

    def execute_parallel(self, test_cases: List[Dict]) -> List[TestResult]:
        """
        Execute multiple test cases in parallel.

        Args:
            test_cases: List of test case configurations

        Returns:
            List of all TestResult objects
        """
        print(
            f"\nExecuting {len(test_cases)} test case(s) in parallel (max_workers={self.max_workers})")

        all_results = []

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_testcase = {
                executor.submit(self.execute_test_case, tc): tc
                for tc in test_cases
            }

            for future in as_completed(future_to_testcase):
                test_case = future_to_testcase[future]
                try:
                    results = future.result()
                    all_results.extend(results)

                    with self.lock:
                        self.results.extend(results)

                except Exception as e:
                    print(
                        f"✗ Error executing test case '{test_case['name']}': {str(e)}")

        return all_results

    def print_summary(self, results: List[TestResult]):
        """
        Print a summary of test results.

        Args:
            results: List of TestResult objects
        """
        print(f"\n{'='*70}")
        print(f"TEST EXECUTION SUMMARY")
        print(f"{'='*70}\n")

        # Group by test case
        by_test_case = {}
        for result in results:
            if result.test_case_name not in by_test_case:
                by_test_case[result.test_case_name] = []
            by_test_case[result.test_case_name].append(result)

        # Print summary for each test case
        total_pass = 0
        total_fail = 0

        for test_case_name, case_results in by_test_case.items():
            print(f"Test Case: {test_case_name}")
            print(f"{'-'*70}")

            for result in case_results:
                status_icon = "✓" if result.status == "PASS" else "✗"
                print(f"{status_icon} {result.stage.value}: {result.status}")
                print(f"   Message: {result.message}")

                if result.details:
                    for key, value in result.details.items():
                        print(f"   {key}: {value}")

                if result.status == "PASS":
                    total_pass += 1
                else:
                    total_fail += 1

            print()

        print(f"{'='*70}")
        print(
            f"Total Results: {len(results)} | Passed: {total_pass} | Failed: {total_fail}")
        print(f"{'='*70}\n")

    def _store_context(self, test_case_name: str, context: Dict):
        """Store context for a test case (thread-safe)."""
        if not hasattr(self, '_context_store'):
            self._context_store = {}

        with self.lock:
            if test_case_name not in self._context_store:
                self._context_store[test_case_name] = {}
            self._context_store[test_case_name].update(context)

    def _get_context(self, test_case_name: str) -> Dict:
        """Retrieve context for a test case (thread-safe)."""
        if not hasattr(self, '_context_store'):
            self._context_store = {}

        with self.lock:
            return self._context_store.get(test_case_name, {})
