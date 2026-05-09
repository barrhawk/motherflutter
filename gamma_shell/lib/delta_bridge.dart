import 'dart:ffi' as ffi;
import 'dart:io';
import 'package:ffi/ffi.dart';

// DELTA BINDINGS
//
// The bridge between the dying Gamma shell and the cold, hard C++ failover.
typedef EmergencyUiFunc = ffi.Pointer<Utf8> Function();
typedef EmergencyUi = ffi.Pointer<Utf8> Function();

typedef InferenceFunc = ffi.Int32 Function(ffi.Pointer<Utf8>);
typedef Inference = int Function(ffi.Pointer<Utf8>);

class DeltaBridge {
  late ffi.DynamicLibrary _lib;
  late EmergencyUi _getEmergencyUi;
  late Inference _runInference;

  DeltaBridge() {
    final path = Platform.isLinux 
      ? './libdelta.so' 
      : './libdelta.dylib'; // We don't support Windows. Windows is for Excel.
    
    _lib = ffi.DynamicLibrary.open(path);
    _getEmergencyUi = _lib
        .lookup<ffi.NativeFunction<EmergencyUiFunc>>('get_local_emergency_ui')
        .asFunction();
    _runInference = _lib
        .lookup<ffi.NativeFunction<InferenceFunc>>('run_local_inference')
        .asFunction();
  }

  String getEmergencyUI() {
    final ptr = _getEmergencyUi();
    return ptr.toDartString();
  }

  void executeInference(String prompt) {
    final ptr = prompt.toNativeUtf8();
    _runInference(ptr);
    malloc.free(ptr);
  }
}
