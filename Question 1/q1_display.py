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
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
        
        # Rotate the model slightly for better visualization
        #glRotatef(1, 3, 1, 1)
        
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
        draw_model(models[current_model])
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
