import pygame
import sys
import random
import math

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cannon Defense - WWI/WWII")

# Colors
SKY_BLUE = (135, 206, 235)
GREEN = (34, 139, 34)
CANNON_METAL = (105, 105, 105)
CANNON_WHEEL = (80, 80, 80)
BULLET_COLOR = (255, 215, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
WOOD = (160, 120, 80)
AIRPLANE_BROWN = (165, 42, 42)
AIRPLANE_GRAY = (128, 128, 128)
CLOUD_WHITE = (250, 250, 250)

# Game variables
score = 0
lives = 3
game_over = False
font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont(None, 28)

class Cannon:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT - 50
        self.angle = -math.pi/2  # Pointing straight up
        self.barrel_length = 50
        self.barrel_width = 8
        self.base_radius = 25
        
    def draw(self, surface):
        # Draw cannon wheels (WWII anti-aircraft gun style)
        pygame.draw.circle(surface, CANNON_WHEEL, (self.x - 20, self.y + 15), 12)
        pygame.draw.circle(surface, CANNON_WHEEL, (self.x + 20, self.y + 15), 12)
        pygame.draw.circle(surface, BLACK, (self.x - 20, self.y + 15), 12, 2)
        pygame.draw.circle(surface, BLACK, (self.x + 20, self.y + 15), 12, 2)
        
        # Draw wheel spokes
        for i in range(4):
            angle = i * math.pi/2
            end_x1 = self.x - 20 + math.cos(angle) * 10
            end_y1 = self.y + 15 + math.sin(angle) * 10
            end_x2 = self.x + 20 + math.cos(angle) * 10
            end_y2 = self.y + 15 + math.sin(angle) * 10
            pygame.draw.line(surface, BLACK, (self.x - 20, self.y + 15), (end_x1, end_y1), 2)
            pygame.draw.line(surface, BLACK, (self.x + 20, self.y + 15), (end_x2, end_y2), 2)
        
        # Draw cannon base/platform
        pygame.draw.rect(surface, WOOD, (self.x - 30, self.y - 5, 60, 15))
        pygame.draw.rect(surface, BLACK, (self.x - 30, self.y - 5, 60, 15), 2)
        
        # Draw elevation mechanism
        pygame.draw.circle(surface, CANNON_METAL, (self.x, self.y), 15)
        pygame.draw.circle(surface, BLACK, (self.x, self.y), 15, 2)
        
        # Draw cannon barrel (pointing in the current angle)
        end_x = self.x + math.cos(self.angle) * self.barrel_length
        end_y = self.y + math.sin(self.angle) * self.barrel_length
        pygame.draw.line(surface, CANNON_METAL, (self.x, self.y), (end_x, end_y), self.barrel_width)
        pygame.draw.line(surface, BLACK, (self.x, self.y), (end_x, end_y), self.barrel_width + 2)
        
        # Draw muzzle
        muzzle_x = end_x + math.cos(self.angle) * 5
        muzzle_y = end_y + math.sin(self.angle) * 5
        pygame.draw.circle(surface, CANNON_METAL, (int(muzzle_x), int(muzzle_y)), 6)
        pygame.draw.circle(surface, BLACK, (int(muzzle_x), int(muzzle_y)), 6, 1)

class Bullet:
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.speed = 10
        self.radius = 3
        self.dx = math.cos(angle) * self.speed
        self.dy = math.sin(angle) * self.speed
        self.active = True
        
    def update(self):
        self.x += self.dx
        self.y += self.dy
        
        # Deactivate if out of screen
        if self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT:
            self.active = False
            
    def draw(self, surface):
        pygame.draw.circle(surface, BULLET_COLOR, (int(self.x), int(self.y)), self.radius)
        # Trail effect
        trail_x = self.x - self.dx * 0.3
        trail_y = self.y - self.dy * 0.3
        pygame.draw.line(surface, (255, 165, 0), (trail_x, trail_y), (self.x, self.y), 2)

class Airplane:
    def __init__(self):
        self.size = random.randint(50, 80)
        self.speed = random.uniform(1.0, 2.5)
        self.direction = random.choice([1, -1])  # 1 for left to right, -1 for right to left
        
        if self.direction == 1:  # Left to right (WWI biplane)
            self.x = -self.size
            self.y = random.randint(80, HEIGHT // 2)
        else:  # Right to left (WWI biplane)
            self.x = WIDTH + self.size
            self.y = random.randint(80, HEIGHT // 2)
            
        self.active = True
        self.wobble = 0
        self.wobble_speed = random.uniform(0.05, 0.1)
        
    def update(self):
        self.x += self.speed * self.direction
        self.wobble += self.wobble_speed
        
        # Deactivate if completely off screen on the opposite side
        if self.direction == 1 and self.x > WIDTH + self.size:
            self.active = False
        elif self.direction == -1 and self.x < -self.size:
            self.active = False
            
    def draw(self, surface):
        # WWI Biplane design
        wobble_offset = math.sin(self.wobble) * 3
        
        # Main body
        body_x = self.x
        body_y = self.y + wobble_offset
        
        # Draw biplane wings (two sets)
        wing_width = self.size * 0.8
        wing_height = 8
        
        # Top wing
        pygame.draw.rect(surface, AIRPLANE_BROWN, 
                        (body_x - wing_width//2, body_y - 25, wing_width, wing_height))
        pygame.draw.rect(surface, BLACK, 
                        (body_x - wing_width//2, body_y - 25, wing_width, wing_height), 1)
        
        # Bottom wing
        pygame.draw.rect(surface, AIRPLANE_BROWN, 
                        (body_x - wing_width//2, body_y + 10, wing_width, wing_height))
        pygame.draw.rect(surface, BLACK, 
                        (body_x - wing_width//2, body_y + 10, wing_width, wing_height), 1)
        
        # Connect wings with struts
        strut_x1 = body_x - wing_width//3
        strut_x2 = body_x + wing_width//3
        pygame.draw.line(surface, BLACK, (strut_x1, body_y - 25), (strut_x1, body_y + 18), 2)
        pygame.draw.line(surface, BLACK, (strut_x2, body_y - 25), (strut_x2, body_y + 18), 2)
        
        # Fuselage
        pygame.draw.rect(surface, AIRPLANE_GRAY, (body_x - 10, body_y - 10, 20, 25))
        pygame.draw.rect(surface, BLACK, (body_x - 10, body_y - 10, 20, 25), 1)
        
        # Tail section
        tail_x = body_x + 10 if self.direction == 1 else body_x - 10
        pygame.draw.polygon(surface, AIRPLANE_GRAY, [
            (tail_x, body_y - 5),
            (tail_x + 15 * self.direction, body_y - 15),
            (tail_x, body_y + 5)
        ])
        pygame.draw.polygon(surface, BLACK, [
            (tail_x, body_y - 5),
            (tail_x + 15 * self.direction, body_y - 15),
            (tail_x, body_y + 5)
        ], 1)
        
        # Propeller
        prop_x = body_x - 15 if self.direction == 1 else body_x + 15
        pygame.draw.circle(surface, AIRPLANE_GRAY, (prop_x, body_y), 6)
        pygame.draw.line(surface, BLACK, (prop_x - 8, body_y), (prop_x + 8, body_y), 2)
        pygame.draw.line(surface, BLACK, (prop_x, body_y - 8), (prop_x, body_y + 8), 2)
        
        # Cockpit
        cockpit_x = body_x
        pygame.draw.circle(surface, (173, 216, 230), (cockpit_x, body_y - 2), 7)
        pygame.draw.circle(surface, BLACK, (cockpit_x, body_y - 2), 7, 1)

def draw_clouds(surface, clouds):
    for cloud in clouds:
        x, y, size = cloud
        pygame.draw.circle(surface, CLOUD_WHITE, (x, y), size)
        pygame.draw.circle(surface, CLOUD_WHITE, (x + size, y), size)
        pygame.draw.circle(surface, CLOUD_WHITE, (x - size, y), size)
        pygame.draw.circle(surface, CLOUD_WHITE, (x, y - size//2), size//1.5)
        pygame.draw.circle(surface, CLOUD_WHITE, (x, y + size//2), size//1.5)

def reset_game():
    global score, lives, game_over, cannon, bullets, airplanes, clouds
    score = 0
    lives = 3
    game_over = False
    cannon = Cannon()
    bullets = []
    airplanes = []
    # Generate initial clouds
    clouds = []
    for _ in range(5):
        x = random.randint(0, WIDTH)
        y = random.randint(30, 200)
        size = random.randint(20, 40)
        clouds.append((x, y, size))

# Initialize game
cannon = Cannon()
bullets = []
airplanes = []
clouds = []
reset_game()

# Game clock
clock = pygame.time.Clock()
airplane_spawn_timer = 0
spawn_delay = 2000  # milliseconds

# Main game loop
running = True
while running:
    current_time = pygame.time.get_ticks()
    
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over:
                reset_game()
            elif event.key == pygame.K_SPACE and not game_over:
                # Shoot bullet from the end of the barrel
                bullet_x = cannon.x + math.cos(cannon.angle) * cannon.barrel_length
                bullet_y = cannon.y + math.sin(cannon.angle) * cannon.barrel_length
                bullets.append(Bullet(bullet_x, bullet_y, cannon.angle))
    
    if not game_over:
        # Move cannon with mouse
        mouse_x, mouse_y = pygame.mouse.get_pos()
        # Calculate angle to mouse position
        dx = mouse_x - cannon.x
        dy = mouse_y - cannon.y
        cannon.angle = math.atan2(dy, dx)
        # Limit angle to prevent shooting downward (between -pi and -0.2)
        if cannon.angle > -0.2:  # Don't allow shooting too close to horizontal
            cannon.angle = -0.2
        if cannon.angle < -math.pi + 0.2:  # Don't allow shooting backward
            cannon.angle = -math.pi + 0.2
        
        # Spawn airplanes
        if current_time - airplane_spawn_timer > spawn_delay:
            airplanes.append(Airplane())
            airplane_spawn_timer = current_time
            # Gradually decrease spawn delay as score increases
            spawn_delay = max(800, 2000 - score * 30)
        
        # Update bullets
        for bullet in bullets[:]:
            bullet.update()
            if not bullet.active:
                bullets.remove(bullet)
        
        # Update airplanes
        for plane in airplanes[:]:
            plane.update()
            if not plane.active:
                airplanes.remove(plane)
                lives -= 1
                if lives <= 0:
                    game_over = True
        
        # Check collisions
        for bullet in bullets[:]:
            for plane in airplanes[:]:
                # Simple distance-based collision
                distance = math.sqrt((bullet.x - plane.x)**2 + (bullet.y - plane.y)**2)
                if distance < plane.size * 0.4 + bullet.radius:
                    bullet.active = False
                    plane.active = False
                    if bullet in bullets:
                        bullets.remove(bullet)
                    if plane in airplanes:
                        airplanes.remove(plane)
                    score += 1
    
    # Drawing
    # Draw sky
    screen.fill(SKY_BLUE)
    
    # Draw clouds
    draw_clouds(screen, clouds)
    
    # Draw ground
    pygame.draw.rect(screen, GREEN, (0, HEIGHT - 40, WIDTH, 40))
    
    # Draw distant hills for background
    for i in range(0, WIDTH, 100):
        pygame.draw.arc(screen, (50, 100, 50), (i-50, HEIGHT-100, 100, 80), 0, math.pi, 30)
    
    # Draw game objects
    for plane in airplanes:
        plane.draw(screen)
    
    for bullet in bullets:
        bullet.draw(screen)
    
    cannon.draw(screen)
    
    # Draw UI
    score_text = font.render(f"Score: {score}", True, BLACK)
    lives_text = font.render(f"Lives: {lives}", True, BLACK)
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (WIDTH - 120, 10))
    
    # Draw instructions
    if not game_over:
        instr_text = small_font.render("Aim with mouse, SPACE to shoot", True, BLACK)
        screen.blit(instr_text, (WIDTH//2 - instr_text.get_width()//2, HEIGHT - 30))
    
    # Draw game over screen
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        game_over_text = font.render("MISSION FAILED", True, RED)
        final_score_text = font.render(f"Final Score: {score}", True, WHITE)
        restart_text = small_font.render("Press any key to restart", True, WHITE)
        
        screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 60))
        screen.blit(final_score_text, (WIDTH//2 - final_score_text.get_width()//2, HEIGHT//2))
        screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 60))
    
    # Update display
    pygame.display.flip()
    
    # Cap the frame rate
    clock.tick(60)

pygame.quit()
sys.exit()
