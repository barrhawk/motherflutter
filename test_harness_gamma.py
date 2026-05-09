"""
GAMMA HARNESS: MOTHERFLUTTER SIMULATOR.

Acts as the Flutter shell to verify the Alpha Node's 
RFW delivery and raw socket protocol.
"""

import socket
import json
import time

def simulate_gamma():
    host = '127.0.0.1'
    port = 50051
    
    print("[GAMMA] Attempting link with Alpha...")
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print("[GAMMA] Mother-Handshake Established.")
            
            # STRIKE 1: System Monitor Request
            payload = {
                "sector": "CENTRAL",
                "input_query": "Monitor the system and 4chan threads."
            }
            print(f"[GAMMA] Sending Intent: {payload['input_query']}")
            s.sendall(json.dumps(payload).encode('utf-8'))
            
            response = s.recv(4096).decode('utf-8')
            data = json.loads(response)
            
            print("\n" + "="*50)
            print("RECEIVED RFW PAYLOAD:")
            print(data['rfw_data'])
            print("="*50 + "\n")
            
            time.sleep(2)
            
            # STRIKE 2: Terminal Command
            payload = {"input_query": "Run gemini-cli strike on /notes"}
            print(f"[GAMMA] Sending Intent: {payload['input_query']}")
            s.sendall(json.dumps(payload).encode('utf-8'))
            
            response = s.recv(4096).decode('utf-8')
            data = json.loads(response)
            print("RECEIVED RESPONSE:", data['status'])

    except Exception as e:
        print(f"[GAMMA] FATAL: Connection lost: {e}")

if __name__ == "__main__":
    simulate_gamma()
