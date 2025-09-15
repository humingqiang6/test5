defmodule GreetingModule do
  @moduledoc """
  A simple module that provides a greeting function.
  """

  @doc """
  Returns a greeting message for the given name.

  ## Parameters
    - name: A string representing the name to greet.

  ## Examples

      iex> GreetingModule.greet("Alice")
      "Hello, Alice!"

      iex> GreetingModule.greet("Bob")
      "Hello, Bob!"
  """
  def greet(name) do
    "Hello, #{name}!"
  end
end