"""
MOTHER-WATCHDOG: The Immortal Supervisor.

Ensures Alpha and Beta nodes are always running. 
If a node crashes, the Watchdog resurrects it instantly.
This is the ultimate redundancy layer for the hackathon.
"""

import subprocess
import time
import sys
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s] [WATCHDOG] %(message)s')
logger = logging.getLogger(__name__)

def start_node(name, path):
    """
    Spawns a node process and monitors it.
    """
    logger.info(f"Initiating birth of node: {name}")
    return subprocess.Popen([sys.executable, path])

def supervise():
    nodes = {
        "ALPHA": "abgd_matrix/alpha_node/alpha_node.py",
        "BETA": "abgd_matrix/beta_node/beta_node.py"
    }
    
    processes = {}
    
    # Initial start
    for name, path in nodes.items():
        processes[name] = start_node(name, path)

    try:
        while True:
            for name, proc in processes.items():
                if proc.poll() is not None:
                    logger.warning(f"CRITICAL: {name} node has flatlined. Restarting...")
                    processes[name] = start_node(name, nodes[name])
            time.sleep(5)
    except KeyboardInterrupt:
        logger.info("Watchdog shutting down. Killing all nodes...")
        for proc in processes.values():
            proc.terminate()

if __name__ == "__main__":
    supervise()
