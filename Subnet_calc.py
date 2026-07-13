import ipaddress

user_input = input("Enter an IP/CIDR (e.g. 192.168.1.0/28): ")
network = ipaddress.ip_network(user_input, strict=False)

print(network)
print("Network address:", network.network_address)
print("Broadcast address:", network.broadcast_address)
print("Total addresses:", network.num_addresses)

print("Usable hosts:")
for host in network.hosts():
    print(" ", host)