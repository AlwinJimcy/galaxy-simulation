import pygame
import math
import random

# --- CONFIGURATION ---
WIDTH, HEIGHT = 800, 800
CX, CY = WIDTH // 2, HEIGHT // 2 # Center
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Galaxy Simulation: MidPoint, DDA & Stars")
clock = pygame.time.Clock()

# --- 1. SETUP BACKGROUND STARS ---
# Generate 200 random stars for the background
background_stars = []
for _ in range(200):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    background_stars.append([x, y])

# --- 2. ALGORITHMS ---

def draw_pixel(x, y, color):
    """Safe pixel drawing (prevents crashing if off-screen)"""
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        screen.set_at((int(x), int(y)), color)

def draw_line_dda(x1, y1, x2, y2, color):
    """DDA Algorithm for Spiral Arms"""
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    
    if steps == 0: return

    x_inc = dx / steps
    y_inc = dy / steps
    
    x, y = x1, y1
    
    for _ in range(int(steps)):
        draw_pixel(x, y, color)
        x += x_inc
        y += y_inc

def draw_circle_midpoint(xc, yc, r, color):
    """Mid-Point Algorithm for Core & Clusters"""
    x = 0
    y = r
    p = 1 - r

    while x <= y:
        # Plot all 8 octants
        points = [
            (xc+x, yc+y), (xc-x, yc+y), (xc+x, yc-y), (xc-x, yc-y),
            (xc+y, yc+x), (xc-y, yc+x), (xc+y, yc-x), (xc-y, yc-x)
        ]
        for px, py in points:
            draw_pixel(px, py, color)
        
        if p < 0:
            p += 2 * x + 3
        else:
            y -= 1
            p += 2 * (x - y) + 5
        x += 1

# --- 3. MAIN LOOP ---
angle_offset = 0.0

running = True
while running:
    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK) # Reset screen

    # A. Draw Background Stars (Static)
    for star in background_stars:
        # Make them twinkle by randomly ignoring some draws
        if random.random() > 0.05: 
            draw_pixel(star[0], star[1], WHITE)

    # B. Draw Galaxy Core (Mid-Point)
    draw_circle_midpoint(CX, CY, 10, WHITE)
    draw_circle_midpoint(CX, CY, 20, YELLOW)
    
    # C. Draw Spiral Arms (DDA + Rotation)
    angle_offset -= 0.02 # Spin speed
    
    num_arms = 3
    for arm in range(num_arms):
        prev_x, prev_y = CX, CY
        
        for i in range(1, 60):
            radius = i * 5
            theta = angle_offset + (arm * 2.09) + (i * 0.1)

            curr_x = CX + radius * math.cos(theta)
            curr_y = CY + radius * math.sin(theta)

            # Draw the main arm "spine"
            draw_line_dda(prev_x, prev_y, curr_x, curr_y, CYAN)
            
            # OPTIONAL: Add "Dust/Stars" around the arm
            # This plots random points near the arm to make it look thick
            if i > 10 and i % 2 == 0:
                offset_x = random.randint(-5, 5)
                offset_y = random.randint(-5, 5)
                draw_pixel(curr_x + offset_x, curr_y + offset_y, CYAN)

            prev_x, prev_y = curr_x, curr_y

    # D. Draw Orbiting Star Clusters (Big dots)
    for i in range(3):
        dist = 120 + (i * 50)
        cluster_angle = -angle_offset * (0.9 + i * 0.2)
        
        cluster_x = CX + dist * math.cos(cluster_angle)
        cluster_y = CY + dist * math.sin(cluster_angle)
        
        draw_circle_midpoint(int(cluster_x), int(cluster_y), 3, WHITE)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()