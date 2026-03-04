import os
import socket
import requests

def register_with_consul():
    consul_url = os.environ.get('CONSUL_URL', '')
    service_name = os.environ.get('SERVICE_NAME', '')
    service_port = int(os.environ.get('SERVICE_PORT', 0))

    if not consul_url or not service_name or not service_port:
        print("Consul not configured, skipping registration")
        return

    hostname = socket.gethostname()
    payload = {
        "Name": service_name,
        "Address": hostname,
        "Port": service_port,
        "Check": {
            "HTTP": f"http://{hostname}:{service_port}/health",
            "Interval": "10s"
        }
    }

    try:
        resp = requests.put(f"{consul_url}/v1/agent/service/register", json=payload)
        if resp.status_code == 200:
            print(f"Registered {service_name} with Consul successfully")
        else:
            print(f"Failed to register with Consul: {resp.status_code}")
    except Exception as e:
        print(f"Could not connect to Consul: {e}")
