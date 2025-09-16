package main

import (
	"fmt"
)

func main() {
	// 创建一个无缓冲的通道
	ch := make(chan int)

	// 启动10个协程
	for i := 1; i <= 10; i++ {
		go func(num int) {
			// 将数字发送到通道
			ch <- num
		}(i)
	}

	// 从通道接收10次数据并打印
	for i := 1; i <= 10; i++ {
		num := <-ch
		fmt.Println(num)
	}
}