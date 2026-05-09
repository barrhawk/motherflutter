# MOTHERFLUTTER
## The Autonomous OS Symbiote Architecture

**Version:** 3.0 (2026 Generative UI Global Hackathon)
**Status:** HARDENED & OPERATIONAL

MOTHERFLUTTER is not an application. It is a four-stage, multi-process architecture designed to hijack Fedora's telemetry, bypass standard web paradigms, and inject agentic UI directly into a hollow Linux desktop shell.

### 1. PHASE ALPHA: The Frontline
**Tech:** Python 3.12, gRPC, Gemini 3 Flash.
**Role:** The millisecond execution layer.
*   **Resiliency:** Circuit breakers intercept empty or malformed user intents before they hit the Gemini API. 
*   **Terminal Isolation:** `MotherTerminal` utilizes `subprocess.Popen` with dedicated daemon threads to monitor hard timeouts. Rogue or zombie `gemini-cli` processes are automatically killed.
*   **Fail-Safe:** If the LLM pipeline fails, Alpha generates a local `MOTHER-ERROR` RFW payload instead of dropping the gRPC stream.

### 2. PHASE BETA: The Strategic Core
**Tech:** Python 3.12, Playwright, DBus, Gemini 3 Pro (Multimodal Live API).
**Role:** The background daemon managing telemetry and long-term context.
*   **OS Telemetry:** Hijacks browser tabs and window states via `SystemWatcher`.
*   **Bio-Telemetry:** Hooks into webcam and microphone arrays for Gesture and STT triggers.
*   **Redundancy:** Each sensor (Camera, Mic, Browser Watcher) is initialized in an isolated `try/except` block. If the webcam dies, the browser telemetry continues functioning without crashing the War Room. Atomic buffer updates prevent data poisoning.

### 3. PHASE GAMMA: The Hollow Matrix
**Tech:** Flutter Linux Desktop, RFW (Remote Flutter Widgets), Dart FFI.
**Role:** The display terminal. Zero business logic.
*   **Agentic Hot Reload:** Bypasses standard Flutter development tools. UI is dynamically streamed as binary payloads and rendered instantly via the `rfw` Runtime.
*   **Dead Man's Switch:** Actively monitors the gRPC heartbeat. If Alpha goes dark, Gamma sets `_alphaLinkSevered = true`.

### 4. PHASE DELTA: The Failover
**Tech:** C++ (`libdelta.so`), `llama.cpp` (Target).
**Role:** The offline survival protocol.
*   **Execution:** When Gamma triggers the Dead Man's Switch, it utilizes Dart FFI to invoke `getEmergencyUI()` and `executeInference()` from the compiled C++ library.
*   **Outcome:** MOTHERFLUTTER remains operational locally, utilizing CPU-bound quantized models to maintain system control while attempting to resurrect the Alpha node.

---
**"We don't build web apps. We build weapons."**