def display(*No):  #Variable Arguments
    print(No)
    print(type(No))
    print(len(No))


def main():
  display(11,90.44,"pune", True )


if __name__ == "__main__":
   main()