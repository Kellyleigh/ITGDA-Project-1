# ITGDA Project – Interactive 3D Graphics and Transformations

A Python-based 3D graphics project exploring geometric modelling, rendering, and interactive transformations using Pygame and OpenGL.

The project consists of five progressive exercises, starting with basic 3D wireframe models and building towards interactive translation, rotation, scaling, and coloured 3D surfaces.

## Project Overview

The repository contains five exercises, each extending the previous implementation.

### Question 1 – 3D Model Display

Introduces basic 3D rendering by displaying three geometric models.

**Features:**
- Renders a cube, pyramid, and triangular prism.
- Uses vertices and edges to define each model.
- Displays models as wireframes.
- Allows users to switch between models using the keyboard.
- Uses perspective projection and depth testing.

### Question 2 – Model Translation

Introduces movement of 3D models along the X, Y, and Z axes.

**Features:**
- Interactive movement along all three axes.
- Applies translation transformations using OpenGL.
- Retains the ability to switch between geometric models.
- Uses keyboard input to control model positioning.

### Question 3 – Model Rotation

Extends the application with interactive rotation controls.

**Features:**
- Rotates models around the X, Y, and Z axes.
- Supports positive and negative rotation adjustments.
- Includes automatic rotation around the Y-axis.
- Allows automatic rotation to be paused or resumed.
- Retains the translation functionality from Question 2.

### Question 4 – Model Scaling

Introduces independent scaling along the three axes.

**Features:**
- Increases or decreases model dimensions along the X-axis.
- Increases or decreases model dimensions along the Y-axis.
- Increases or decreases model dimensions along the Z-axis.
- Prevents scaling values from reaching zero or becoming negative through the interactive controls.
- Retains translation and rotation functionality.

### Question 5 – Coloured 3D Models

Extends the application with coloured model surfaces and improved visibility.

**Features:**
- Renders coloured faces on the cube, pyramid, and prism.
- Assigns different colours to individual faces.
- Draws white edges to highlight model geometry.
- Uses depth testing and back-face culling.
- Combines model selection, translation, rotation, and scaling in one application.

## Technologies Used

- **Python 3** – Application development
- **Pygame** – Window creation, event handling, and application loop
- **PyOpenGL** – OpenGL graphics rendering
- **OpenGL GLU** – Perspective projection utilities
- **PyOpenGL_accelerate** – Optional performance acceleration for PyOpenGL

## Repository Structure

```text
ITGDA-Project-1/
│
├── Question 1/
│   ├── q1_display.py
│   └── ReadMe.txt
│
├── Question 2/
│   ├── q2_translate.py
│   └── ReadMe.txt
│
├── Question 3/
│   ├── q3_rotate.py
│   └── ReadMe.txt
│
├── Question 4/
│   ├── q4_scale.py
│   └── ReadMe.txt
│
└── Question 5/
    ├── q5_colour.py
    └── ReadMe.txt
```

Each question contains its own Python implementation and accompanying instructions.

## Getting Started

### Prerequisites

- Windows, Linux, or macOS
- Python 3
- A graphics environment with OpenGL support

### 1. Clone the repository

```bash
git clone https://github.com/Kellyleigh/ITGDA-Project-1.git
cd ITGDA-Project-1
```

### 2. Install dependencies

Open a terminal or Command Prompt and run:

```bash
python -m pip install pygame PyOpenGL PyOpenGL_accelerate
```

`PyOpenGL_accelerate` is optional. If installation fails, try:

```bash
python -m pip install pygame PyOpenGL
```

### 3. Run an exercise

Navigate to the relevant question directory and run its Python file.

For example, to run the final exercise:

```bash
python "Question 5/q5_colour.py"
```

Each exercise can be run independently.

## Keyboard Controls

The final application (Question 5) combines the functionality developed across the exercises.

### Model Selection

| Key | Action |
|---|---|
| `1` | Select cube |
| `2` | Select pyramid |
| `3` | Select triangular prism |

### Translation

| Key | Action |
|---|---|
| `Q` | Move along positive X |
| `A` | Move along negative X |
| `W` | Move along positive Y |
| `S` | Move along negative Y |
| `E` | Move along positive Z |
| `D` | Move along negative Z |

### Rotation

| Key | Action |
|---|---|
| `R` / `F` | Rotate around X-axis |
| `T` / `G` | Rotate around Y-axis |
| `Y` / `H` | Rotate around Z-axis |

The first key in each pair rotates in the positive direction; the second rotates in the negative direction.

### Scaling

| Key | Action |
|---|---|
| `U` / `J` | Increase / decrease X-axis scale |
| `I` / `K` | Increase / decrease Y-axis scale |
| `O` / `L` | Increase / decrease Z-axis scale |

### Additional Controls

| Key | Action |
|---|---|
| `Spacebar` | Toggle automatic rotation |
| `0` | Reset translation, rotation, and scaling |
| `Esc` | Exit the application |

## Key Learning Areas

This project demonstrates practical experience with:

- 3D coordinate systems and geometric modelling
- Vertices, edges, and polygon faces
- Wireframe and surface rendering
- Perspective projection
- OpenGL graphics programming
- Translation, rotation, and scaling transformations
- Keyboard-based interaction
- Pygame event handling
- Depth testing and back-face culling
- Combining multiple transformations in a graphics application

## Limitations

- The project uses basic geometric models rather than imported 3D assets.
- Rendering relies on traditional OpenGL immediate-mode functions.
- The applications are educational demonstrations rather than production graphics software.
- Graphics support and compatibility depend on the system's available OpenGL environment.
- The repository does not currently include a dependency file such as `requirements.txt`.

## Author

**Kelly-Leigh England(Fourie)**

GitHub: [@Kellyleigh](https://github.com/Kellyleigh)

---

*An academic computer graphics project demonstrating interactive 3D modelling and geometric transformations using Python and OpenGL.*
