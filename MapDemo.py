def CheckEven(No):
  return(No % 2 == 0)

def increment(No):
  return No+1



def main():
  Data = [1,2,3,4,5,6]
  print("Input Data : ", Data)
  
  fData = list(filter(CheckEven,Data))
  
  print("Data After Filter :", fData)

  mData = list(map(increment,fData))

  print("Data after map :", mData)




if __name__ =="__main__":
  main()