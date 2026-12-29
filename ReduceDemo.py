from functools import reduce

CheckEven = lambda No : (No % 2 == 0)

increment  = lambda No: No +1
  
def Addition(A , B):
  return A + B


def main():
  Data = [1,2,3,4,5,6]
  print("Input Data : ", Data)
  
  fData = list(filter(CheckEven,Data))
  
  print("Data After Filter :", fData)

  mData = list(map(increment,fData))

  print("Data after map :", mData)

  RDdata = reduce(Addition,mData)

  print("Data After Reduce ", RDdata)

if __name__ =="__main__":
  main()