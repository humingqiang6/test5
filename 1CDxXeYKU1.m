% Generate x values from 0 to 2*pi
x = linspace(0, 2*pi, 100);
% Calculate y values (sine of x)
y = sin(x);
% Create a new figure
figure;
% Plot the sine wave
plot(x, y, 'b-', 'LineWidth', 2);
% Add title and labels
title('Sine Wave');
xlabel('x');
ylabel('sin(x)');
% Add grid
grid on;