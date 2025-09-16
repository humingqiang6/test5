# Function to solve quadratic equations of the form ax^2 + bx + c = 0
# Returns the roots as a tuple (real_roots, root1, root2)
# real_roots is a boolean indicating if the roots are real (true) or complex (false)

function solve_quadratic(a, b, c)
    # Check if it's actually a quadratic equation
    if a == 0
        if b == 0
            if c == 0
                return (true, Inf, Inf)  # Infinite solutions
            else
                return (true, NaN, NaN)  # No solution
            end
        else
            # Linear equation: bx + c = 0
            root = -c / b
            return (true, root, NaN)
        end
    end
    
    # Calculate discriminant
    discriminant = b^2 - 4*a*c
    
    if discriminant > 0
        # Two distinct real roots
        sqrt_discriminant = sqrt(discriminant)
        root1 = (-b + sqrt_discriminant) / (2*a)
        root2 = (-b - sqrt_discriminant) / (2*a)
        return (true, root1, root2)
    elseif discriminant == 0
        # One repeated real root
        root = -b / (2*a)
        return (true, root, root)
    else
        # Two complex conjugate roots
        real_part = -b / (2*a)
        imaginary_part = sqrt(-discriminant) / (2*a)
        root1 = Complex(real_part, imaginary_part)
        root2 = Complex(real_part, -imaginary_part)
        return (false, root1, root2)
    end
end

# Example usage:
# (real_roots, root1, root2) = solve_quadratic(1, -5, 6)  # x^2 - 5x + 6 = 0
# println("Real roots: ", real_roots)
# println("Root 1: ", root1)
# println("Root 2: ", root2)