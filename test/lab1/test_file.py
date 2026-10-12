import sys

print ("List of arguments: {sys.argv}")

def main():

 if len(sys.argv) < 1:
  while True:
   try:
    user_input = input("enter input")
   except KeyboardInterrupt:
    pass
  
if __name__ == "__main__":
 main()
	
