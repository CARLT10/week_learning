import numpy as np

"""
why numpy over list and dict
Numpy uses fixed type


# list(insertion, deletion,append,concat)
a=[1,2,3]
b=[1,2,3]
c=a+b &&  a * 2  [1,2,3,1,2,3]          rest all will give up error

c=np.array([1,2,3])
d=np.array([1,2,3])
f=c*d   #error will show up 


Applications
Matlab   =mathematics
Plotting =Matplotlib
backend  =Pandas , connect 4 , digital photography

"""

# 2d array
a=np.array([1,2,3])

# typeconverison  
a=np.array([1,2,3],dtype='int16')
b=np.array([[9.0,6.3,12],[96,23,5]])

#get dimensions
a.ndim 
b.ndim 

#get shape
a.shape #number of elemenets
b.shape #rows and columns

a.dtype
# type(a)	Object type	        =what is the container
# a.dtype	Element data type   = what is stored inside the container         



 ##-----------------------
#  Access data from list
a=np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])

a[0,2] #[row,index]
a[0, :]
a[:,2]
a[0,::-2]


##--------------------
# different types of array
np.zeros((2,3,3,2))
np.ones((2,3,3,2))
np.full((2,2),99)

