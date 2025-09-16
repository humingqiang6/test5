<?php
// Проверяем, была ли отправлена форма методом POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Собираем данные из формы
    $name = htmlspecialchars($_POST['name']);
    $email = htmlspecialchars($_POST['email']);
    $message = htmlspecialchars($_POST['message']);
    
    // Формируем строку для записи в файл
    $data = "Имя: " . $name . "\n";
    $data .= "Email: " . $email . "\n";
    $data .= "Сообщение: " . $message . "\n";
    $data .= "Дата: " . date("Y-m-d H:i:s") . "\n";
    $data .= "--------------------------------\n";
    
    // Имя файла для сохранения данных
    $filename = "form_data.txt";
    
    // Пытаемся записать данные в файл
    if (file_put_contents($filename, $data, FILE_APPEND | LOCK_EX)) {
        echo "Спасибо! Ваши данные успешно сохранены.";
    } else {
        echo "Ошибка при сохранении данных.";
    }
} else {
    // Если форма не была отправлена, показываем форму
    echo '<form method="post" action="">
    Имя: <input type="text" name="name" required><br><br>
    Email: <input type="email" name="email" required><br><br>
    Сообщение: <textarea name="message" required></textarea><br><br>
    <input type="submit" value="Отправить">
    </form>';
}
?>