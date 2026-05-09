"""
MOTHERFLUTTER TERMINAL: The Bulletproof Shell.

Enterprise-grade shell execution with process isolation, 
timeout management, and zombie prevention.
"""

import subprocess
import threading
import logging
import time

logger = logging.getLogger(__name__)

class MotherTerminal:
    def __init__(self):
        logger.info("Terminal Subsystem Initialized.")

    def execute(self, command, timeout=30):
        """
        Runs a command and yields output line by line.
        Includes a hard timeout and sanitization.
        """
        # SANITIZATION: Prevent common shell injection characters
        # We allow pipe and redirect for MOTHERFLUTTER efficiency, 
        # but block destructive character combinations.
        forbidden = [";", "&&", "||", "`", "$( ", "> /dev/null"]
        sanitized_command = command
        for char in forbidden:
            if char in command:
                logger.warning(f"BLOCKED: Malicious character '{char}' detected in command.")
                yield {"chunk": f"MOTHER-SECURITY: Blocked character '{char}' in command.", "is_error": True}
                return

        logger.info(f"Terminal Strike: {sanitized_command}")
        
        try:
            process = subprocess.Popen(
                sanitized_command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )

            # Thread to monitor timeout and kill rogue processes
            def _timeout_monitor():
                time.sleep(timeout)
                if process.poll() is None:
                    logger.warning(f"TIMEOUT: Killing rogue process: {command}")
                    process.terminate()

            threading.Thread(target=_timeout_monitor, daemon=True).start()

            # Stream stdout
            for line in process.stdout:
                yield {"chunk": line, "is_error": False}

            # Capture errors
            stderr_output = process.stderr.read()
            if stderr_output:
                logger.error(f"Terminal Error: {stderr_output}")
                yield {"chunk": stderr_output, "is_error": True}

            process.wait()
            yield {"chunk": f"\n[EXIT CODE: {process.returncode}]", "is_error": False, "exit_code": process.returncode}

        except FileNotFoundError:
            logger.error(f"Command not found: {command}")
            yield {"chunk": "FATAL: Binary not found in PATH.", "is_error": True, "exit_code": 127}
        except Exception as e:
            logger.error(f"Execution Failure: {e}")
            yield {"chunk": f"SYSTEM ERROR: {str(e)}", "is_error": True, "exit_code": 1}
        finally:
            # Ensure cleanup
            if 'process' in locals() and process.poll() is None:
                process.kill()
