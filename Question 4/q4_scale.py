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
        ]
    }
}

def draw_model(model):
    glBegin(GL_LINES)
    for edge in model["edges"]:
        for vertex in edge:
            glVertex3fv(model["vertices"][vertex])
    glEnd()

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF|OPENGL)
    
    # Set perspective
    gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
    
    # Position camera - move back 5 units
    glTranslatef(0.0, 0.0, -5)
    
    # Enable depth testing
    glEnable(GL_DEPTH_TEST)
    
    current_model = "cube"
    # Transformation states (Questions 2, 3, and 4)
    translation = [0.0, 0.0, 0.0]
    rotation = [0.0, 0.0, 0.0]
    scale = [1.0, 1.0, 1.0]  # Initial scale is 1 (no scaling)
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
                # Scaling controls (Question 4 addition)
                elif event.key == pygame.K_u:  # +X scale
                    scale[0] += 0.1
                elif event.key == pygame.K_j:  # -X scale
                    scale[0] = max(0.1, scale[0] - 0.1)  # Prevent zero/negative scale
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
        
        # Save the current matrix
        glPushMatrix()
        
        # Apply translation (Question 2)
        glTranslatef(translation[0], translation[1], translation[2])
        
        # Apply rotations (Question 3)
        glRotatef(rotation[0], 1, 0, 0)  # X-axis
        glRotatef(rotation[1], 0, 1, 0)  # Y-axis
        glRotatef(rotation[2], 0, 0, 1)  # Z-axis
        
        # Apply scaling (Question 4 addition)
        glScalef(scale[0], scale[1], scale[2])
        
        # Draw the current model
        draw_model(models[current_model])
        
        # Restore the matrix
        glPopMatrix()
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
