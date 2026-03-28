#!/usr/bin/env python3
"""NAT (Network Address Translation) simulator — zero-dep."""

class NAT:
    def __init__(self, public_ip="203.0.113.1"):
        self.public_ip=public_ip; self.next_port=10000
        self.table={}; self.reverse={}; self.log=[]
    def translate_outbound(self, src_ip, src_port, dst_ip, dst_port):
        key=(src_ip,src_port)
        if key not in self.table:
            ext_port=self.next_port; self.next_port+=1
            self.table[key]=ext_port; self.reverse[ext_port]=key
        ext_port=self.table[key]
        self.log.append(f"OUT: {src_ip}:{src_port} -> {self.public_ip}:{ext_port} -> {dst_ip}:{dst_port}")
        return (self.public_ip,ext_port)
    def translate_inbound(self, dst_port, src_ip, src_port):
        if dst_port in self.reverse:
            int_ip,int_port=self.reverse[dst_port]
            self.log.append(f"IN: {src_ip}:{src_port} -> {self.public_ip}:{dst_port} -> {int_ip}:{int_port}")
            return (int_ip,int_port)
        self.log.append(f"IN: {src_ip}:{src_port} -> {self.public_ip}:{dst_port} DROPPED")
        return None
    def show(self):
        print("NAT Table:")
        for (ip,port),ext in self.table.items():
            print(f"  {ip}:{port} <-> {self.public_ip}:{ext}")

if __name__=="__main__":
    nat=NAT()
    nat.translate_outbound("192.168.1.10",8080,"93.184.216.34",80)
    nat.translate_outbound("192.168.1.20",9090,"93.184.216.34",443)
    nat.translate_outbound("192.168.1.10",8080,"8.8.8.8",53)
    nat.translate_inbound(10000,"93.184.216.34",80)
    nat.translate_inbound(99999,"1.2.3.4",80)
    nat.show()
    print("\nLog:"); [print(f"  {l}") for l in nat.log]
