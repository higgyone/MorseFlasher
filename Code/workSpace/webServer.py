import network
import os
import socket
import gc
import time

class webServer:
  
  def __init__(self, wifiConnect, servercallback):
    self.wlan = wifiConnect
    self.sock = None
    self.cb = servercallback
    self.ok = 'HTTP/1.1 200 OK\nConnection: close\nServer: ESP32\nContent-Type: text/html\r\n'
    
  def setupSocket(self):
    self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   #create stream socket  
    self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) #Set the value of the given socket option  
    self.sock.bind((self.wlan.getIPAddress(), 80))                        #bind ip and port  
    self.sock.listen(1) 
    
  def closeSocket(self):
    if self.sock is not None:
      self.sock.close()
    
  def ajaxWebserv(self):
    # minimal Ajax in Control Webserver

    # listen for message      
    while True:  
      conn, addr = self.sock.accept()      #Accept a connection,conn is a new socket object    
      #print("Got a connection from %s" % str(addr))    
      request = conn.recv(1024)            #Receive 1024 byte of data from the socket   
      conn.sendall(self.ok)   
           
      conn.send(self.cb.serverResponse(request))   #send data back
      conn.sendall(self.cb.webPageText())
      
      conn.sendall('\r\n')   
      conn.close()                  #close file 
      #print("Connection wth %s closed" % str(addr))

  def run_server(self):  
    
    #Catch exceptions,stop program if interrupted accidentally in the 'try'  
    try:       
      self.setupSocket()
      self.ajaxWebserv()  
    except:    
      self.closeSocket()     
      self.wlan.disconnectWifi() 
      print("Connection ended")




