import socket
import uuid
import getpass
import platform

def get_endpoint_info():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    mac = ':'.join(['{:02x}'.format((uuid.getnode() >> ele) & 0xff) 
                     for ele in range(0, 8*6, 8)][::-1])
    user = getpass.getuser()
    os_name = platform.system()
    
    return {
        "hostname": hostname,
        "ip": ip,
        "mac": mac,
        "user": user,
        "os": os_name
    }

if __name__ == "__main__":
    info = get_endpoint_info()
    print(info)