import os
from config import get_size_bytes,get_sensitive_port,get_ip_external,mark_size








def get_traffic():
    with open("network_traffic.log","r") as net:
        line=net.readlines()
        line2=[]
        for line1 in line:
            line1=line1.split(",")
            line2.append(line1)
    return line2
print(get_ip_external(get_traffic))
print(get_sensitive_port(get_traffic))
print(get_size_bytes(get_traffic))
print(mark_size(get_traffic))





































































