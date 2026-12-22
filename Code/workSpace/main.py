#import webmorse
from morseThread import MorseThread as mt
from webServer import webServer as ws
from wifiConnect import wifiConnect as wc
import id_key


def startup():
  """Automatically connect to the wifi"""
  #webmorse.run_server()
  
  morse = mt()
  wifi = wc()
  wifi.connectWifi(id_key.network_id, id_key.network_key)
  server = ws(wifi, morse)
  server.run_server()

  
def main_loop():
  """main loop"""
  
  while True:
    """Add loop code here"""
    


startup()
main_loop()



