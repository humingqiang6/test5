function avg = calculateAverage(vec)
% calculateAverage computes the average of a vector
% Input: vec - a numeric vector
% Output: avg - the average value of the vector

if isempty(vec)
    error('Input vector is empty');
end

avg = sum(vec) / length(vec);
end