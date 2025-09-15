<?php
// Проверяем, была ли отправлена форма
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Получаем данные из формы
    $name = htmlspecialchars(trim($_POST['name']));
    $email = htmlspecialchars(trim($_POST['email']));
    $message = htmlspecialchars(trim($_POST['message']));
    
    // Валидация данных (простая)
    if (empty($name) || empty($email) || empty($message)) {
        die("Ошибка: Все поля обязательны для заполнения.");
    }
    
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        die("Ошибка: Неверный формат email.");
    }
    
    // Подготавливаем данные для сохранения
    $data = "Имя: $name\n";
    $data .= "Email: $email\n";
    $data .= "Сообщение: $message\n";
    $data .= "Дата: " . date("Y-m-d H:i:s") . "\n";
    $data .= str_repeat("-", 40) . "\n";
    
    // Сохраняем данные в файл
    $file = '/workspace/submissions.txt';
    if (file_put_contents($file, $data, FILE_APPEND | LOCK_EX)) {
        echo "Спасибо! Ваше сообщение успешно отправлено.";
    } else {
        echo "Ошибка: Не удалось сохранить сообщение.";
    }
} else {
    // Если форма не была отправлена, перенаправляем на форму
    header("Location: form.html");
    exit();
}
?>