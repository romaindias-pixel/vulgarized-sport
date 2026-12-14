"""Expose phoneme durations from the Kokoro ONNX model (needed for word timings / animated captions)."""
import onnx, sys
src, dst = sys.argv[1], sys.argv[2]
m = onnx.load(src)
node = onnx.helper.make_node("Identity", ["/encoder/Clip_output_0"], ["duration"], name="duration_out")
m.graph.node.append(node)
m.graph.output.append(onnx.helper.make_tensor_value_info("duration", onnx.TensorProto.FLOAT, None))
onnx.save(m, dst)
print("saved", dst)
