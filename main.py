import socket
import time
import random
import json

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))
client_id = 793
client.send((str(client_id) + "\n").encode("utf-8"))  # note newline

while True:

    number_x = random.randint(0, 1024)
    number_y = random.randint(0, 1024)
    number_z = random.randint(0, 1024)

    ultrasonic_l = random.randint(0, 255)
    ultrasonic_m = random.randint(0, 255)
    ultrasonic_r = random.randint(0, 255)

    motor_speed = random.randint(0, 10)

    imu_accel_x = random.randint(-32768, 32767)
    imu_accel_y = random.randint(-32768, 32767)
    imu_accel_z = random.randint(-32768, 32767)

    imu_gyro_x = random.randint(0,100)
    imu_gyro_y = random.randint(0,10);
    imu_gyro_z = random.randint(0,10)
 
    imu_derived_pitch = random.randint(-90,90)
    imu_derived_roll = random.randint(-90,90)

    data = {
        "id" : client_id,
        "status" : "active",
        "control-mode" : "manual",
        "ultrasonic" : {
            "l" : ultrasonic_l,
            "m" : ultrasonic_m,
            "r" : ultrasonic_r,
        },
        "motor" : {
            "status" : 1,   # 1 = Running 0 = Stop
            "speed" : motor_speed,
        },
        "imu" : {
            "accel" : {
                "ax" : imu_accel_x,
                "ay" : imu_accel_y,
                "az" : imu_accel_z,
            },
            "gyro" : {
                "ax" : imu_gyro_x,
                "ay" : imu_gyro_y,
                "az" : imu_gyro_z
            },
            "derived" : {
                "pitch" : imu_derived_pitch,
                "roll" : imu_derived_roll
            }
        }
    }
    
    payload = json.dumps(data) + "\n"

    message = payload.encode()

    start = time.time() 
    client.sendall(message)

    
    # terima balasan dari server
    reply = client.recv(1024)
    print("From server:", reply.decode())

    end = time.time()
    latency_t = (end - start) * 1000

    print("latency : {}".format(latency_t))
    
    time.sleep(1)
