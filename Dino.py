import pygame

pygame.init()
screen = pygame.display.set_mode((1600, 600), pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
bg = pygame.image.load('BC.png').convert_alpha()
bg = pygame.transform.scale(bg, (1600, 600))
font = pygame.font.SysFont(None, 48)

jump_sound = pygame.mixer.Sound('jump.wav')
die_sound = pygame.mixer.Sound('die.wav')

#dino and cac
dino = pygame.image.load('dino.png').convert_alpha()
dino = pygame.transform.scale_by(dino, 0.5)
dino_rect = dino.get_rect(bottomright = (1400,370))
dino_mask = pygame.mask.from_surface(dino)
dino_frames = [
   pygame.transform.scale(pygame.image.load('dino1.png').convert_alpha(), dino.get_size()),
   pygame.transform.scale(pygame.image.load('dino2.png').convert_alpha(), dino.get_size())
]
dino_masks = [pygame.mask.from_surface(f) for f in dino_frames]
frame_i = 0

cac = pygame.image.load('cac.png')
cac = pygame.transform.scale_by(cac, 0.7)
cac_rect = cac.get_rect(bottomleft = (1,370))
cac_mask = pygame.mask.from_surface(cac)

#imp var

falling_acc = 0
gravity_acc = 1
jumping = -22
cac_V = 5
score = 0
game_over = False
x = True
keys = pygame.key.get_pressed()

#high score

try:
   with open('highscore.txt', 'r') as f:
      high_score = int(f.read())
except (FileNotFoundError, ValueError):
   high_score = 0

while x:
    restarted = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            x = False
        elif game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            game_over = False
            restarted = True
            score = 0
            cac_V = 5
            falling_acc = 0
            frame_i = 0
            dino_rect.bottomright = (1400, 370)
            cac_rect.bottomleft = (1, 370)

    if not game_over:
      if dino_rect.bottom == 370:
         frame_i = (frame_i + 0.15) % len(dino_frames)
         current_dino = dino_frames[int(frame_i)]
         current_mask = dino_masks[int(frame_i)]
      else:
         current_dino = dino
         current_mask = dino_mask

      #jumping

      keys = pygame.key.get_pressed()
      if keys[pygame.K_SPACE] and dino_rect.bottom == 370:
         falling_acc = jumping
         jump_sound.play()

      #falling

      falling_acc += gravity_acc
      dino_rect.y += falling_acc
      if dino_rect.bottom >= 370:
         dino_rect.bottom = 370
         falling_acc = 0

      #cac move

      cac_rect.x += cac_V
      if cac_rect.left > 1600:
         cac_rect.x = 0
         score += 1
         cac_V += 1
         if score > high_score:
            high_score = score
            with open("highscore.txt", "w") as f:
               f.write(str(high_score))

      #collision
      
      offset = (cac_rect.x - dino_rect.x, cac_rect.y - dino_rect.y)
      if current_mask.overlap(cac_mask, offset = offset):
         game_over = True
         die_sound.play()

    #making sprits

    pygame.draw.rect(screen, (255, 0, 0), cac_rect, 2)
    screen.blit(bg, (0, 0))
    screen.blit(current_dino, dino_rect)
    screen.blit(cac, cac_rect)
    score_text = font.render(f"Score: {score}  Best: {high_score}", True, (40, 40, 40))
    screen.blit(score_text, (20, 20))

    if game_over:
       lossing = font.render('GAME OVER - Press SPACE', True , (200, 0, 0))
       screen.blit(lossing, lossing.get_rect(center= (800, 300)))
    
    clock.tick(60)
    pygame.display.update()
pygame.quit()