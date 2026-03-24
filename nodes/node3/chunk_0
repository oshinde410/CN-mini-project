import socket
import threading

SERVER_IP = "127.0.0.1"
VIDEO_PORT = 5001
AUDIO_PORT = 5002
BUFFER_SIZE = 1024

def receive_video():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((SERVER_IP, VIDEO_PORT))

    with open("received_video.mp4", "wb") as f:
        while True:
            data, addr = sock.recvfrom(BUFFER_SIZE)
            if data == b"EOF":
                break
            f.write(data)
    sock.close()
    print("Video received.")

def receive_audio():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((SERVER_IP, AUDIO_PORT))

    with open("received_audio.wav", "wb") as f:
        while True:
            data, addr = sock.recvfrom(BUFFER_SIZE)
            if data == b"EOF":
                break
            f.write(data)
    sock.close()
    print("Audio received.")

video_thread = threading.Thread(target=receive_video)
audio_thread = threading.Thread(target=receive_audio)

video_thread.start()
audio_thread.start()

video_thread.join()
audio_thread.join()

print("Receiving finished.")