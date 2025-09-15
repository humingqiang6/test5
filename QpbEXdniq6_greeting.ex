defmodule Greeting do
  @moduledoc """
  A simple module that provides greeting functions.
  """

  @doc """
  Returns a greeting message for the given name.
  
  ## Examples
  
      iex> Greeting.hello("World")
      "Hello, World!"
      
      iex> Greeting.hello("Alice")
      "Hello, Alice!"
  """
  def hello(name) do
    "Hello, #{name}!"
  end
  
  @doc """
  Returns a general greeting message.
  
  ## Examples
  
      iex> Greeting.general()
      "Hello there!"
  """
  def general do
    "Hello there!"
  end
end