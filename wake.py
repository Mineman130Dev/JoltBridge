import rumps
import socket
import os

class JoltBridge(rumps.App):
    def __init__(self):
        super(JoltBridge, self).__init__("JoltBridge", title="⚡️") # Title in menu bar

        self.menu = ["Wake Ryzen Desktop", "Power Off Desktop", "Check Status"] # Buttons

        self.desktop_ip = "192.168.4.140"

    @rumps.clicked("Wake Ryzen Desktop") # When button is clicked
    def wake_my_pc(self, _):

        mac_address_str = 'D4:54:8B:01:79:DF' # My devices mac address string
        mac_bytes = int(mac_address_str.replace(":", ""), 16).to_bytes(6,byteorder= 'big') # Take my mac address and tranlate into bytes

        header = b'\xff' * 6 # byte 255 times 6
        body = mac_bytes * 16 # The mac bytes times 16
        packet = header + body # Add header and body together

        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # Create socket
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1) # Broadcastes a command to flip a switch to '1' and shout to 'everyone' address  
        sock.sendto(packet, ('255.255.255.255', 9)) # Send packet  

        print("Sending magic packet...")
    
    @rumps.clicked("Power Off Desktop")
    def power_off(self, _):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)

            sock.connect((self.desktop_ip, 5555)) # Send to port 5555
            sock.send("OFF".encode('utf-8'))
            sock.close()

            rumps.notification("JoltBridge", "Shutdown", "Command sent to Desktop.")
        except Exception as e:
            rumps.alert(title="Connection Failed", message="Could not reach the desktop. Is it on?")

            print("Power Off")

if __name__ == "__main__":
    # Create an instance of your class and run it
    app = JoltBridge()
    app.run() 