

class userMorse:
  
  def __init__(self, morse):
    self.webSource = 'form.html'
    self.morse = morse
    self.morse.run_morse_thread() 
    self.value = ''
  
  def serverResponse(self, request):
    
    ib = request.find('user_morse=')    #find the string 'Val=' from request   
    print(ib)
      
    if ib > 0 :      
      ie = request.find(' ', ib)         #init address of the index with ib,then find ' '                              
      self.value = request[ib+11:ie]     #get the string of ib+11 to ie in the request
                                         # i.e.'user_morse=' is 11 in length      
      if len(self.value) > 32:      
        self.value = self.value[:32]

      if not self.morse.validate_input(self.value):        
        print("Invalid input")        
        self.value = "Invalid: " + self.value        
      else:
        self.morse.update_morse(self.value)
     
      print("Val =", self.value)
      
    return self.value
    
  def webPageText(self):
    with open(self.webSource, 'r') as html:    #open file 'webCtrl.htm' with readonly     
      return html.read()                       #read data from 'webCtrl.htm',and send all of the data
    
