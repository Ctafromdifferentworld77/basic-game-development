import pygame, random

pygame.init()
w, h = 500, 500
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("Dodge the Blocks")

player = pygame.Rect(230, 450, 40, 40)
player_color = (0, 255, 0)
speed = 5

falling_blocks = []
block_size = 40
block_speed = 5
score = 0
font = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()
running = True

while running:
    screen.fill((0, 0, 0))
    
    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= speed
    if keys[pygame.K_RIGHT] and player.right < w:
        player.x += speed

    # Add new falling blocks
    if random.randint(1, 20) == 1:
        x = random.randint(0, w - block_size)
        falling_blocks.append(pygame.Rect(x, 0, block_size, block_size))
    
    # Move blocks
    for block in falling_blocks[:]:
        block.y += block_speed
        if block.y > h:
            falling_blocks.remove(block)
            score += 1
        if block.colliderect(player):
            running = False  # Game over

    # Draw everything
    pygame.draw.rect(screen, player_color, player)
    for block in falling_blocks:
        pygame.draw.rect(screen, (255, 0, 0), block)

    # Show score
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
print("Game Over! Your score:", score)
