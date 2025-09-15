-- Student grades data
local student_grades = {
    ["Alice"] = { math = 95, science = 87, english = 92 },
    ["Bob"] = { math = 78, science = 85, english = 80 },
    ["Charlie"] = { math = 92, science = 90, english = 88 },
    ["David"] = { math = 85, science = 79, english = 84 },
    ["Eve"] = { math = 90, science = 94, english = 91 }
}

-- Function to calculate the average grade for a student
local function calculate_average(grades)
    local sum = 0
    local count = 0
    for _, grade in pairs(grades) do
        sum = sum + grade
        count = count + 1
    end
    if count == 0 then
        return 0
    else
        return sum / count
    end
end

-- Calculate and print average for each student
print("Student Averages:")
for student, grades in pairs(student_grades) do
    local avg = calculate_average(grades)
    print(student .. ": " .. string.format("%.2f", avg))
end

-- Find and print the class average
local total_avg_sum = 0
local student_count = 0
for _, grades in pairs(student_grades) do
    total_avg_sum = total_avg_sum + calculate_average(grades)
    student_count = student_count + 1
end

if student_count > 0 then
    local class_average = total_avg_sum / student_count
    print("\nClass Average: " .. string.format("%.2f", class_average))
else
    print("\nNo students found.")
end