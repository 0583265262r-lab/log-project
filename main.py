import os
def get_traffic():
    with open("network_traffic.log","r") as net:
        line=net.readlines()
        line2=[]
        for line1 in line:
            line1=line1.split()
            line2.append(line1)
    return line2
def get_data():






























































