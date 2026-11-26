'''------- Braço Robótico -------'''
from commands import robot
import os
import time
from dotenv import load_dotenv
load_dotenv()

'''----------- RoboDK -----------'''
from robodk.robolink import *
from robodk.robomath import *
RDK = Robolink()  

'''------- Parametrização -------'''
roboDK = RDK.Item('Mitsubishi RV-2F')
host = os.getenv("IP")
port = os.getenv("PORT")
robo = robot()
robo.connect_to_robot(host, int(port))
robo.start_control() #Inicia o controle
robo.set_speed(200)
robo.servo_on()
time.sleep(2)

def update_roboDK_position():
    angle = robot.get_angle(robo)  
    angles = [float(i) for i in angle]
    roboDK.setJoints(angles)

def update_robot_position():
    simulador = roboDK.Pose()
    simulador_str = str(simulador)
    splited = simulador_str.split(",")
    splited = splited[:6]

    splited[0] = splited[0].split("(")[1]
    splited[-1] = splited[-1].split(")")[0]
    splited[2] = float(splited[2])
    splited[2] = splited[2] + 200
    splited[2] = str(splited[2])
    splited = ','.join(splited)

    robo.movimentmov(splited)

try:
    while True:
        update_roboDK_position()
        # update_robot_position()
        
except KeyboardInterrupt:
    robo.end_control()
