# Скрипт R для построения диаграммы рассеяния
# Используем встроенный набор данных mtcars

# Загрузка данных
data(mtcars)

# Создание диаграммы рассеяния
plot(mtcars$wt, mtcars$mpg,
     main="Диаграмма рассеяния: Расход топлива vs Вес автомобиля",
     xlab="Вес автомобиля (1000 фунтов)",
     ylab="Расход топлива (миль на галлон)",
     pch=19,
     col="blue")

# Добавление линии тренда
abline(lm(mpg ~ wt, data=mtcars), col="red")

# Сохранение графика в файл
filename <- paste0("scatter_plot_", format(Sys.time(), "%Y%m%d_%H%M%S"), ".png")
png(filename)
plot(mtcars$wt, mtcars$mpg,
     main="Диаграмма рассеяния: Расход топлива vs Вес автомобиля",
     xlab="Вес автомобиля (1000 фунтов)",
     ylab="Расход топлива (миль на галлон)",
     pch=19,
     col="blue")
abline(lm(mpg ~ wt, data=mtcars), col="red")
dev.off()

cat("График сохранен в файл:", filename, "\n")