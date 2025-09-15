% Generate x values from 0 to 2*pi
x = linspace(0, 2*pi, 100);
% Calculate y values (sine of x)
y = sin(x);
% Plot the sine wave
plot(x, y);
% Add labels and title for clarity
xlabel('x');
ylabel('sin(x)');
title('Sine Wave');
grid on;