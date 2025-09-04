from telnetlib import Telnet
tn = Telnet('169.254.41.227', 8000)
tn.write("Hello World")