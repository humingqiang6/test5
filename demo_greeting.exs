#!/usr/bin/env elixir

# Load the Greeting module
Code.require_file("greeting_module.ex")

# Demonstrate the usage of our greeting functions
IO.puts("Demonstrating Greeting Module:")
IO.puts("==============================")

# Using the hello/1 function
name = "Elixir"
greeting = Greeting.hello(name)
IO.puts(greeting)

# Using the general/0 function
general_greeting = Greeting.general()
IO.puts(general_greeting)

# Another example with a different name
IO.puts(Greeting.hello("Developer"))