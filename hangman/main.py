import pygame
import sys
import import_text

#Always intiate pygame7
#def app_design():
word_to_guess = []
underscore = []
penalties = 0
trash_letter = []
scores = []
attempt =  0
best_score = float("+inf")



def random_word_to_list(word):
    for char in word:
        word_to_guess.append(char)
def underscore_append(s):
    len_of_s = len(s)
    underscored_word = "_" * len_of_s
    for u in underscored_word:
        underscore.append(u)

word = import_text.import_text()
random_word_to_list(word)    
underscore_append(word)

#underscore_draw = print_underscore_lib(underscore)


pygame.init()

letter_a = "A"
letter_b = "B"
letter_c = "C"
letter_d = "D"
letter_e = "E"
letter_f = "F"
letter_g = "G"
letter_h = "H"
letter_i = "I"
letter_j = "J"
letter_k = "K"
letter_l = "L"
letter_m = "M"
letter_n = "N"
letter_o = "O"
letter_p = "P"
letter_q = "Q"
letter_r = "R"
letter_s = "S"
letter_t = "T"
letter_u = "U"
letter_v = "V"
letter_w = "W"
letter_x = "X"
letter_y = "Y"
letter_z = "Z"

intro_sentence = "Wanna get hanged? hehe"

picture = pygame.image.load("neon.jpg")
background = pygame.transform.scale(picture, (900, 600))
(width, height) = (900, 600)
screen = pygame.display.set_mode((width, height))
font = pygame.font.Font(None, 60)
mouse_pressed = pygame.mouse.get_pressed()

button_L = pygame.Rect(700, 400, 50, 50)
button_K = pygame.Rect(640, 400, 50, 50)
button_J = pygame.Rect(580, 400, 50, 50)
button_I = pygame.Rect(520, 400, 50, 50)
button_H = pygame.Rect(460, 400, 50, 50)
button_G = pygame.Rect(400, 400, 50, 50)
button_F = pygame.Rect(340, 400, 50, 50)
button_E = pygame.Rect(280, 400, 50, 50)
button_D = pygame.Rect(220, 400, 50, 50)
button_C = pygame.Rect(160, 400, 50, 50)
button_B = pygame.Rect(100, 400, 50, 50)
button_A = pygame.Rect(40, 400, 50, 50)

    # New row (shift Y down by 60)
button_X = pygame.Rect(700, 460, 50, 50)
button_W = pygame.Rect(640, 460, 50, 50)
button_V = pygame.Rect(580, 460, 50, 50)
button_U = pygame.Rect(520, 460, 50, 50)
button_T = pygame.Rect(460, 460, 50, 50)
button_S = pygame.Rect(400, 460, 50, 50)
button_R = pygame.Rect(340, 460, 50, 50)
button_Q = pygame.Rect(280, 460, 50, 50)
button_P= pygame.Rect(220, 460, 50, 50)
button_O = pygame.Rect(160, 460, 50, 50)
button_N = pygame.Rect(100, 460, 50, 50)
button_M = pygame.Rect(40, 460, 50, 50)

    # Third row for Y and Z
button_Z = pygame.Rect(400, 520, 50, 50)
button_Y = pygame.Rect(340, 520, 50, 50)

button_list = [button_A, button_B, button_C, button_D, button_E, button_F, button_G, button_H, button_I, button_J, button_K,
               button_L, button_M, button_N, button_O, button_P, button_Q, button_R, button_S, button_T, button_U, button_V,
               button_W, button_X, button_Y, button_Z,
                ]

center_x = width // 2

center_y = height //2

button_clicked = []

while True:

    for event in pygame.event.get(): # This loop is use to keep pygame responsive
        screen.blit(background, (0, 0))

        introduction = font.render(intro_sentence, True, (255,255,255))
        screen.blit(introduction, (50,50))


        x_start = 400   # starting X position
        y_pos = 200    # Y position (fixed)
        spacing = 40    # distance between underscores
        for i, u in enumerate(underscore):
            under_score_blit = font.render(u, True, (255, 255, 255))
            screen.blit(under_score_blit, (x_start + i * spacing, y_pos))

        but_A = pygame.draw.rect(screen, (0, 128, 255), button_A)
        A_letter = font.render(letter_a, True, (255,255,255))
        screen.blit(A_letter, (but_A))
        

        but_B = pygame.draw.rect(screen, (0, 128, 255), button_B)
        B_letter = font.render(letter_b, True, (255,255,255))
        screen.blit(B_letter, (but_B))

        but_C = pygame.draw.rect(screen, (0, 128, 255), button_C)
        C_letter = font.render(letter_c, True, (255,255,255))
        screen.blit(C_letter, (but_C))

        but_D = pygame.draw.rect(screen, (0, 128, 255), button_D)
        D_letter = font.render(letter_d, True, (255,255,255))
        screen.blit(D_letter, (but_D))

        but_E = pygame.draw.rect(screen, (0, 128, 255), button_E)
        E_letter = font.render(letter_e, True, (255,255,255))
        screen.blit(E_letter, (but_E))

        but_F = pygame.draw.rect(screen, (0, 128, 255), button_F)
        F_letter = font.render(letter_f, True, (255,255,255))
        screen.blit(F_letter, (but_F))

        but_G = pygame.draw.rect(screen, (0, 128, 255), button_G)
        G_letter = font.render(letter_g, True, (255,255,255))
        screen.blit(G_letter, (but_G))

        but_H = pygame.draw.rect(screen, (0, 128, 255), button_H)
        H_letter = font.render(letter_h, True, (255,255,255))
        screen.blit(H_letter, (but_H))

        but_I = pygame.draw.rect(screen, (0, 128, 255), button_I)
        I_letter = font.render(letter_i, True, (255,255,255))
        screen.blit(I_letter, (but_I))

        but_J = pygame.draw.rect(screen, (0, 128, 255), button_J)
        J_letter = font.render(letter_j, True, (255,255,255))
        screen.blit(J_letter, (but_J))

        but_K = pygame.draw.rect(screen, (0, 128, 255), button_K)
        K_letter = font.render(letter_k, True, (255,255,255))
        screen.blit(K_letter, (but_K))

        but_L = pygame.draw.rect(screen, (0, 128, 255), button_L)
        L_letter = font.render(letter_l, True, (255,255,255))
        screen.blit(L_letter, (but_L))

        but_M = pygame.draw.rect(screen, (0, 128, 255), button_M)
        M_letter = font.render(letter_m, True, (255,255,255))
        screen.blit(M_letter, (but_M))

        but_N = pygame.draw.rect(screen, (0, 128, 255), button_N)
        N_letter = font.render(letter_n, True, (255,255,255))
        screen.blit(N_letter, (but_N))

        but_O = pygame.draw.rect(screen, (0, 128, 255), button_O)
        O_letter = font.render(letter_o, True, (255,255,255))
        screen.blit(O_letter, (but_O))

        but_P = pygame.draw.rect(screen, (0, 128, 255), button_P)
        P_letter = font.render(letter_p, True, (255,255,255))
        screen.blit(P_letter, (but_P))

        but_Q = pygame.draw.rect(screen, (0, 128, 255), button_Q)
        Q_letter = font.render(letter_q, True, (255,255,255))
        screen.blit(Q_letter, (but_Q))

        but_R = pygame.draw.rect(screen, (0, 128, 255), button_R)
        R_letter = font.render(letter_r, True, (255,255,255))
        screen.blit(R_letter, (but_R))

        but_S = pygame.draw.rect(screen, (0, 128, 255), button_S)
        S_letter = font.render(letter_s, True, (255,255,255))
        screen.blit(S_letter, (but_S))

        but_T = pygame.draw.rect(screen, (0, 128, 255), button_T)
        T_letter = font.render(letter_t, True, (255,255,255))
        screen.blit(T_letter, (but_T))

        but_U = pygame.draw.rect(screen, (0, 128, 255), button_U)
        U_letter = font.render(letter_u, True, (255,255,255))
        screen.blit(U_letter, (but_U))

        but_V = pygame.draw.rect(screen, (0, 128, 255), button_V)
        V_letter = font.render(letter_v, True, (255,255,255))
        screen.blit(V_letter, (but_V))

        but_W = pygame.draw.rect(screen, (0, 128, 255), button_W)
        W_letter = font.render(letter_w, True, (255,255,255))
        screen.blit(W_letter, (but_W))

        but_X = pygame.draw.rect(screen, (0, 128, 255), button_X)
        X_letter = font.render(letter_x, True, (255,255,255))
        screen.blit(X_letter, (but_X))

        but_Y = pygame.draw.rect(screen, (0, 128, 255), button_Y)
        Y_letter = font.render(letter_y, True, (255,255,255))
        screen.blit(Y_letter, (but_Y))

        but_Z = pygame.draw.rect(screen, (0, 128, 255), button_Z)
        Z_letter = font.render(letter_z, True, (255,255,255))
        screen.blit(Z_letter, (but_Z))

        letter_list = [A_letter, B_letter, C_letter, D_letter, E_letter, F_letter, G_letter, H_letter, I_letter,
                       J_letter, K_letter, L_letter, M_letter, N_letter, O_letter, P_letter, Q_letter, R_letter,
                       S_letter, T_letter, U_letter, V_letter, W_letter, X_letter, Y_letter, Z_letter
                       ]
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in range(len(button_list)):
                if button_list[button].collidepoint(event.pos):
                    pygame.draw.rect(screen, (0, 0, 0), button_list[button])
                    for letter in range(len(letter_list)):
                        if letter == button:
                            button_clicked.append(letter_list[letter])
        for clicked_letter in button_clicked:
            screen.blit(clicked_letter, (250, 250))
            pygame.display.update()
                        

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        

        #elif event.type == pygame.KEYDOWN:
         #   key_on_screen += event.unicode

   #     font = pygame.font.Font(but_A, 60)
       # A = font.render(letter_a, True, (255,255,255))
        #screen.blit(A, (100,100))
    #screen.blit(txt, (100,100))
    #pygame.display.update()

    #hanged_man.hanged_man(screen, center_x, center_y)

    pygame.display.flip()
    #pygame.event.get()   



    #mouse_pressed = pygame.mouse.get_pressed()
    ##if mouse_pressed[1]:  # Left mouse button clicked
       # pygame.quit()
        #sys.exit()
    