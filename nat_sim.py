#!/usr/bin/env python3
"""NAT (Network Address Translation) simulator — zero deps."""

class NAT:
    def __init__(self, public_ip):
        self.public_ip = public_ip; self.table = {}; self.next_port = 10000
    def translate_outbound(self, src_ip, src_port, dst_ip, dst_port):
        key = (src_ip, src_port)
        if key not in self.table:
            self.table[key] = self.next_port; self.next_port += 1
        ext_port = self.table[key]
        return (self.public_ip, ext_port, dst_ip, dst_port)
    def translate_inbound(self, dst_port):
        for (ip, port), ext in self.table.items():
            if ext == dst_port: return (ip, port)
        return None
    def connections(self): return {f"{ip}:{port}": ext for (ip,port), ext in self.table.items()}

def test():
    nat = NAT("203.0.113.1")
    out = nat.translate_outbound("192.168.1.10", 5000, "8.8.8.8", 80)
    assert out[0] == "203.0.113.1" and out[2] == "8.8.8.8"
    inb = nat.translate_inbound(out[1])
    assert inb == ("192.168.1.10", 5000)
    # Multiple hosts
    nat.translate_outbound("192.168.1.20", 6000, "1.1.1.1", 443)
    assert len(nat.connections()) == 2
    assert nat.translate_inbound(99999) is None
    print(f"NAT table: {nat.connections()}")
    print("All tests passed!")

if __name__ == "__main__": test()
