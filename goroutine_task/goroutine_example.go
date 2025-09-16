package main

import (
	"fmt"
	"math/rand"
	"sync"
	"time"
)

func main() {
	// 使用 WaitGroup 等待所有协程完成
	var wg sync.WaitGroup

	// 启动10个协程
	for i := 1; i <= 10; i++ {
		wg.Add(1) // 每启动一个协程，计数器加1
		// 在协程中启动匿名函数
		go func(num int) {
			defer wg.Done() // 协程结束时，计数器减1

			// 为了演示协程的并发性，我们让每个协程随机睡眠一段时间 (0-1秒)
			// 设置随机种子，确保每次运行结果不同
			rand.Seed(time.Now().UnixNano() + int64(num))
			sleepTime := time.Duration(rand.Intn(1000)) * time.Millisecond
			time.Sleep(sleepTime)

			// 打印数字
			fmt.Printf("Goroutine printing: %d\n", num)
		}(i) // 将循环变量 i 作为参数传递给匿名函数，避免闭包陷阱
	}

	// 等待所有协程执行完毕
	wg.Wait()
	fmt.Println("All goroutines finished.")
}