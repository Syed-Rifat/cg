from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def draw():
    glClear(GL_COLOR_BUFFER_BIT)
    glOrtho(0, 500, 0, 500, -1, 1)

    glBegin(GL_LINES)
    glColor3f(1,1,0)
    glVertex2f(50, 100)
    glVertex2f(150, 100)
    glEnd()

    glBegin(GL_QUADS)
    glColor3f(1,0,1)
    glVertex2f(200,200)
    glVertex2f(250,200)    
    glVertex2f(250,250)
    glVertex2f(200,250)
    glEnd()

    glBegin(GL_TRIANGLES)
    glColor3f(1,0,1)
    glVertex2f(300,200)
    glVertex2f(350,200)    
    glVertex2f(350,250)
    glEnd()

    glBegin(GL_POLYGON)
    glColor3f(0,0,1)
    glVertex2f(400,200)
    glVertex2f(450,200)    
    glVertex2f(450,250)
    glVertex2f(420,270)
    glVertex2f(400,250)
    glEnd()

    glFlush()
    

glutInit()
glutInitWindowSize(500,500)
glutCreateWindow(b"Basic Shape")
glutDisplayFunc(draw)
glutMainLoop()