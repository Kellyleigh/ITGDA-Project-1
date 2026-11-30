import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Define the vertices and edges for each model
models = {
    "cube": {
        "vertices": [
            [1, -1, -1], [1, 1, -1], [-1, 1, -1], [-1, -1, -1],
            [1, -1, 1], [1, 1, 1], [-1, -1, 1], [-1, 1, 1]
        ],
        "edges": [
            (0, 1), (0, 3), (0, 4), (2, 1),
            (2, 3), (2, 7), (6, 3), (6, 4),
            (6, 7), (5, 1), (5, 4), (5, 7)
        ],
          "faces": [
              {"vertices": [0, 3, 2, 1], "color": (1, 0, 0)},  # Front
              {"vertices": [4, 5, 7, 6], "color": (0, 1, 0)},  # Back
              {"vertices": [0, 1, 5, 4], "color": (0, 0, 1)},  # Right
              {"vertices": [2, 3, 6, 7], "color": (1, 1, 0)},  # Left
              {"vertices": [1, 2, 7, 5], "color": (1, 0, 1)},  # Top
              {"vertices": [0, 4, 6, 3], "color": (0, 1, 1)}   # Bottom
        ]

    },
    "pyramid": {
        "vertices": [
            [1, -1, 1],  # Apex
            [-1, -1, 1],  # Base vertex 1
            [0, -1, -1],  # Base vertex 2
            [1, 1, 0.5]   # Base vertex 4
        ],
        "edges": [
            (0, 1), (0, 2), (0, 3),  # Edges from apex to base
            (2, 1), (2, 3), (3, 1)  # Base edges
        ],
      "faces": [
          {"vertices": [0, 1, 2], "color": (1, 0, 0)},  # Front face
          {"vertices": [0, 2, 3], "color": (0, 1, 0)},  # Right face
          {"vertices": [0, 3, 1], "color": (0, 0, 1)},  # Left face
          {"vertices": [3, 2, 1], "color": (1, 1, 0)}   # Base face
        ]
    },
    "prism": {
        "vertices": [
            # Bottom triangle
            [-1, -1, 1],  # Vertex 0
            [1, -1, 1],   # Vertex 1
            [0, 1, 1],    # Vertex 2
            [-1, -1, -1],   # Vertex 3
            [1, -1, -1],    # Vertex 4
            [0, 1, -1]      # Vertex 5
        ],
        "edges": [
            # Bottom triangle
            (0, 1), (0, 2), (1, 2),
            # Top triangle
            (3, 4), (3, 5), (4, 5),
            # Connecting edges
            (0, 3), (1, 4), (2, 5)
        ],
        "faces": [
            {"vertices": [0, 3, 4, 1], "color": (1, 0, 0)},  # Front
            {"vertices": [1, 4, 5, 2], "color": (0, 1, 0)},  # Right
            {"vertices": [2, 5, 3, 0], "color": (0, 0, 1)},  # Left
            {"vertices": [0, 1, 2], "color": (1, 1, 0)},     # Bottom (CCW)
            {"vertices": [3, 5, 4], "color": (1, 0, 1)}      # Top (CCW)
        ]
    }
}

def draw_model(model):
    # Enable features
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_CULL_FACE)
    glCullFace(GL_BACK)
    glFrontFace(GL_CCW)
    
    # Draw faces with proper color handling
    for face in model["faces"]:
        glColor3fv(face["color"])  # Set color before drawing
        
        if len(face["vertices"]) == 3:
            glBegin(GL_TRIANGLES)
            for vertex in face["vertices"]:
                glVertex3fv(model["vertices"][vertex])
            glEnd()
        else:
            glBegin(GL_QUADS)
            for vertex in face["vertices"]:
                glVertex3fv(model["vertices"][vertex])
            glEnd()
    
    # Draw edges (temporarily disable culling)
    glDisable(GL_CULL_FACE)
    glColor3f(1, 1, 1)  # White edges
    glBegin(GL_LINES)
    for edge in model["edges"]:
        for vertex in edge:
            glVertex3fv(model["vertices"][vertex])
    glEnd()
    glEnable(GL_CULL_FACE)

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF|OPENGL)
    
    # Set perspective
    gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
    
    # Position camera - move back 8 units
    glTranslatef(0.0, 0.0, -8)
    
    # Enable depth testing for proper 3D rendering (Question 5 - important for opaque faces)
    glEnable(GL_DEPTH_TEST)
    
    # Enable backface culling (Question 5 - ensures we don't see inside models)
    glEnable(GL_CULL_FACE)
    glCullFace(GL_BACK)
    glFrontFace(GL_CCW)
    
    current_model = "cube"
    
    # Transformation states (Questions 2, 3, and 4)
    translation = [0.0, 0.0, 0.0]
    rotation = [0.0, 0.0, 0.0]
    scale = [1.0, 1.0, 1.0]
    auto_rotate = True
    clock = pygame.time.Clock()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    current_model = "cube"
                elif event.key == pygame.K_2:
                    current_model = "pyramid"
                elif event.key == pygame.K_3:
                    current_model = "prism"
                # Translation controls (Question 2)
                elif event.key == pygame.K_q:  # +X
                    translation[0] += 0.2
                elif event.key == pygame.K_a:  # -X
                    translation[0] -= 0.2
                elif event.key == pygame.K_w:  # +Y
                    translation[1] += 0.2
                elif event.key == pygame.K_s:  # -Y
                    translation[1] -= 0.2
                elif event.key == pygame.K_e:  # +Z
                    translation[2] += 0.2
                elif event.key == pygame.K_d:  # -Z
                    translation[2] -= 0.2
                # Rotation controls (Question 3)
                elif event.key == pygame.K_r:  # +X rotation
                    rotation[0] += 5.0
                    auto_rotate = False
                elif event.key == pygame.K_f:  # -X rotation
                    rotation[0] -= 5.0
                    auto_rotate = False
                elif event.key == pygame.K_t:  # +Y rotation
                    rotation[1] += 5.0
                    auto_rotate = False
                elif event.key == pygame.K_g:  # -Y rotation
                    rotation[1] -= 5.0
                    auto_rotate = False
                elif event.key == pygame.K_y:  # +Z rotation
                    rotation[2] += 5.0
                    auto_rotate = False
                elif event.key == pygame.K_h:  # -Z rotation
                    rotation[2] -= 5.0
                    auto_rotate = False
                # Scaling controls (Question 4)
                elif event.key == pygame.K_u:  # +X scale
                    scale[0] += 0.1
                elif event.key == pygame.K_j:  # -X scale
                    scale[0] = max(0.1, scale[0] - 0.1)
                elif event.key == pygame.K_i:  # +Y scale
                    scale[1] += 0.1
                elif event.key == pygame.K_k:  # -Y scale
                    scale[1] = max(0.1, scale[1] - 0.1)
                elif event.key == pygame.K_o:  # +Z scale
                    scale[2] += 0.1
                elif event.key == pygame.K_l:  # -Z scale
                    scale[2] = max(0.1, scale[2] - 0.1)
                elif event.key == pygame.K_SPACE:  # Toggle auto-rotate
                    auto_rotate = not auto_rotate
                elif event.key == pygame.K_0:  # Reset all transformations
                    translation = [0.0, 0.0, 0.0]
                    rotation = [0.0, 0.0, 0.0]
                    scale = [1.0, 1.0, 1.0]
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
        
        # Automatic rotation when not manually rotating
        if auto_rotate:
            rotation[1] += 1  # Auto-rotate around Y-axis
        
        # Clear the screen
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
        glClearColor(0.0, 0.0, 0.0, 1.0)  # Black background
        glShadeModel(GL_SMOOTH)
        
        # Save the current matrix
        glPushMatrix()
        
        # Apply translation (Question 2)
        glTranslatef(translation[0], translation[1], translation[2])
        
        # Apply rotations (Question 3)
        glRotatef(rotation[0], 1, 0, 0)  # X-axis
        glRotatef(rotation[1], 0, 1, 0)  # Y-axis
        glRotatef(rotation[2], 0, 0, 1)  # Z-axis
        
        # Apply scaling (Question 4)
        glScalef(scale[0], scale[1], scale[2])
        
        # Draw the current model (Question 5 - now includes colored faces)
        draw_model(models[current_model])
        
        # Restore the matrix
        glPopMatrix()
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
