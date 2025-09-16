<?php
// Проверяем, была ли форма отправлена методом POST
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    // Получаем данные из формы
    $name = htmlspecialchars(trim($_POST['name']));
    $email = htmlspecialchars(trim($_POST['email']));
    $message = htmlspecialchars(trim($_POST['message']));
    
    // Валидация данных
    if (empty($name) || empty($email) || empty($message)) {
        echo 'Пожалуйста, заполните все поля формы.';
        exit;
    }
    
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        echo 'Пожалуйста, введите корректный email.';
        exit;
    }
    
    // Подготавливаем данные для сохранения
    $data = 'Имя: ' . $name . PHP_EOL;
    $data .= 'Email: ' . $email . PHP_EOL;
    $data .= 'Сообщение: ' . $message . PHP_EOL;
    $data .= 'Дата: ' . date('Y-m-d H:i:s') . PHP_EOL;
    $data .= str_repeat('-', 40) . PHP_EOL;
    
    // Имя файла для сохранения данных
    $filename = 'form_submissions.txt';
    
    // Сохраняем данные в файл
    if (file_put_contents($filename, $data, FILE_APPEND | LOCK_EX)) {
        echo 'Спасибо! Ваши данные успешно сохранены.';
    } else {
        echo 'Ошибка при сохранении данных.';
    }
} else {
    echo 'Доступ к этому файлу разрешен только через форму.';
}
?>
