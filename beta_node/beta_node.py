"""
MOTHERFLUTTER BETA: The Strategic Core.

Enterprise-grade War Room with autonomous telemetry isolation 
and self-healing context monitoring.
"""

import os
import json
import time
import threading
import logging
import sys
from os_telemetry import SystemWatcher
from bio_telemetry import BioTelemetry

# Mother-Logger
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] [%(levelname)s] [MOTHER-BETA] %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

class WarRoom:
    def __init__(self):
        logger.info("Initializing Hardened Strategic Core...")
        self.context_buffer = {}
        
        try:
            # Telemetry hooks with crash isolation
            self.telemetry = SystemWatcher(self.handle_telemetry_event)
            self.bio = BioTelemetry(self.handle_telemetry_event)
        except Exception as e:
            logger.error(f"Failed to initialize telemetry sensors: {e}")
            # We don't exit here; we attempt to run with partial capability.

    def start_bio_senses(self):
        """
        Wakes up the senses with individual thread monitoring.
        """
        try:
            logger.info("Activating Multimodal Sensors...")
            self.bio.start_camera_watch()
            self.bio.start_mic_watch()
        except AttributeError:
            logger.error("Bio-Telemetry sensors not initialized.")
        except Exception as e:
            logger.error(f"Sensor Activation Failure: {e}")

    def handle_telemetry_event(self, event_data):
        """
        Processes events with validation to prevent buffer poisoning.
        """
        try:
            if not isinstance(event_data, dict):
                logger.warning("Malformed telemetry data intercepted.")
                return

            event_type = event_data.get('type', 'UNKNOWN')
            logger.info(f"TELEMETRY EVENT: {event_type}")
            
            # Atomic update of the context buffer
            self.context_buffer['latest_event'] = event_data
            self.context_buffer['last_sync'] = time.time()
            
        except Exception as e:
            logger.error(f"Telemetry Handling Failure: {e}")

    def monitor_matrix(self):
        """
        The main loop. Monitors state and triggers recomputation.
        """
        logger.info("Strategic Monitoring Engaged.")
        
        # Test autonomous watcher with error handling
        try:
            self.telemetry.start_monitoring_thread("https://boards.4chan.org/g/thread/1234567")
        except Exception as e:
            logger.error(f"Initial Watcher Failure: {e}")

        while True:
            try:
                # Heartbeat
                # logger.debug("War Room pulse check...")
                time.sleep(10) 
            except Exception as e:
                logger.error(f"Main Loop Heartbeat Failure: {e}")
                time.sleep(1) # Back off but don't die

if __name__ == "__main__":
    try:
        beta = WarRoom()
        beta.monitor_matrix()
    except KeyboardInterrupt:
        logger.info("Beta Node shutdown by user.")
    except Exception as e:
        logger.critical(f"FATAL BETA ERROR: {e}")
        sys.exit(1)
