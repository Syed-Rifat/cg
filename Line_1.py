from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def bresenhamLine(x0, y0, x1, y1):  
    dx = x1 - x0
    dy = y1 - y0
    p = 2 * dy - dx
    x = x0
    y = y0
    glVertex2f(x, y)
    while x <= x1:
        if p >= 0:
            y = y + 1
            p = p + 2 * dy - 2 * dx
        else:
            p = p + 2 * dy
        x = x + 1
        glVertex2f(x, y)


def ddaline(x1, y1, x2, y2):  
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    step = max(dx, dy)
    x, y = x1, y1
    xinc = dx / step
    yinc = dy / step
    glVertex2f(x, y)

    for i in range(step):
        x = x + xinc
        y = y + yinc
        glVertex2f(x, y)

def bresenhamCircle(xc, yc, r):
    x = 0
    y = r
    p = 3 - 2*r
    
    while x <= y:
        
        if p < 0:
            p += 4*x + 6
        else:
            p = p + 4*(x-y) + 10
            y -= 1
        x += 1
        # Plot all eight octants
        glVertex2f(xc + x, yc + y)
        glVertex2f(xc - x, yc + y)
        glVertex2f(xc + x, yc - y)
        glVertex2f(xc - x, yc - y)
        glVertex2f(xc + y, yc + x)
        glVertex2f(xc - y, yc + x)
        glVertex2f(xc + y, yc - x)
        glVertex2f(xc - y, yc - x)

def draw():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glOrtho(0, 500, 0, 500, 0.0, 1.0)    #lr,bt,nf
    
    glColor3f(1.0, 1.0, 1.0)
    # Bresenham Line:
    glBegin(GL_POINTS)
    glColor3f(1.0, 1.0, 0.0)    #yellow
    bresenhamLine(50, 100, 150, 120)
    glEnd()
    # DDA Line:
    glBegin(GL_POINTS)
    glColor3f(1.0, 0.0, 1.0)   #magenta
    ddaline(200, 100, 300, 120)
    glEnd()
    # Bresenham Circle:
    glBegin(GL_POINTS)
    glColor3f(0.0, 1.0, 1.0)   #cyan
    bresenhamCircle(250, 250, 50)
    glEnd()
   
    glFlush()    #for single buffer
    glutSwapBuffers()#for double 

#initial setup
glutInit()
glutInitWindowSize(500,500)
glutCreateWindow(b"Basic Shape")
glutDisplayFunc(draw)
glutMainLoop()                           