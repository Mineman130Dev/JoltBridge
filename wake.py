import rumps
import socket
import os

class JoltBridge(rumps.App):
    def __init__(self):
        super(JoltBridge, self).__init__("JoltBridge", title="JoltBridge⚡️") # Title in menu bar

        self.menu = ["Power On Desktop", "Power Off Desktop", "Check Stats", "Settings"] # Buttons

        self.desktop_ip = "192.168.4.140"

    @rumps.clicked("Power On Desktop") # When button is clicked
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
            sock.send("OFF".encode('utf-8')) # Send off command as bytes
            sock.close()

            rumps.notification("JoltBridge", "Shutdown", "Command sent to Desktop.")
        except Exception as e:
            rumps.alert(title="Connection Failed", message="Could not reach the desktop. Is it on?")

            print("Power Off")

    @rumps.clicked("Check Stats")
    def check_stats(self, _):
        import socket
        import os

        base_path = os.path.dirname(__file__)
        stats_icon = os.path.join(base_path, "stats_icon.png")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            sock.connect((self.desktop_ip, 5555))
            sock.send("STATS".encode('utf-8'))
            
            # Receive the stats string from Windows
            stats_data = sock.recv(1024).decode('utf-8')
            sock.close()
            
            # Show the stats in a Mac Notification
            rumps.alert(title="Desktop Performance", 
                        message=stats_data, 
                        icon_path=stats_icon)

        except Exception as e:
            rumps.alert(title="Connection Error", message=f"Could not reach PC: {e}")

if __name__ == "__main__":
    # Create an instance of your class and run it
    app = JoltBridge()
    app.run() 