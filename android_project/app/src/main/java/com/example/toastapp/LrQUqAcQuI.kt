package com.example.toastapp

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.appcompat.widget.AppCompatButton
import android.view.View

class MainActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        // Create a button programmatically to trigger the toast
        val button = AppCompatButton(this).apply {
            text = "Show Toast"
            setOnClickListener {
                showToastMessage()
            }
        }
        
        setContentView(button)
    }
    
    private fun showToastMessage() {
        Toast.makeText(
            this,
            "Hello from the random Kotlin Activity!",
            Toast.LENGTH_SHORT
        ).show()
    }
}