from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *   

# Steering variables
current_angle = 0.0
target_angle = 0.0
rotation_speed = 0.7  
max_rotation = 45.0   

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)  # Black background
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-2.0, 2.0, -2.0, 2.0)  

def drawRectangle():
    glPushMatrix()
    glRotatef(current_angle, 0, 0, 1)  # Rotate around Z-axis for 2D rotation
    
    # Draw the central rectangle (horizontal)
    glBegin(GL_QUADS)
    glColor3f(0.0, 0.7, 1.0) 
    glVertex2f(-0.5, -0.15)   
    glVertex2f(0.5, -0.15)
    glVertex2f(0.5, 0.15)
    glVertex2f(-0.5, 0.15)
    glEnd()
    
    # Draw left vertical rectangle
    glBegin(GL_QUADS)
    glColor3f(0.0, 0.7, 1.0)  
    glVertex2f(-0.9, -0.4)    
    glVertex2f(-0.6, -0.4)    
    glVertex2f(-0.6, 0.4)
    glVertex2f(-0.9, 0.4)
    glEnd()
    
    # Draw right vertical rectangle
    glBegin(GL_QUADS)
    glColor3f(0.0, 0.7, 1.0)  
    glVertex2f(0.2, -0.4)    
    glVertex2f(0.5, -0.4)
    glVertex2f(0.5, 0.4)
    glVertex2f(0.2, 0.4)
    glEnd()
    
    glPopMatrix()

def update_rotation(value):
    global current_angle, target_angle
    
    # Smoothly interpolate current_angle towards target_angle
    if current_angle < target_angle:
        current_angle = min(current_angle + rotation_speed, target_angle)
    elif current_angle > target_angle:
        current_angle = max(current_angle - rotation_speed, target_angle)
    
    glutPostRedisplay()
    glutTimerFunc(16, update_rotation, 0)  # 60 FPS update rate

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()
    
    drawRectangle()
    glutSwapBuffers()

def specialkeys(key, x, y):
    global target_angle
    
    if key == GLUT_KEY_LEFT:
        target_angle = max_rotation  # Rotate left up to max_rotation degrees
    elif key == GLUT_KEY_RIGHT:
        target_angle = -max_rotation  # Rotate right up to -max_rotation degrees
    
    glutPostRedisplay()

def specialKeysUp(key, x, y):
    global target_angle
    
    if key == GLUT_KEY_LEFT or key == GLUT_KEY_RIGHT:
        target_angle = 0.0  # Return to center when key is released
    
    glutPostRedisplay()

def keyboard(key, x, y):
    if key == b'\x1b':  # ESC key
        exit()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(800, 800)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"2D Steering Simulation")
    
    init()
    
    glutDisplayFunc(display)
    glutSpecialFunc(specialkeys)
    glutSpecialUpFunc(specialKeysUp)
    glutKeyboardFunc(keyboard)
    glutTimerFunc(0, update_rotation, 0)
    
    print("Controls:")
    print("LEFT Arrow  - Rotate left (max 45°)")
    print("RIGHT Arrow - Rotate right (max -45°)")
    print("ESC        - Exit")
    
    glutMainLoop()

if __name__ == "__main__":
    main()