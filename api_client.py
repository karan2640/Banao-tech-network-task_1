"""
API Client module for interacting with the mock load balancer API.
Handles all HTTP requests and responses.
"""
import requests
import json
from typing import Optional, Dict, List, Any


class APIClient:
    def __init__(self, base_url: str, auth_headers: Dict[str, str], timeout: int = 30):
        """
        Initialize the API client.

        Args:
            base_url: Base URL of the mock API server
            auth_headers: Authorization headers for API requests
            timeout: Request timeout in seconds
        """
        self.base_url = base_url
        self.auth_headers = auth_headers
        self.timeout = timeout
        self.session = requests.Session()

    def _make_request(self, method: str, endpoint: str, payload: Optional[Dict] = None) -> Optional[Dict]:
        """
        Make an HTTP request to the API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (e.g., /api/virtualservice)
            payload: Optional request payload

        Returns:
            Response JSON as dictionary, None if request failed
        """
        url = f"{self.base_url}{endpoint}"

        try:
            if method == "GET":
                response = requests.get(
                    url,
                    headers=self.auth_headers,
                    timeout=self.timeout
                )
            elif method == "POST":
                response = requests.post(
                    url,
                    json=payload,
                    headers=self.auth_headers,
                    timeout=self.timeout
                )
            elif method == "PUT":
                response = requests.put(
                    url,
                    json=payload,
                    headers=self.auth_headers,
                    timeout=self.timeout
                )
            elif method == "DELETE":
                response = requests.delete(
                    url,
                    headers=self.auth_headers,
                    timeout=self.timeout
                )
            else:
                print(f"✗ Unsupported HTTP method: {method}")
                return None

            if response.status_code in [200, 201]:
                return response.json()
            else:
                print(
                    f"✗ API request failed: {response.status_code} - {response.text}")
                return None

        except requests.RequestException as e:
            print(f"✗ API request error: {str(e)}")
            return None

    def get_tenants(self) -> Optional[List[Dict]]:
        """
        Fetch all tenants from the mock API.

        Returns:
            List of tenant objects, None if request failed
        """
        response = self._make_request("GET", "/api/tenant")
        if response:
            tenants = response.get("results", []) if isinstance(
                response, dict) else response
            print(f"✓ Pre-Fetcher: Retrieved {len(tenants)} tenants")
            for tenant in tenants[:3]:  # Log first 3
                print(f"  - Tenant: {tenant.get('name', 'N/A')}")
            if len(tenants) > 3:
                print(f"  ... and {len(tenants) - 3} more")
            return tenants
        return None

    def get_virtual_services(self) -> Optional[List[Dict]]:
        """
        Fetch all virtual services from the mock API.

        Returns:
            List of virtual service objects, None if request failed
        """
        response = self._make_request("GET", "/api/virtualservice")
        if response:
            services = response.get("results", []) if isinstance(
                response, dict) else response
            print(f"✓ Pre-Fetcher: Retrieved {len(services)} virtual services")
            for service in services[:3]:  # Log first 3
                print(f"  - Virtual Service: {service.get('name', 'N/A')}")
            if len(services) > 3:
                print(f"  ... and {len(services) - 3} more")
            return services
        return None

    def get_service_engines(self) -> Optional[List[Dict]]:
        """
        Fetch all service engines from the mock API.

        Returns:
            List of service engine objects, None if request failed
        """
        response = self._make_request("GET", "/api/serviceengine")
        if response:
            engines = response.get("results", []) if isinstance(
                response, dict) else response
            print(f"✓ Pre-Fetcher: Retrieved {len(engines)} service engines")
            for engine in engines[:3]:  # Log first 3
                print(f"  - Service Engine: {engine.get('name', 'N/A')}")
            if len(engines) > 3:
                print(f"  ... and {len(engines) - 3} more")
            return engines
        return None

    def get_virtual_service(self, vs_uuid: str) -> Optional[Dict]:
        """
        Fetch a specific virtual service by UUID.

        Args:
            vs_uuid: UUID of the virtual service

        Returns:
            Virtual service object, None if request failed
        """
        endpoint = f"/api/virtualservice/{vs_uuid}"
        response = self._make_request("GET", endpoint)
        return response

    def update_virtual_service(self, vs_uuid: str, payload: Dict) -> Optional[Dict]:
        """
        Update a virtual service using PUT request.

        Args:
            vs_uuid: UUID of the virtual service
            payload: Update payload

        Returns:
            Updated virtual service object, None if request failed
        """
        endpoint = f"/api/virtualservice/{vs_uuid}"
        response = self._make_request("PUT", endpoint, payload)
        return response

    def find_virtual_service_by_name(self, name: str) -> Optional[Dict]:
        """
        Find a virtual service by name.

        Args:
            name: Name of the virtual service

        Returns:
            Virtual service object if found, None otherwise
        """
        services = self.get_virtual_services()
        if services:
            for service in services:
                if service.get("name") == name:
                    return service
        return None
