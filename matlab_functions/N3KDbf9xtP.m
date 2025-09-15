function avg = computeAverage(numbers)
% computeAverage calculates the average of an array of numbers.
%   avg = computeAverage(numbers) returns the average value of the elements in 'numbers'.
%
%   Input:
%       numbers - A numeric array
%   Output:
%       avg - The average value of the elements in 'numbers'
%
%   Example:
%       avg_val = computeAverage([1, 2, 3, 4, 5]);
%       disp(avg_val); % Displays 3

    if isempty(numbers)
        error('Input array is empty');
    end
    
    avg = sum(numbers(:)) / numel(numbers);
end