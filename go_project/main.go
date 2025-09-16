package main

import (
	"fmt"
	"math/rand"
	"sync"
	"time"
)

func main() {
	// 使用当前时间种子初始化随机数生成器
	rand.Seed(time.Now().UnixNano())
	// 生成一个随机的文件名前缀
	filenamePrefix := fmt.Sprintf("goroutine_print_%d", rand.Intn(1000000))

	fmt.Printf("随机生成的文件名前缀: %s\n", filenamePrefix)

	// 使用 WaitGroup 等待所有协程完成
	var wg sync.WaitGroup

	// 启动10个协程
	for i := 1; i <= 10; i++ {
		wg.Add(1) // 每启动一个协程，计数器加1
		go func(num int) {
			defer wg.Done() // 协程结束时，计数器减1
			fmt.Println(num)
		}(i) // 将循环变量 i 的值传递给匿名函数
	}

	// 等待所有协程执行完毕
	wg.Wait()
	fmt.Println("所有数字打印完成。")
}