defmodule Greeting do
  @moduledoc """
  Модуль с функцией приветствия.
  """

  @doc """
  Возвращает приветствие для указанного имени.

  ## Параметры

    - name: Строка с именем человека.

  ## Примеры

      iex> Greeting.hello("Алиса")
      "Привет, Алиса!"

  """
  def hello(name) do
    "Привет, #{name}!"
  end
end