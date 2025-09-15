<?php
// Скрипт для обработки данных формы
// Файл: form_handler_2504.php

// Проверяем, была ли форма отправлена методом POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Собираем данные из формы
    $name = htmlspecialchars(trim($_POST['name']));
    $email = htmlspecialchars(trim($_POST['email']));
    $message = htmlspecialchars(trim($_POST['message']));
    
    // Валидация данных (простой пример)
    $errors = [];
    if (empty($name)) {
        $errors[] = "Имя обязательно для заполнения.";
    }
    if (empty($email) || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
        $errors[] = "Email обязателен и должен быть корректным.";
    }
    if (empty($message)) {
        $errors[] = "Сообщение не может быть пустым.";
    }
    
    // Если есть ошибки, выводим их
    if (!empty($errors)) {
        foreach ($errors as $error) {
            echo "<p style='color: red;'>$error</p>";
        }
    } else {
        // Обработка данных (например, сохранение в файл или отправка email)
        // В данном примере просто выводим данные
        echo "<h2>Форма успешно отправлена!</h2>";
        echo "<p><strong>Имя:</strong> $name</p>";
        echo "<p><strong>Email:</strong> $email</p>";
        echo "<p><strong>Сообщение:</strong> $message</p>";
        
        // Здесь можно добавить код для сохранения в базу данных или отправки email
        // ...
    }
} else {
    // Если форма не была отправлена, показываем форму
    ?>
    <!DOCTYPE html>
    <html>
    <head>
        <title>Форма обратной связи</title>
        <meta charset="UTF-8">
    </head>
    <body>
        <h2>Форма обратной связи</h2>
        <form method="post" action="">
            <p>
                <label for="name">Имя:</label><br>
                <input type="text" name="name" id="name" required>
            </p>
            <p>
                <label for="email">Email:</label><br>
                <input type="email" name="email" id="email" required>
            </p>
            <p>
                <label for="message">Сообщение:</label><br>
                <textarea name="message" id="message" rows="5" cols="40" required></textarea>
            </p>
            <p>
                <input type="submit" value="Отправить">
            </p>
        </form>
    </body>
    </html>
    <?php
}
?>