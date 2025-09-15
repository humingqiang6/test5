defmodule GreetingProjectTest do
  use ExUnit.Case
  doctest GreetingProject

  test "greets the world" do
    assert GreetingProject.hello() == :world
  end
end
