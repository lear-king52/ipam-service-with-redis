# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ipam import RedisIPAM
from vxlan_utils import launch_container, setup_vxlan, ping_test 
import docker

app = FastAPI()


try:
    client = docker.from_env()
    client.ping()
except Exception:
    raise RuntimeError("Docker is not running or not accessible")



VNI = 50010
ip_list = [f"10.70.0.{i}" for i in range(2, 255)]
ipam = RedisIPAM(VNI)
ipam.initialize_pool(ip_list)

containers_info = {}  # store container info: {name: {"ip": ..., "remote_ip": ...}}

class ContainerRequest(BaseModel):
    container_name: str
    remote_ip: str = None

@app.post("/request_ip")
def request_ip(req: ContainerRequest):
    try:
        container_name = req.container_name
        # Launch container
        launch_container(container_name)
        # Assign IP from IPAM
        ip = ipam.assign_ip(container_name)
        containers_info[container_name] = {"ip": ip, "remote_ip": req.remote_ip}
        # Setup VXLAN
        setup_vxlan(container_name, ip, VNI, req.remote_ip)
        return {"container": container_name, "assigned_ip": ip}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/release_ip")
def release_ip(ip: str):
    try:
        ipam.release_ip(ip)
        return {"status": f"IP {ip} released"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/ping_test")
def ping(container_name: str, target_ip: str):
    try:
        ping_test(container_name, target_ip)
        return {"status": "Ping successful"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
