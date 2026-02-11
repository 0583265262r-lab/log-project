def get_ip_external(funk_name):
    funk_name()
    external=map(lambda list1:list1[1],funk_name())
    list_ip_external = [item for item in external if not item.startswith("10.") and not
    item.startswith("192.168")]
    return list_ip_external

def get_sensitive_port(funk_name):
    list_port_sensitive=filter(lambda list1:list1[3] =="22" or list1[3]=="23" or list1[3]=="3389",funk_name())
    return list(list_port_sensitive)

def get_size_bytes(funk_name):
    list_size_of_bytes=filter(lambda size:int(size[-1])>5000,funk_name())
    return list(list_size_of_bytes)

def mark_size(funk_name):
    dict_mark_size={tuple(item):("Large" if int(item[-1])>5000 else "Normal") for item in funk_name()}
    return dict_mark_size