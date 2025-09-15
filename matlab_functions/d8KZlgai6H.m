function avg = computeAverage(x)
% computeAverage computes the average of the elements in vector x
% Input: x - numeric vector
% Output: avg - average value of elements in x

    if isempty(x)
        error('Input vector is empty');
    end

    avg = sum(x) / length(x);
end