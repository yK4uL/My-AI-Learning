import numpy as np

def main():
    numbers=np.array([10,20,30,40,50])

    print('Day25 Python environment Test')
    print('Numpy version:',np.__version__)
    print('Numbers:',numbers)
    print('Average:',np.mean(numbers))

if __name__=='__main__':
    main()