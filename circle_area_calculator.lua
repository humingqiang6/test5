-- Function to calculate the area of a circle
function calculate_circle_area(radius)
    -- Check if radius is valid
    if radius < 0 then
        error("Radius cannot be negative")
    end
    
    -- Calculate area using formula: π * r²
    local area = math.pi * radius * radius
    return area
end

-- Example usage:
-- print(calculate_circle_area(5))  -- Should output approximately 78.54