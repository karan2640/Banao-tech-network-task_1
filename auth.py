"""
Authentication module for interacting with the mock API server.
Handles registration and login functionality.
"""
import requests
import json
from typing import Optional, Dict


class AuthClient:
    def __init__(self, base_url: str, timeout: int = 30):
        """
        Initialize the authentication client.

        Args:
            base_url: Base URL of the mock API server
            timeout: Request timeout in seconds
        """
        self.base_url = base_url
        self.timeout = timeout
        self.token = None
        self.session = requests.Session()

    def register(self, username: str, password: str) -> bool:
        """
        Register a new user with the mock API server.

        Args:
            username: Username for registration
            password: Password for registration

        Returns:
            True if registration was successful, False otherwise
        """
        register_url = f"{self.base_url}/register"
        payload = {
            "username": username,
            "password": password
        }

        try:
            response = requests.post(
                register_url,
                json=payload,
                timeout=self.timeout
            )

            if response.status_code == 200 or response.status_code == 201:
                print(f"✓ Registration successful for user: {username}")
                return True
            elif response.status_code == 409:
                print(
                    f"✓ User already exists: {username} (will proceed to login)")
                return True
            else:
                print(
                    f"✗ Registration failed: {response.status_code} - {response.text}")
                return False

        except requests.RequestException as e:
            print(f"✗ Registration error: {str(e)}")
            return False

    def login(self, username: str, password: str) -> Optional[str]:
        """
        Login to the mock API server and get a session token.

        Args:
            username: Username for login
            password: Password for login

        Returns:
            Session token if login successful, None otherwise
        """
        login_url = f"{self.base_url}/login"

        try:
            response = requests.post(
                login_url,
                auth=(username, password),
                timeout=self.timeout
            )

            if response.status_code == 200:
                data = response.json()
                self.token = data.get('token')
                if self.token:
                    print(
                        f"✓ Login successful. Token acquired: {self.token[:16]}...")
                    return self.token
                else:
                    print("✗ No token in response")
                    return None
            else:
                print(
                    f"✗ Login failed: {response.status_code} - {response.text}")
                return None

        except requests.RequestException as e:
            print(f"✗ Login error: {str(e)}")
            return None

    def get_auth_headers(self) -> Dict[str, str]:
        """
        Get authorization headers for API requests.

        Returns:
            Dictionary with authorization header
        """
        if not self.token:
            raise ValueError("No token available. Please login first.")

        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }

    def authenticate(self, username: str, password: str) -> bool:
        """
        Complete authentication flow: register and login.

        Args:
            username: Username for authentication
            password: Password for authentication

        Returns:
            True if authentication successful, False otherwise
        """
        # Try to register (will succeed if new, skip if exists)
        self.register(username, password)

        # Login to get token
        token = self.login(username, password)
        return token is not None
# submit by karanpreet singh group 2 