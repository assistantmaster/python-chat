import pygame
import random
import time

pygame.init()

width = 1280 
height = 720

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Chat")

font = pygame.font.Font(None,20)
font2 = pygame.font.Font(None,100)
font3 = pygame.font.Font(None,40)

copyright = font.render('© 2025 by assistantmaster', True, (0,0,0))

eingabe = ""
name = ""
messages = [] 

with open("./chat.chat", "w") as f:
    f.write('')

running = False
set_name = True
while set_name:
    screen.fill((233, 233, 228))
    pygame.draw.rect(screen, (150, 150, 150), [0, 620, 1280, 100])
    screen.blit(copyright, (0,700))
    msg = font2.render(eingabe, True, (0, 0, 0))
    screen.blit(msg, (30, 640))

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                eingabe = eingabe[:-1]
            elif event.key == pygame.K_RETURN:
                running = True
                set_name = False
                name = eingabe
                name_render = font3.render(eingabe, True, (0, 0, 0))
                eingabe = ""
            else:
                eingabe += event.unicode
        if event.type == pygame.QUIT:
            running = False
            set_name = False
    pygame.display.flip()

while running:
    screen.fill((233, 233, 228))
    pygame.draw.rect(screen, (150, 150, 150), [0, 620, 1280, 100])
    screen.blit(copyright, (0,700))
    msg = font2.render(eingabe, True, (0, 0, 0))
    screen.blit(msg, (30, 640))
    screen.blit(name_render, (20, 20))

    try:
        with open("./chat.chat", "r") as f:
            lines = [s.strip() for s in f]
            if len(lines) >= 2:
                empfangene_nachricht = [lines[0], lines[1]]
                
                if not messages or messages[-1] != empfangene_nachricht:
                    messages.append(empfangene_nachricht)
    except FileNotFoundError:
        pass

    y_pos = 50
    for m in messages:
        m_absender = m[0]
        m_inhalt = m[1]
        text_render = font3.render(f"{m_absender}: {m_inhalt}", True, (0, 0, 0))
        
        if m_absender == name:
            x_pos = width - text_render.get_width() - 30
        else:
            x_pos = 30
            
        screen.blit(text_render, (x_pos, y_pos))
        y_pos += 45

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                eingabe = eingabe[:-1]
            elif event.key == pygame.K_RETURN:
                if eingabe.strip() != "":
                    with open("./chat.chat", "w") as f:
                        f.write(f'{name}\n{eingabe}')
                    
                    if not messages or messages[-1] != [name, eingabe]:
                        messages.append([name, eingabe])
                    
                    eingabe = ""
            else:
                eingabe += event.unicode
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()

pygame.quit()