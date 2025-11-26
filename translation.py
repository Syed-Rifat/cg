from OpenGL.GL import *
from OpenGL.GLUT import *

def drawTriangle():
    glBegin(GL_TRIANGLES)
    glVertex2f(0, 0)
    glVertex2f(100, 100)
    glVertex2f(200, 0)
    glEnd()
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glOrtho(-500, 500,-500, 500,-1, 1)

    glColor3f(1.0, 1.0, 1.0)
    drawTriangle()

    glTranslatef(100, 50, 0)
    glRotate(180, 0, 0, 1)
    glTranslatef(-100,-50, 0)
    # glScalef(2, 2, 1)

    glColor3f(1.0, 0.0, 0.0)
    drawTriangle()
  

    glFlush()
glutInit()
glutInitWindowSize(500, 500)
glutCreateWindow(b"Rotation Transformation")
glutDisplayFunc(display)
glutMainLoop()