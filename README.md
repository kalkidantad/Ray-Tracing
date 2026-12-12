# Ray Tracing Tweaks

A small Python path tracer used to see how materials, object size, sample count, new shapes, and the camera change a rendered image. It started from the RayTrace lecture renderer.

![Render of two spheres, a box, a floor, and a small light](sample.png)

## What it does

For each pixel the renderer shoots several rays from the camera, keeps the closest hit, and follows bounces until a ray misses or reaches the depth limit. Matte surfaces scatter randomly, metal reflects, glass refracts, and the only illumination is a small sphere that emits light. The camera only chooses the rays; it does not light the scene.

The scene in `sample.py` is:

- a shiny gray sphere and a matte blue sphere
- a matte blue box on the left
- a gray floor
- a small white light between the camera and the spheres

Missed rays become a flat blue background. With the default of 3 samples per pixel the image is noisy. Raising that count smooths it.

## Setup

Requires Python 3.

```bash
pip install -r requirements.txt
python sample.py
