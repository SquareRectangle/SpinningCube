class Cube:

    def __init__(self, x, y, z, l):
        self.x = x
        self.y = y
        self.z = z
        self.l = l
    
    def cube(self):
        c = self.l / 2
        x = self.x 
        y = self.y
        z = self.z
        cc =    [
                    [
                        [-c+x, -c+y, c+z],
                        [c+x, -c+y, c+z],
                        [c+x,  c+y, c+z],
                        [-c+x, c+y, c+z]
                    ],
                    # Back face (z = 1c+x)
                    [
                        [-c+x, -c+y, -c+z],
                        [c+x, -c+y, -c+z],
                        [c+x,  c+y, -c+z],
                        [-c+x, c+y, -c+z]
                    ],
                    # Right face (x = c+x)
                    [
                        [c+x, -c+y, -c+z],
                        [c+x, -c+y, c+z],
                        [c+x,  c+y, c+z],
                        [c+x,  c+y, -c+z]
                    ],
                    # Left face (x = )
                    [
                        [-c+x, -c+y, -c+z],
                        [-c+x, -c+y, c+z],
                        [-c+x,  c+y, c+z],
                        [-c+x,  c+y, -c+z]
                    ],
                    # Top face (y = c+x)
                    [
                        [-c+x, c+y, -c+z],
                        [c+x,  c+y, -c+z],
                        [c+x,  c+y, c+z],
                        [-c+x, c+y, c+z]
                    ],
                    # Bottom face (y = -c+x)
                    [
                        [-c+x, -c+y, -c+z],
                        [c+x,  -c+y, -c+z],
                        [c+x,  -c+y, c+z],
                        [-c+x, -c+y, c+z]
                    ]
                ]
        return cc


cube1 = Cube(0,0,200,50)
coords = cube1.cube()
print(coords)