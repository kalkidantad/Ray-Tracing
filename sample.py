import numpy as np
from PIL import Image
from Hitable import Scene, Sphere
from Material import Lambertian, Metal
from cli import render
from Camera import Camera
from Texture import *
from Light import *
from Material import Dielectric 
from Hitable import XZPlane, YZPlane, Box


metallic_texture = ConstantTexture(np.array([0.9, 0.9, 0.9]))
blue_texture = ConstantTexture(np.array([0.2, 0.2, 0.5]))
gray_texture = ConstantTexture(np.array([0.5, 0.5, 0.5]))
diffuse_light_texture = ConstantTexture(np.array([4.0, 4.0, 4.0]))

metal = Metal(metallic_texture)
blue = Lambertian(blue_texture)
gray = Lambertian(gray_texture)
light = DiffuseLight(diffuse_light_texture)

# scene = Scene([
#     #original 
#     Sphere(np.array([-0.7,0,0]), 0.5, metal),
#     Sphere(np.array([0.7,0,0]), 0.5, blue),
#     #metal resulting mirror reflection
#     # dielectric material resulting in glass-like appearance/transparent
#     # Sphere(np.array([-0.7,0,0]), 1.2, Metal(ConstantTexture(np.array([1.0, 0.84, 0.0])))),
#     # Sphere(np.array([0.7,0,0]), 0.5, Dielectric(1.5)),


#     # to Make left sphere big and right small
#     # Sphere(np.array([-0.7,0,0]), 1.2, metal),
#     # Sphere(np.array([0.7,0,0]), 0.25, blue),

#     Sphere(np.array([0, -40, 0]), 39.5, gray),
#     Sphere(np.array([0.2, 0.7, 1]), 0.1, light),


# ])

"""2 spheres

1 box cube

floor

side wall

a light sphere"""


scene = Scene([
    Sphere(np.array([-0.8,0,0]), 0.5, metal),
    Sphere(np.array([0.8,0,0]), 0.5, blue),
    Box(np.array([-1.5,-0.5,-1]), np.array([-0.5,0.5,0]), blue),
    XZPlane(-5,5,-5,5,-1.0, gray),
    YZPlane(2,2,-3,3,2, gray),
    Sphere(np.array([0.2, 0.7, 1]), 0.1, light),
])


camera = Camera(np.array([3,1.2,5]), target=np.array([-0.5,0,0]), vfov=24, aspect=16/9, aperture=0.0)

# change camera view (move it higher) , zoom out , increase depth of field
# camera = Camera(np.array([3,3,5]), target=np.array([0,0,0]), vfov=60, aspect=16/9, aperture=0.5)


render(camera, scene)