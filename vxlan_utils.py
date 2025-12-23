# vxlan_utils.py
import docker
import subprocess
import time
  

def get_docker_client():
    try:
        return docker.from_env()
    except docker.errors.DockerException as e:
        raise RuntimeError(
            "Docker is not running or not accessible"
        ) from e

def launch_container(name, image="ubuntu:latest"):
    client = get_docker_client()
    
    
    # Remove old container if it exists
    try:
        old = client.containers.get(name)
        old.remove(force=True)
    except docker.errors.NotFound:
        pass

    # Start container and install tools
    container = client.containers.run(
        image,
        name=name,
        command="bash -c 'apt update && apt install -y iproute2 iputils-ping && sleep infinity'",
        tty=True,
        stdin_open=True,
        privileged=True,
        detach=True
    )
    
    import time
    time.sleep(5)  # Give some time for installation to finish
    
    return container



def setup_vxlan(container_name, ip, vni=50010, remote_ip=None):
    cmds = [
        f"docker exec {container_name} ip link add vxlan{vni} type vxlan id {vni} dev eth0 dstport 4789 remote {remote_ip if remote_ip else '0.0.0.0'}",
        f"docker exec {container_name} ip addr add {ip}/24 dev vxlan{vni}",
        f"docker exec {container_name} ip link set up dev vxlan{vni}"
    ]
    for cmd in cmds:
        subprocess.run(cmd, shell=True, check=True)



def ping_test(container_name, target_ip):
    try:
        # Check container is running
        subprocess.run(f"docker inspect -f '{{{{.State.Running}}}}' {container_name}", shell=True, check=True)
        # Ping
        subprocess.run(f"docker exec {container_name} ping -c 3 {target_ip}", shell=True, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Ping or container check failed: {e}")
