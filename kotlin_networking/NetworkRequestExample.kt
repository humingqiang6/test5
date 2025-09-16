import kotlinx.coroutines.*
import java.net.URL
import java.util.Scanner
import java.io.File
import kotlin.random.Random

// A simple data class to hold our response
data class HttpResponse(val statusCode: Int, val body: String)

// Function to perform a network request using Kotlin Coroutines
suspend fun fetchData(urlString: String): HttpResponse {
    return withContext(Dispatchers.IO) {
        try {
            val url = URL(urlString)
            val connection = url.openConnection()
            val statusCode = connection.getResponseCode()
            val scanner = Scanner(connection.getInputStream())
            val responseBody = StringBuilder()
            while (scanner.hasNextLine()) {
                responseBody.append(scanner.nextLine())
            }
            scanner.close()
            HttpResponse(statusCode, responseBody.toString())
        } catch (e: Exception) {
            // In a real application, you might want more sophisticated error handling
            HttpResponse(-1, "Error: ${e.message}")
        }
    }
}

fun main() {
    // Launch a new coroutine scope
    runBlocking {
        val job = launch {
            println("Starting network request...")
            // Example request to a public API
            val response = fetchData("https://httpbin.org/get")
            println("Status Code: ${response.statusCode}")
            // Print first 200 characters to avoid huge console output
            println("Response Body (first 200 chars): ${response.body.take(200)}")
            
            // Save the full response to a file
            val fileName = "response_${Random.nextInt(10000)}.kt"
            File(fileName).writeText(response.body)
            println("Full response saved to $fileName")
        }
        // Wait for the coroutine to finish
        job.join()
    }
}