import kotlinx.coroutines.*
import java.net.URL
import java.util.Scanner
import java.io.File
import kotlin.random.Random

// 模拟一个网络请求函数
suspend fun fetchUserData(userId: Int): String {
    // 使用 withContext 将阻塞操作切换到 IO 线程
    return withContext(Dispatchers.IO) {
        try {
            // 模拟网络延迟
            delay(1000)
            // 模拟获取数据
            "User Data for ID: $userId"
        } catch (e: Exception) {
            "Error fetching data for ID: $userId - ${e.message}"
        }
    }
}

// 保存数据到文件
fun saveDataToFile(data: String, filename: String) {
    try {
        File(filename).writeText(data)
        println("Data saved to $filename")
    } catch (e: Exception) {
        println("Error saving data: ${e.message}")
    }
}

fun main() = runBlocking {
    val userId = 123
    println("Fetching data for user ID: $userId...")
    
    // 并行发起多个网络请求
    val deferredData1 = async { fetchUserData(userId) }
    val deferredData2 = async { fetchUserData(userId + 1) }
    val deferredData3 = async { fetchUserData(userId + 2) }

    // 等待所有请求完成
    val data1 = deferredData1.await()
    val data2 = deferredData2.await()
    val data3 = deferredData3.await()

    // 合并数据
    val allData = "$data1\n$data2\n$data3"

    // 生成随机文件名
    val randomFilename = "data_${Random.nextInt(10000)}.kt"
    
    // 保存数据
    saveDataToFile(allData, randomFilename)
}