<?php

class Car {
    private $isRunning = false;

    public function start() {
        if ($this->isRunning) {
            echo "汽车已在运行中。\n";
        } else {
            $this->isRunning = true;
            echo "汽车已启动。\n";
        }
    }

    public function stop() {
        if (!$this->isRunning) {
            echo "汽车已停止。\n";
        } else {
            $this->isRunning = false;
            echo "汽车已熄火。\n";
        }
    }

    public function getStatus() {
        return $this->isRunning ? "运行中" : "已停止";
    }
}

// 示例用法
$myCar = new Car();
echo "初始状态: " . $myCar->getStatus() . "\n";
$myCar->start();
echo "启动后状态: " . $myCar->getStatus() . "\n";
$myCar->start(); // 尝试再次启动
$myCar->stop();
echo "熄火后状态: " . $myCar->getStatus() . "\n";
$myCar->stop(); // 尝试再次停止

?>
