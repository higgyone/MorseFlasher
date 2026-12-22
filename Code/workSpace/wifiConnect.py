import network
import time

class wifiConnect:
  
  def __init__(self):
    self.wlan = None
    
  def connectWifi(self, ssid, passwd): 
    self.wlan=network.WLAN(network.STA_IF)      #create a wlan object 
    self.wlan.active(True)                      #Activate the network interface 
    self.wlan.disconnect()                      #Disconnect the last connected WiFi
      
    self.wlan.connect(ssid,passwd)              #connect wifi
    
    while(self.wlan.ifconfig()[0]=='0.0.0.0'):   
      time.sleep(1)
    
    print("IP address: " + self.wlan.ifconfig()[0])
    return True
    
  def disconnectWifi(self):
    if self.wlan is not None:
      self.wlan.disconnect() 
      self.wlan.active(False)
    self.wlan = None
      
  def isWifiConnected(self):
    if self.wlan is None:
      return False
    else:
      return self.wlan.isconnected()
      
  def getIPAddress(self):
    return self.wlan.ifconfig()[0]


