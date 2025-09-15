defmodule GreetingModule do
  @moduledoc """
  A simple module that provides a greeting function.
  """

  @doc """
  Returns a greeting message for the given name.
  
  ## Examples
  
      iex> GreetingModule.greet("World")
      "Hello, World!"
      
      iex> GreetingModule.greet("Alice")
      "Hello, Alice!"
  """
  def greet(name) do
    "Hello, #{name}!"
  end
end