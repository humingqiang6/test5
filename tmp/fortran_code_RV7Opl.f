c This program calculates the dot product of two vectors.
c The vectors are assumed to be of the same size.

      program dot_product_example
      implicit none
      integer, parameter :: n = 5
      real, dimension(n) :: a
      real, dimension(n) :: b
      real :: result
      integer :: i
      integer :: j

      data a /1.0, 2.0, 3.0, 4.0, 5.0/
      data b /2.0, 3.0, 4.0, 5.0, 6.0/

c     Calculate dot product using a loop
      result = 0.0
      do 10 i = 1, n
          result = result + a(i) * b(i)
   10 continue

c     Print the result
      print *, 'Vector a:'
      print *, (a(j), j=1,n)
      print *, 'Vector b:'
      print *, (b(j), j=1,n)
      print *, 'Dot product (a . b):', result

      stop
      end