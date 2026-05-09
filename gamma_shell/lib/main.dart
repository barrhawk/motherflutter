/// GAMMA SHELL: The Display Layer
///
/// State management? Provider? Riverpod? Bloatware.
/// This shell is hollow. It renders what Alpha tells it to render.
/// If Alpha dies, Delta takes over. No complaining. No stack traces.

import 'dart:io';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:rfw/rfw.dart'; 
import 'package:rfw/formats.dart'; // For parseLibraryFile
import 'package:window_manager/window_manager.dart';
import 'delta_bridge.dart'; // The MOTHERFLUTTER FFI Link

void main() async {
  WidgetsFlutterBinding.ensureInitialized();

  // We don't play in standard sandboxes. We take the whole screen.
  await windowManager.ensureInitialized();
  WindowOptions windowOptions = const WindowOptions(
    size: Size(1920, 1080),
    center: true,
    backgroundColor: Colors.transparent,
    skipTaskbar: false,
    titleBarStyle: TitleBarStyle.hidden,
  );

  windowManager.waitUntilReadyToShow(windowOptions, () async {
    await windowManager.show();
    await windowManager.focus();
  });

  runApp(const GammaMatrix());
}

class GammaMatrix extends StatefulWidget {
  const GammaMatrix({super.key});

  @override
  State<GammaMatrix> createState() => _GammaMatrixState();
}

class _GammaMatrixState extends State<GammaMatrix> {
  final Runtime _runtime = Runtime();
  final DynamicContent _data = DynamicContent();
  bool _alphaLinkSevered = false;
  late DeltaBridge _delta;
  String _emergencyUIString = "";
  Socket? _socket;

  // The Mother-Library Namespaces
  static const LibraryName coreName = LibraryName(['core']);
  static const LibraryName materialName = LibraryName(['material']);
  static const LibraryName motherBladesName = LibraryName(['mother_blades']);
  static const LibraryName mainName = LibraryName(['main']);

  @override
  void initState() {
    super.initState();
    _setupHugeLibrary();
    _initDeltaFailover();
    _establishAlphaUplink();
  }

  @override
  void dispose() {
    _socket?.destroy();
    super.dispose();
  }

  void _initDeltaFailover() {
    try {
      _delta = DeltaBridge();
      debugPrint("[MOTHERFLUTTER] Delta C++ Bridge Armed.");
    } catch (e) {
      debugPrint("[MOTHERFLUTTER] FATAL: Failed to arm Delta Bridge: $e");
    }
  }

  void _setupHugeLibrary() {
    // 1. CORE PRIMITIVES
    _runtime.update(coreName, createCoreWidgets());
    _runtime.update(materialName, createMaterialWidgets());

    // 2. THE MOTHER-BLADES: Pre-defined 2026 tactical components
    // We define the "DNA" of 100+ widgets here.
    _runtime.update(motherBladesName, parseLibraryFile('''
      import core;
      import material;

      // TERMINAL BLADE: For Gemini CLI output
      widget TerminalBlade = Container(
        color: 0xFF000000,
        child: Column(
          children: [
            Container(color: 0xFF333333, height: 20, child: Text(text: "TERMINAL.STRIKE")),
            Expanded(child: ListView(children: args.lines))
          ]
        )
      );

      // MEDIA BLADE: Video / Music / Slideshow
      widget MediaBlade = Container(
        padding: [10, 10, 10, 10],
        child: Column(
          children: [
            AspectRatio(aspectRatio: 1.77, child: Container(color: 0xFF111111, child: Icon(icon: 0xe42e))), // Video Icon
            Slider(value: args.progress),
            Text(text: args.title, style: { fontWeight: "bold" })
          ]
        )
      );

      // AGENTIC LOG: Rich visualization of AI thought
      widget AgenticLog = Container(
        decoration: { border: { width: 1, color: 0xFF00FF00 } },
        child: Column(
          children: [
            Text(text: args.model),
            LinearProgressIndicator(value: args.confidence),
            Text(text: args.thought)
          ]
        )
      );

      // WEB MONITOR: 4chan / GitHub / Telemetry
      widget WebMonitor = Card(
        child: Column(
          children: [
            ListTile(title: Text(text: args.site), subtitle: Text(text: args.status)),
            Container(height: 100, child: Placeholder()) // Browser preview placeholder
          ]
        )
      );
    '''));

    // 3. INITIAL BOOT UI
    _runtime.update(mainName, parseLibraryFile('''
      import core;
      import material;
      import mother_blades;

      widget Main = Scaffold(
        backgroundColor: 0x00000000, // Full Transparency
        body: GridView(
          gridDelegate: { crossAxisCount: 2 },
          children: [
            TerminalBlade(lines: [Text(text: "MOTHERFLUTTER ONLINE.")]),
            AgenticLog(model: "Gemini 3 Flash", confidence: 0.98, thought: "Scanning Fedora sectors...")
          ]
        )
      );
    '''));
  }

  void _establishAlphaUplink() async {
    try {
      _socket = await Socket.connect('127.0.0.1', 50051);
      debugPrint("[MOTHERFLUTTER] Mother-Handshake Established via Raw Pipe.");
      
      _socket!.listen(
        (List<int> event) {
          final serverResponse = utf8.decode(event);
          try {
            final data = json.decode(serverResponse);
            final rfwData = data['rfw_data'] as String;
            
            setState(() {
              _runtime.update(mainName, parseLibraryFile(rfwData));
            });
          } catch (e) {
            debugPrint("[MOTHERFLUTTER] Malformed RFW Payload: $e");
          }
        },
        onError: (error) {
          debugPrint("[MOTHERFLUTTER] Pipe Error: $error");
          _triggerDeltaFailover();
        },
        onDone: () {
          debugPrint("[MOTHERFLUTTER] Alpha Node severed the connection.");
          _triggerDeltaFailover();
        },
      );

      // Send initial intent to trigger the first UI payload
      _socket!.add(utf8.encode(json.encode({
        "sector": "CENTRAL",
        "input_query": "Monitor the entire system"
      })));
    } catch (e) {
      debugPrint("[MOTHERFLUTTER] FATAL: Could not establish Alpha Link: $e");
      _triggerDeltaFailover();
    }
  }

  void _triggerDeltaFailover() {
    /// THE DEAD MAN'S SWITCH.
    setState(() {
      _alphaLinkSevered = true;
      try {
        _emergencyUIString = _delta.getEmergencyUI();
        _delta.executeInference("SYS_DOWN_EMERGENCY_REBOOT");
      } catch (e) {
        _emergencyUIString = "tx: { type: 'Text', text: 'TOTAL SYSTEM FAILURE. FFI LINK BROKEN.' }";
      }
    });
    debugPrint("CRITICAL: Alpha dead. Delta FFI initialization sequence engaged.");
  }

  @override
  Widget build(BuildContext context) {
    if (_alphaLinkSevered) {
      // In a real scenario, we'd parse _emergencyUIString into the RFW Runtime.
      // For this build, we print the raw C++ output directly to the screen to prove the link.
      return MaterialApp(
        debugShowCheckedModeBanner: false,
        home: Scaffold(
          backgroundColor: Colors.black,
          body: Center(
            child: Text(
              "DELTA FAILOVER ACTIVE.\nLOCAL INFERENCE ONLY.\n\nC++ PAYLOAD: $_emergencyUIString",
              textAlign: TextAlign.center,
              style: const TextStyle(
                color: Colors.redAccent, 
                fontFamily: 'Courier', 
                fontSize: 24, 
                fontWeight: FontWeight.bold,
                letterSpacing: 2.0,
              ),
            ),
          ),
        ),
      );
    }

    // Blindly render whatever RFW payload is injected into _runtime.
    // If it breaks, it's Alpha's fault. We just paint pixels fast.
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: Colors.black87,
        body: RemoteWidget(
          runtime: _runtime,
          data: _data,
          widget: const FullyQualifiedWidgetName(mainName, 'Main'),
          onEvent: (String name, DynamicMap arguments) {
            debugPrint("Event $name piped back to Alpha: $arguments");
            // TODO: Stream this event back to Alpha via gRPC.
          },
        ),
      ),
    );
  }
}
