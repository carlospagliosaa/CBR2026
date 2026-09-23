#from pybricks.pupdevices import Motor
#from pybricks.parameters import Port


#front_right_motor = Motor(Port.E)
#front_left_motor = Motor(Port.D)
#back_right_motor = Motor(Port.C)
#back_left_motor = Motor(Port.F)

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port

hub = PrimeHub()

motor_A = Motor(Port.E)
motor_B = Motor(Port.D)
motor_C = Motor(Port.C)
motor_D = Motor(Port.F)


# Velocidade padrão
VELOCIDADE = 50
math =
# Tamanho da roda
DIAMETRO_RODA = 5.6
CIRCUNFERENCIA = math.pi * DIAMETRO_RODA


# Converte centímetros para graus
def cm_para_graus(distancia_cm):
    rotacoes = distancia_cm / CIRCUNFERENCIA
    return rotacoes * 360


# Para todos os motores
def parar():
    frente_esquerda.stop()
    frente_direita.stop()
    tras_esquerda.stop()
    tras_direita.stop()


# ANDAR PARA FRENTE
def mover_frente(distancia_cm):
    graus = cm_para_graus(distancia_cm)

    frente_esquerda.run_for_degrees(graus, VELOCIDADE)
    frente_direita.run_for_degrees(graus, VELOCIDADE)
    tras_esquerda.run_for_degrees(graus, VELOCIDADE)
    tras_direita.run_for_degrees(graus, VELOCIDADE)


# ANDAR PARA TRÁS
def mover_tras(distancia_cm):
    graus = cm_para_graus(distancia_cm)

    frente_esquerda.run_for_degrees(-graus, VELOCIDADE)
    frente_direita.run_for_degrees(-graus, VELOCIDADE)
    tras_esquerda.run_for_degrees(-graus, VELOCIDADE)
    tras_direita.run_for_degrees(-graus, VELOCIDADE)


# ANDAR PARA A DIREITA
def mover_direita(distancia_cm):
    graus = cm_para_graus(distancia_cm)

    frente_esquerda.run_for_degrees(graus, VELOCIDADE)
    frente_direita.run_for_degrees(-graus, VELOCIDADE)
    tras_esquerda.run_for_degrees(-graus, VELOCIDADE)
    tras_direita.run_for_degrees(graus, VELOCIDADE)


# ANDAR PARA A ESQUERDA
def mover_esquerda(distancia_cm):
    graus = cm_para_graus(distancia_cm)

    frente_esquerda.run_for_degrees(-graus, VELOCIDADE)
    frente_direita.run_for_degrees(graus, VELOCIDADE)
    tras_esquerda.run_for_degrees(graus, VELOCIDADE)
    tras_direita.run_for_degrees(-graus, VELOCIDADE)


# GIRAR PARA A DIREITA
def girar_direita(graus):
    frente_esquerda.run_for_degrees(graus, VELOCIDADE)
    frente_direita.run_for_degrees(-graus, VELOCIDADE)
    tras_esquerda.run_for_degrees(graus, VELOCIDADE)
    tras_direita.run_for_degrees(-graus, VELOCIDADE)


# GIRAR PARA A ESQUERDA
def girar_esquerda(graus):
    frente_esquerda.run_for_degrees(-graus, VELOCIDADE)
    frente_direita.run_for_degrees(graus, VELOCIDADE)
    tras_esquerda.run_for_degrees(-graus, VELOCIDADE)
    tras_direita.run_for_degrees(graus, VELOCIDADE)


# TESTE
try:
    mover_frente(30)

except Exception as e:
    print("Erro:", e)

finally:
    parar()

