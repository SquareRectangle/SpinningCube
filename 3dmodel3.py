from tkinter import *
import time
import math
import numpy as np
from cubegenerator import Cube
import threading

WIDTH = 500
HEIGHT = 500

state_changed = False
state = 0
window = Tk()
canvas = Canvas(window, width=WIDTH, height=HEIGHT)
canvas.pack()

x_theta, y_theta, z_theta = 0, 0, 0
polygon = []

def state_changer():
    global state_changed, state
    while True:
        state_changed = True
        state = 1
        time.sleep(2)
        state_changed = True
        state = 0
        time.sleep(2)



def createGrid():
    twoD_rect_list = []
    for i in range (0, 10):
        oneD_rect_list = []
        for j in range(0, 10):
            rect_id = canvas.create_rectangle(i*WIDTH/10, j*HEIGHT/10, i*WIDTH/10 + WIDTH/10, j*HEIGHT/10+HEIGHT/10 , fill="white", outline="black")
            oneD_rect_list.append(rect_id)
        twoD_rect_list.append(oneD_rect_list)
    print(twoD_rect_list)

def generate_quadrilateral(coordinates):
    polygon = canvas.create_polygon(
        coordinates,
        fill="blue",
        outline="black",
        width=2
    )
    return polygon

def compute_projected_coordinates(x_1, y_1, z_1, z_prime = 200):
    x_prime = x_1 * z_prime / z_1 + WIDTH/2
    y_prime = y_1 * z_prime / z_1 * -1 + HEIGHT/2
    return x_prime, y_prime

def set_order(list_of_polygons, polygon_IDs):
    i = 0
    z_avg_index = []
    order_dict = {}
    for polygon in list_of_polygons:
        z_list = []
        for coordinates in polygon:
            z = coordinates[2]
            z_list.append(z)
        z_avg = 0
        for z_value in z_list:
            z_avg += z_value
        z_avg /= len(z_list)
        z_avg_index.append(z_avg)
    
    for polygonID in polygon_IDs:
        order_dict[z_avg_index[i]] = polygonID
        i += 1
    
    sorted_avgs = sorted(z_avg_index)

    for i in range (0, len(sorted_avgs)):
        if i == 0:
            canvas.tag_lower(order_dict[sorted_avgs[i]])
        else:
            canvas.tag_raise(order_dict[sorted_avgs[i-1]], order_dict[sorted_avgs[i]])

def set_order2(list_of_polygons, polygon_IDs):
    # compute a depth per face (max z is more stable than avg)
    depths = []
    for i, face in enumerate(list_of_polygons):
        z_val = max(p[2] for p in face)
        depths.append((z_val, i))

    # far -> near (larger z first)
    depths.sort(reverse=True)

    # put everything at the bottom, then raise in order
    for pid in polygon_IDs:
        canvas.tag_lower(pid)
    for _, idx in depths:
        canvas.tag_raise(polygon_IDs[idx])

def initialize_3D_shape(cube):
        global polygon
        
        for face in cube:
            coordinate_list = []
            for coordinate in face:
                proj_coords = compute_projected_coordinates(*coordinate)
                coordinate_list.extend(proj_coords)
            polyID = generate_quadrilateral(coordinate_list)
            polygon.append(polyID)

def rotate_cube(cube, center):
    global polygon



    def compute_rotated_coordinates(list_of_polygons, center):
        global x_theta, y_theta, z_theta

        R_x = np.array([
            [1,0,0],
            [0, np.cos(x_theta), -np.sin(x_theta)],
            [0, np.sin(x_theta), np.cos(x_theta)]
        ])
        R_y = np.array([
            [np.cos(y_theta), 0, np.sin(y_theta)],
            [0, 1, 0],
            [-np.sin(y_theta), 0, np.cos(y_theta)]
        ])
        R_z = np.array([
            [np.cos(z_theta), -np.sin(z_theta), 0],
            [np.sin(z_theta), np.cos(z_theta), 0],
            [0, 0, 1]
        ])

        c_x, c_y, c_z = center

        rotated_polygons = []

        for face in list_of_polygons:
            new_polygon = []
            for coordinate in face:
                x,y,z = coordinate
                p_v = np.array([x,y,z])
                c_c = np.array ([c_x,c_y,c_z])
                new_coords = R_x @ R_y @ R_z @ (p_v - c_c) + c_c
                new_polygon.append(new_coords.tolist())
            rotated_polygons.append(new_polygon)
        
        x_theta += 0
        y_theta += .1
        z_theta += 0

        return rotated_polygons

    

    polygons = compute_rotated_coordinates(cube, center)

    set_order2(polygons, polygon)

    i = 0
    for face in polygons:
        coordinate_list = []
        for coordinate in face:
            proj_coords = compute_projected_coordinates(*coordinate)
            coordinate_list.extend(proj_coords)
    
        canvas.coords(polygon[i], *coordinate_list)
        i +=1
    """
    if not state_changed:
        window.after(100, rotate_cube, cube, center)
    else:
        pass
    """


def main():


    center = (0, 0, 400)
    cube0 = [
        [
            [50, -50, 250],
            [50, -50, 150],
            [50, 50, 250],
            [50, 50, 150]
        ],
        [
            [50, 50, 250],
            [50, 50, 150],
            [-50, 50, 250],
            [-50, 50, 150]
        ],
        [
            [-50, 50, 250],
            [-50, 50, 150],
            [-50, -50, 250],
            [-50, -50, 150]
        ],
        [
            [50, -50, 250],
            [50, -50, 150],
            [-50, -50, 250],
            [-50, -50, 150]
        ],
        [
            [-50,50,250],
            [50,-50,250],
            [-50,-50,250],
            [50,50,250]
        ],
        [
            [50,50,150],
            [-50,-50, 150],
            [50,-50,150],
            [-50,50,150]
        ]
    ]

    cube2 = [
    # Front face (z = 250)
    [
        [-50, -50, 250],
        [50, -50, 250],
        [50,  50, 250],
        [-50, 50, 250]
    ],
    # Back face (z = 150)
    [
        [-50, -50, 150],
        [50, -50, 150],
        [50,  50, 150],
        [-50, 50, 150]
    ],
    # Right face (x = 50)
    [
        [50, -50, 150],
        [50, -50, 250],
        [50,  50, 250],
        [50,  50, 150]
    ],
    # Left face (x = -50)
    [
        [-50, -50, 150],
        [-50, -50, 250],
        [-50,  50, 250],
        [-50,  50, 150]
    ],
    # Top face (y = 50)
    [
        [-50, 50, 150],
        [50,  50, 150],
        [50,  50, 250],
        [-50, 50, 250]
    ],
    # Bottom face (y = -50)
    [
        [-50, -50, 150],
        [50,  -50, 150],
        [50,  -50, 250],
        [-50, -50, 250]
    ]
]

    cube = Cube(-50,-50,400,100).cube()
    cube1 = Cube(50, -50, 400, 100).cube()

    coords = cube + cube1
    createGrid()
    
    initialize_3D_shape(coords)

    def manager():
        if state == 0:
            rotate_cube(cube, center)
        elif state == 1:
            rotate_cube(cube+cube1, center)

        window.after(100, manager)

    manager()
    window.mainloop()


t1 = threading.Thread(target=state_changer, daemon=True)
t1.start()

main()