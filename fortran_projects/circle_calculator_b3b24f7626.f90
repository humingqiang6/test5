program circle_area
    implicit none
    real :: radius, area
    real, parameter :: pi = 3.14159265

    ! Prompt the user for the radius
    write(*,*) 'Enter the radius of the circle:'
    read(*,*) radius

    ! Calculate the area
    area = pi * radius * radius

    ! Print the result
    write(*,*) 'The area of the circle is:', area

end program circle_area