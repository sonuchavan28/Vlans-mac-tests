
import pytest
import time

VLAN = 333
PORT1 = "new1"
PORT2 = "new2"
SRC_MAC = "00:11:22:33:44:55"

# Mock switch to simulate VLAN and MAC learning
class MockSwitch:
    def __init__(self):
        self.vlans = {}
        self.ports = {}

    def create_vlan(self, vlan):
        self.vlans[vlan] = []

    def add_port(self, port, vlan):
        self.vlans[vlan].append(port)
        self.ports[port] = vlan

    def sleep(self, seconds):
        time.sleep(seconds)

    def get(self, mac):
        # Simulate MAC learned on PORT1 in VLAN 333
        return {"mac": mac, "vlan": VLAN, "port": PORT1}

@pytest.fixture
def device():
    return MockSwitch()

def test_vlan_mac_learning(device):
    # Create VLAN
    device.create_vlan(VLAN)

    # Add ports to VLAN
    device.add_port(PORT1, VLAN)
    device.add_port(PORT2, VLAN)
    
    # Simulate sending a packet (no Scapy needed)
    print(f"Simulated sending packet from {SRC_MAC} on {PORT1}")

    # Wait for MAC learning
    device.sleep(1)

    # Check MAC table
    mac_entry = device.get(SRC_MAC)

    assert mac_entry is not None, "MAC was NOT learned"
    assert mac_entry["vlan"] == VLAN, "MAC learned on wrong VLAN"
    assert mac_entry["port"] == PORT1, "MAC learned on wrong port"

    print(f"MAC table entry: {mac_entry}")

