# Performance notes

The prototype uses a single 120 × 120 subdivided terrain mesh, instanced meshes for repeated props and vegetation, a capped pixel ratio of 1.5, frustum culling disabled for some world instances, 1024 × 1024 directional shadows and a clamped 50 ms simulation timestep. The scene includes 500 dust points and a small set of cloud groups.

No frame-rate measurement has been made on the target Intel/NVIDIA laptop, so no FPS claim is made. For the demo, use the laptop's browser performance tools and the F3 movement panel. If frame pacing is poor, first disable shadows in the pause settings and reduce renderer pixel ratio or the ambient particle count. A future pass should profile GPU/CPU separately, add distance-based vegetation detail, and restore accurate instance bounds instead of disabling frustum culling globally.
