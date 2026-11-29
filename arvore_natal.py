import math as m
import random as r
import time
import turtle as t


s = t.Screen()
s.setup(900, 750)
s.bgcolor("#050814")
s.title("Árvore de Natal Iluminada")
s.colormode(1)

t.tracer(0)
t.hideturtle()
t.speed(0)


def desenhar_estrela_brilhante(x, y):
   
    t.pencolor((1.0, 0.88, 0.25))
    for ang in range(0, 360, 30):
        rad = m.radians(ang)
        t.penup()
        t.goto(x + m.cos(rad) * 16, y + m.sin(rad) * 16)
        t.pendown()
        t.pensize(2)
        t.goto(x + m.cos(rad) * 34, y + m.sin(rad) * 34)

    raio_ext = 26
    raio_int = 11
    t.penup()
    t.pencolor((1.0, 0.95, 0.45))
    t.fillcolor((1.0, 0.85, 0.15))
    t.pensize(2)

    for i in range(11):
        ang = m.radians(-90 + i * 36)
        r_atual = raio_ext if i % 2 == 0 else raio_int
        px = x + r_atual * m.cos(ang)
        py = y + r_atual * m.sin(ang)
        if i == 0:
            t.goto(px, py)
            t.pendown()
            t.begin_fill()
        else:
            t.goto(px, py)
    t.end_fill()
    t.penup()


def desenhar_presente(x, y, largura, altura, cor_caixa, cor_fita):
    # Caixa
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.pencolor(cor_caixa)
    t.fillcolor(cor_caixa)
    t.begin_fill()
    for _ in range(2):
        t.forward(largura)
        t.left(90)
        t.forward(altura)
        t.left(90)
    t.end_fill()

    
    t.penup()
    t.goto(x + largura * 0.42, y)
    t.pendown()
    t.pencolor(cor_fita)
    t.fillcolor(cor_fita)
    t.begin_fill()
    for _ in range(2):
        t.forward(largura * 0.16)
        t.left(90)
        t.forward(altura)
        t.left(90)
    t.end_fill()

   
    t.penup()
    t.goto(x, y + altura * 0.42)
    t.pendown()
    t.begin_fill()
    for _ in range(2):
        t.forward(largura)
        t.left(90)
        t.forward(altura * 0.16)
        t.left(90)
    t.end_fill()


def desenhar_luz(x, y, cor):
   
    halo = (cor[0] * 0.35, cor[1] * 0.35, cor[2] * 0.35)
    t.penup()
    t.goto(x, y)
    t.dot(14, halo)
    # Núcleo brilhante
    t.dot(6, cor)
    t.dot(2.5, (1.0, 1.0, 1.0))



for _ in range(110):
    sx = r.randint(-435, 435)
    sy = r.randint(-330, 355)
    brilho = r.uniform(0.45, 1.0)
    t.penup()
    t.goto(sx, sy)
    t.dot(r.uniform(1.8, 4.2), (brilho, brilho, brilho * 0.9))

t.penup()
t.goto(0, -252)
t.dot(340, (0.04, 0.07, 0.15))

t.penup()
t.goto(-24, -255)
t.pencolor((0.30, 0.15, 0.06))
t.fillcolor((0.30, 0.15, 0.06))
t.begin_fill()
for _ in range(2):
    t.forward(48)
    t.left(90)
    t.forward(45)
    t.left(90)
t.end_fill()

luzes_cores = [
    (1.0, 0.22, 0.22),  # vermelho
    (1.0, 0.85, 0.15),  # dourado
    (0.25, 0.78, 1.0),  # azul
    (0.25, 1.0, 0.45),  # verde claro
    (1.0, 0.40, 0.80),  # rosa
]

posicoes_luzes = []
total_linhas = 48

for linha in range(total_linhas):
    progresso = linha / (total_linhas - 1)
    y_base = -215 + progresso * 435
    largura_max = 250 * (1 - progresso * 0.88)

    qtd_ramos = int(38 + (1 - progresso) * 75)
    for _ in range(qtd_ramos):
        rx = r.uniform(-largura_max, largura_max)
        ry = y_base - abs(rx) * 0.16 + r.uniform(-10, 10)

        angulo = r.uniform(-155, -25)
        comprimento = r.uniform(10, 22)

        fator_borda = abs(rx) / max(1, largura_max)
        verde_r = 0.02 + fator_borda * 0.10 + r.uniform(0, 0.04)
        verde_g = 0.22 + fator_borda * 0.38 + r.uniform(0, 0.12)
        verde_b = 0.04 + fator_borda * 0.10 + r.uniform(0, 0.04)

        t.penup()
        t.goto(rx, ry)
        t.setheading(angulo)
        t.pencolor((verde_r, verde_g, verde_b))
        t.pensize(r.uniform(1.5, 3.0))
        t.pendown()
        t.forward(comprimento)

        if r.random() < 0.065:
            posicoes_luzes.append((rx, ry, r.choice(luzes_cores)))

    if linha % 3 == 0:
        t.update()
        time.sleep(0.015)


for faixa in range(4):
    y_inicio = -155 + faixa * 92
    largura_faixa = 215 * (1 - faixa * 0.20)
    passos = 36
    for p in range(passos):
        f = p / passos
        gx = -largura_faixa + (2 * largura_faixa) * f
        gy = y_inicio + f * 36 - m.sin(f * m.pi) * 18
        t.penup()
        t.goto(gx, gy)
        t.dot(7, (0.85, 0.12, 0.18))
        t.dot(3, (1.0, 0.45, 0.45))


r.shuffle(posicoes_luzes)
for idx, (lx, ly, cor) in enumerate(posicoes_luzes):
    desenhar_luz(lx, ly, cor)
    if idx % 8 == 0:
        t.update()
        time.sleep(0.01)


desenhar_estrela_brilhante(0, 238)


desenhar_presente(-195, -255, 55, 42, (0.45, 0.20, 0.65), (1.0, 0.82, 0.15))
desenhar_presente(-125, -262, 46, 35, (0.15, 0.55, 0.35), (0.95, 0.20, 0.25))
desenhar_presente(45, -260, 50, 38, (0.15, 0.42, 0.82), (1.0, 0.82, 0.15))
desenhar_presente(120, -255, 62, 48, (0.82, 0.16, 0.22), (1.0, 0.85, 0.20))


texto = "FELIZ NATAL"
raio_arco = 315
centro_x = 0
centro_y = 20
angulo_inicial = 132
angulo_final = 48

for idx, letra in enumerate(texto):
    if letra == " ":
        continue

    progresso = idx / max(1, len(texto) - 1)
    ang_graus = angulo_inicial - progresso * (angulo_inicial - angulo_final)
    ang_rad = m.radians(ang_graus)

    lx = centro_x + raio_arco * m.cos(ang_rad)
    ly = centro_y + raio_arco * m.sin(ang_rad)

    t.penup()
    t.goto(lx, ly)
    t.pencolor((1.0, 0.90, 0.35))
    t.write(letra, align="center", font=("Georgia", 22, "bold"))

t.update()

while True:
    for _ in range(18):
        lx, ly, cor = r.choice(posicoes_luzes)
        desenhar_luz(lx, ly, r.choice(luzes_cores))
    t.update()
    time.sleep(0.25)


