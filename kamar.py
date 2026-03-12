from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

# Sudut rotasi untuk animasi
angle = 0.0

def init_gl():
    glClearColor(0.15, 0.15, 0.15, 1.0)
    glEnable(GL_DEPTH_TEST)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, 800.0/600.0, 0.1, 100.0)
    glMatrixMode(GL_MODELVIEW)

def draw_floor():
    glColor3f(0.6, 0.6, 0.6) 
    glPushMatrix()
    glTranslatef(0.0, -0.6, 0.0) 
    glScalef(8.0, 0.1, 8.0)      
    glutSolidCube(1.0)
    glPopMatrix()

def draw_walls():
    glColor3f(0.9, 0.9, 0.8) 

    # Tembok Kiri
    glPushMatrix()
    glTranslatef(-4.0, 2.0, 0.0)
    glScalef(0.2, 5.2, 8.0)
    glutSolidCube(1.0)
    glPopMatrix()

    # Tembok Belakang
    glPushMatrix()
    glTranslatef(0.0, 2.0, -4.0)
    glScalef(8.0, 5.2, 0.2)
    glutSolidCube(1.0)
    glPopMatrix()

def draw_window():
    # Kaca Jendela
    glColor3f(0.4, 0.7, 0.9)
    glPushMatrix()
    glTranslatef(1.5, 2.5, -3.85) 
    glScalef(1.5, 1.5, 0.1)
    glutSolidCube(1.0)
    glPopMatrix()

    # Bingkai Jendela 
    glColor3f(0.3, 0.3, 0.3)
    
    glPushMatrix()
    glTranslatef(1.5, 3.3, -3.8)
    glScalef(1.7, 0.1, 0.15)
    glutSolidCube(1.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.5, 1.7, -3.8)
    glScalef(1.7, 0.1, 0.15)
    glutSolidCube(1.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0.7, 2.5, -3.8)
    glScalef(0.1, 1.7, 0.15)
    glutSolidCube(1.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(2.3, 2.5, -3.8)
    glScalef(0.1, 1.7, 0.15)
    glutSolidCube(1.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.5, 2.5, -3.8)
    glScalef(0.1, 1.7, 0.15)
    glutSolidCube(1.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.5, 2.5, -3.8)
    glScalef(1.7, 0.1, 0.15)
    glutSolidCube(1.0)
    glPopMatrix()

def draw_bed():
    # Kasur
    glColor3f(0.2, 0.5, 0.8)
    glPushMatrix()
    glScalef(2.0, 0.4, 3.5)
    glutSolidCube(1.0)
    glPopMatrix()
    
    # Bantal
    glColor3f(0.9, 0.9, 0.9)
    glPushMatrix()
    glTranslatef(0.0, 0.3, -1.2)
    glScalef(1.2, 0.2, 0.6)
    glutSolidCube(1.0)
    glPopMatrix()
    
    # Sandaran (Headboard)
    glColor3f(0.4, 0.2, 0.1)
    glPushMatrix()
    glTranslatef(0.0, 0.4, -1.8)
    glScalef(2.2, 1.2, 0.2)
    glutSolidCube(1.0)
    glPopMatrix()

def draw_table():
    # Daun Meja
    glColor3f(0.6, 0.4, 0.2)
    glPushMatrix()
    glScalef(2.0, 0.1, 1.2)
    glutSolidCube(1.0)
    glPopMatrix()

    # Kaki Meja
    glColor3f(0.4, 0.2, 0.1)
    positions = [(0.9, -0.5, 0.5), (-0.9, -0.5, 0.5), 
                 (0.9, -0.5, -0.5), (-0.9, -0.5, -0.5)]
    for pos in positions:
        glPushMatrix()
        glTranslatef(*pos)
        glScalef(0.1, 1.0, 0.1)
        glutSolidCube(1.0)
        glPopMatrix()

def draw_lamp():
    # Batang
    glColor3f(0.5, 0.5, 0.5)
    glPushMatrix()
    glScalef(0.05, 0.5, 0.05)
    glutSolidCube(1.0)
    glPopMatrix()
    
    # Kap
    glColor3f(1.0, 0.9, 0.2)
    glPushMatrix()
    glTranslatef(0, 0.3, 0)
    glRotatef(-90, 1, 0, 0) 
    glutSolidCone(0.2, 0.4, 15, 15)
    glPopMatrix()

def display():
    global angle
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    gluLookAt(0.0, 6.0, 12.0,  0.0, 0.0, 0.0,  0.0, 1.0, 0.0)
    
    glRotatef(angle, 0, 1, 0)

    # ================= ROOT: KAMAR =================
    glPushMatrix()
    
    draw_floor()
    draw_walls()
    draw_window()

    # 1. TEMPAT TIDUR (Mepet sudut kiri belakang)
    glPushMatrix()
    glTranslatef(-2.7, 0.0, -1.9) # <-- Koordinat diubah ke sudut
    draw_bed()
    glPopMatrix()
    
    # 2. MEJA (Mepet tembok belakang, diletakkan tepat di bawah jendela)
    glPushMatrix()
    glTranslatef(1.5, 0.0, -3.2) # <-- Koordinat digeser mundur dan ke x=1.5
    draw_table()
        
    # 3. LAMPU (Otomatis ikut pindah bersama Meja)
    glPushMatrix()
    glTranslatef(0.0, 0.3, 0.0) 
    draw_lamp()
    glPopMatrix() 
        
    glPopMatrix() 

    glPopMatrix() 
    # ===============================================

    glutSwapBuffers()
    angle += 0.01 

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Hierarchical Modeling Kamar - Han")
    init_gl()
    glutDisplayFunc(display)
    glutIdleFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()
  
