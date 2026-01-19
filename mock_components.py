"""
Mock components module for stubbed SSH and RDP functionality.
Provides placeholder implementations without requiring actual connections.
"""


class MockSSH:
    """Mock SSH client for testing without actual SSH connections."""

    def __init__(self, host: str, username: str = "admin", timeout: int = 30):
        """
        Initialize a mock SSH client.

        Args:
            host: Target host
            username: SSH username
            timeout: Connection timeout in seconds
        """
        self.host = host
        self.username = username
        self.timeout = timeout
        self.connected = False

    def connect(self) -> bool:
        """
        Simulate SSH connection to a remote host.

        Returns:
            True if connection successful, False otherwise
        """
        print(
            f"MOCK_SSH: Connecting to host {self.host} as {self.username}...")
        self.connected = True
        print(f"✓ MOCK_SSH: Connection established to {self.host}")
        return True

    def execute_command(self, command: str) -> str:
        """
        Simulate command execution over SSH.

        Args:
            command: Command to execute

        Returns:
            Mock command output
        """
        if not self.connected:
            print("✗ MOCK_SSH: Not connected")
            return ""

        print(f"MOCK_SSH: Executing command: {command}")
        # Mock command outputs
        mock_outputs = {
            "ls": "bin  boot  dev  etc  home  lib  media  mnt  opt  proc  root  run  sbin",
            "whoami": self.username,
            "pwd": "/home/user",
            "uname -a": "Linux mock-host 5.10.0 #1 SMP x86_64 GNU/Linux",
            "ps aux": "USER  PID %CPU %MEM VSZ RSS TTY STAT START TIME COMMAND",
        }

        output = mock_outputs.get(command, f"MOCK_OUTPUT: {command}")
        print(f"✓ MOCK_SSH: Command output:\n{output}")
        return output

    def disconnect(self):
        """Simulate SSH disconnection."""
        if self.connected:
            print(f"MOCK_SSH: Disconnecting from {self.host}...")
            self.connected = False
            print(f"✓ MOCK_SSH: Connection closed")


class MockRDP:
    """Mock RDP client for testing without actual RDP connections."""

    def __init__(self, host: str, username: str = "Administrator", timeout: int = 30):
        """
        Initialize a mock RDP client.

        Args:
            host: Target Windows host
            username: RDP username
            timeout: Connection timeout in seconds
        """
        self.host = host
        self.username = username
        self.timeout = timeout
        self.connected = False

    def connect(self) -> bool:
        """
        Simulate RDP connection to a remote Windows host.

        Returns:
            True if connection successful, False otherwise
        """
        print(f"MOCK_RDP: Validating remote connection to {self.host}...")
        print(f"MOCK_RDP: Authenticating as {self.username}...")
        self.connected = True
        print(f"✓ MOCK_RDP: Connection established to {self.host}")
        return True

    def execute_command(self, command: str) -> str:
        """
        Simulate command execution over RDP.

        Args:
            command: Command to execute (PowerShell/CMD)

        Returns:
            Mock command output
        """
        if not self.connected:
            print("✗ MOCK_RDP: Not connected")
            return ""

        print(f"MOCK_RDP: Executing command: {command}")
        # Mock command outputs for Windows
        mock_outputs = {
            "dir": "Directory of C:\\Users\\Administrator\n    Volume serial number is ABC1-2345",
            "whoami": "DOMAIN\\Administrator",
            "cd": "C:\\Users\\Administrator>",
            "ipconfig": "Windows IP Configuration\nEthernet adapter Ethernet:\n    IPv4 Address: 192.168.1.100",
            "Get-Process": "Handles  NPM(K)  PM(K)  WS(K) VM(M)  CPU(s)  Id ProcessName",
        }

        output = mock_outputs.get(command, f"MOCK_OUTPUT: {command}")
        print(f"✓ MOCK_RDP: Command output:\n{output}")
        return output

    def disconnect(self):
        """Simulate RDP disconnection."""
        if self.connected:
            print(f"MOCK_RDP: Disconnecting from {self.host}...")
            self.connected = False
            print(f"✓ MOCK_RDP: Connection closed")

    def validate_remote_access(self) -> bool:
        """
        Validate remote access capabilities.

        Returns:
            True if remote access is valid, False otherwise
        """
        print(f"MOCK_RDP: Validating remote access on {self.host}...")
        print("✓ MOCK_RDP: Remote access validation successful")
        return True
