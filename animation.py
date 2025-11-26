from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

# ============== Animation Variables ==============
# Ball position and movement
ball_x = 150
ball_y = 120
ball_radius = 10
ball_dir_x = 1
ball_dir_y = 1
ball_pause_counter = 0

# Box position and movement
box_x = 100
box_direction = 'right'

# Building colors (changes when box is near)
building_left_color = [0.6, 0.6, 0.6]
building_right_color = [0.6, 0.6, 0.6]

# ============== Settings/Constants ==============
WINDOW_WIDTH = 700
WINDOW_HEIGHT = 500
BASE_HEIGHT = 100

# Building boundaries
LEFT_BUILDING_RIGHT = 200
RIGHT_BUILDING_LEFT = 500

BALL_SPEED_X = 1
BALL_SPEED_Y = 1.8
BOX_SPEED = 1
BOX_WIDTH = 30
BOX_HEIGHT = 30
PAUSE_DURATION = 8

BUILDING_HIGHLIGHT_COLOR = [1.0, 1.0, 0.6]  # Bright yellow when lit
BUILDING_NORMAL_COLOR = [0.6, 0.6, 0.6]


# ============== Drawing Functions ==============
def draw_rectangle(x1, y1, x2, y2, color):
	glColor3f(color[0], color[1], color[2])
	glBegin(GL_QUADS)
	glVertex2f(x1, y1)
	glVertex2f(x2, y1)
	glVertex2f(x2, y2)
	glVertex2f(x1, y2)
	glEnd()


def draw_buildings():
	# Draw left building (gray rectangle)
	draw_rectangle(100, 100, 200, 400, building_left_color)
	# Draw right building (gray rectangle)
	draw_rectangle(500, 100, 600, 400, building_right_color)

	# Draw windows on both buildings
	window_x_positions = [110, 140, 170, 510, 540, 570]
	window_y_positions = [120, 190, 260]
	for x in window_x_positions:
		for y in window_y_positions:
			draw_rectangle(x, y, x + 20, y + 50, [0.3, 0.3, 0.3])


def draw_ground():
	draw_rectangle(50, 30, 650, BASE_HEIGHT, [0.5, 1.0, 0.5])


def draw_ball(x, y, radius):
	glColor3f(1.0, 0.0, 0.0)
	glBegin(GL_POLYGON)
	segments = 36
	for i in range(segments):
		angle = math.radians(i * 360 / segments)
		point_x = x + radius * math.cos(angle)
		point_y = y + radius * math.sin(angle)
		glVertex2f(point_x, point_y)
	glEnd()


def draw_box(x_position):
	draw_rectangle(x_position, 50, x_position + BOX_WIDTH, 50 + BOX_HEIGHT, [0.0, 0.0, 1.0])


# ============== Animation Update Functions ==============
def update_ball():
	"""Move the ball and make it bounce off walls and buildings"""
	global ball_x, ball_y, ball_dir_x, ball_dir_y, ball_pause_counter

	# Move the ball
	ball_x += BALL_SPEED_X * ball_dir_x
	ball_y += BALL_SPEED_Y * ball_dir_y

	# If ball reaches top area, pause briefly then reverse
	if ball_y >= 270:
		if ball_pause_counter < PAUSE_DURATION:
			# hold the ball at the top for a few frames
			ball_y -= BALL_SPEED_Y
			ball_pause_counter += 1
		else:
			ball_dir_y *= -1
			ball_pause_counter = 0

	# If ball hits bottom, bounce back up
	if ball_y <= BASE_HEIGHT + ball_radius:
		ball_y = BASE_HEIGHT + ball_radius
		ball_dir_y *= -1

	# Bounce off left building (right edge at x=200)
	if ball_x - ball_radius <= LEFT_BUILDING_RIGHT and ball_x < LEFT_BUILDING_RIGHT:
		if ball_y < 400:
			ball_x = LEFT_BUILDING_RIGHT + ball_radius
			ball_dir_x = 1

	# Bounce off right building (left edge at x=500)
	if ball_x + ball_radius >= RIGHT_BUILDING_LEFT and ball_x > RIGHT_BUILDING_LEFT:
		if ball_y < 400:
			ball_x = RIGHT_BUILDING_LEFT - ball_radius
			ball_dir_x = -1


def update_box():
	"""Move the box left and right between the buildings"""
	global box_x, box_direction
	if box_direction == 'right':
		box_x += BOX_SPEED
		if box_x + BOX_WIDTH >= 600:
			box_x = 600 - BOX_WIDTH
			box_direction = 'left'
	else:
		box_x -= BOX_SPEED
		if box_x <= 100:
			box_x = 100
			box_direction = 'right'


def update_buildings():
	"""Change building colors when box is nearby"""
	global building_left_color, building_right_color
	# Light up left building when box is near it (x from 100 to 200)
	if 100 <= box_x <= 200:
		building_left_color = BUILDING_HIGHLIGHT_COLOR
	else:
		building_left_color = BUILDING_NORMAL_COLOR

	# Light up right building when box is near it (x from 500 to 600)
	if 500 <= box_x + BOX_WIDTH <= 600:
		building_right_color = BUILDING_HIGHLIGHT_COLOR
	else:
		building_right_color = BUILDING_NORMAL_COLOR


# ============== Main Display Function ==============
def display():
	"""This function is called repeatedly to draw the scene"""
	glClear(GL_COLOR_BUFFER_BIT)
	# Draw everything in the scene
	draw_buildings()
	draw_ground()
	draw_ball(ball_x, ball_y, ball_radius)
	draw_box(box_x)

	# Update all animations for next frame
	update_ball()
	update_box()
	update_buildings()

	glutSwapBuffers()
	glutTimerFunc(16, lambda x: glutPostRedisplay(), 0)


# ============== Program Start ==============
glutInit()
glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutCreateWindow(b"Building Animation")
glClearColor(1.0, 1.0, 1.0, 1.0)

# Set up coordinate system once
glMatrixMode(GL_PROJECTION)
glLoadIdentity()
glOrtho(0, WINDOW_WIDTH, 0, WINDOW_HEIGHT, -1, 1)
glMatrixMode(GL_MODELVIEW)

glutDisplayFunc(display)
glutMainLoop()