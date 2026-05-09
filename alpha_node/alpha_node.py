"""
MOTHERFLUTTER ALPHA: RAW PROTOCOL.

Bypassing gRPC bloat for a raw TCP/JSON stream. 
This is the true speed of the Matrix.
"""

import socket
import json
import threading
import logging
import sys
import time
from alpha_intelligence import AlphaIntelligence

logging.basicConfig(level=logging.INFO, format='[ALPHA] %(message)s')
logger = logging.getLogger(__name__)

class RawMotherServer:
    def __init__(self, host='127.0.0.1', port=50051):
        self.host = host
        self.port = port
        self.intel = AlphaIntelligence()
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    def start(self):
        self.server.bind((self.host, self.port))
        self.server.listen(5)
        logger.info(f"MOTHER-HANDSHAKE ACTIVE ON {self.host}:{self.port}")
        
        while True:
            client, addr = self.server.accept()
            logger.info(f"Gamma Link established from {addr}")
            threading.Thread(target=self.handle_gamma, args=(client,)).start()

    def handle_gamma(self, client):
        try:
            while True:
                data = client.recv(4096).decode('utf-8')
                if not data:
                    break
                
                request = json.loads(data)
                logger.info(f"Intent Received: {request.get('input_query')}")
                
                # Get RFW from Gemini 3 Flash
                rfw_code = self.intel.process_intent(request.get('input_query'))
                
                response = {
                    "rfw_data": rfw_code,
                    "status": "OK",
                    "timestamp": time.time()
                }
                client.send(json.dumps(response).encode('utf-8'))
        except Exception as e:
            logger.error(f"Link severed: {e}")
        finally:
            client.close()

if __name__ == "__main__":
    import time
    server = RawMotherServer()
    server.start()
